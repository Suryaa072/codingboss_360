import tempfile
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from Quizapp.models import CustomUser
from Quizapp.serializers import UserTest
from .models import *
from .serializers import*
from .utils import *
from django.core.exceptions import ObjectDoesNotExist
from django.utils.timezone import now, timedelta
from rest_framework.decorators import permission_classes
from rest_framework.permissions import AllowAny



@api_view(['GET'])
def language(request):
    languages = LanguageOption.objects.all()
    serializer = LangSerializer(languages, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK) 

@api_view(['POST'])
def compile_code(request):
    language = request.data.get('language')
    code = request.data.get('source_code')
    input_data = request.data.get('stdin', '').strip()

    if language not in ['C', 'cpp', 'Java', 'python']:
        return JsonResponse({"error": "Unsupported language."}, status=status.HTTP_400_BAD_REQUEST)

    with tempfile.TemporaryDirectory() as temp_dir:
        if language == 'C':
            response = compile_c_code(request,input_data,code)
            return response
            
        elif language == 'Java':
            response= compile_java_code(request,input_data,code)
            return response
            
        elif language == 'python':
            response = compile_python_code(request,input_data,code)
            return response
        
    return JsonResponse({"error": "Code execution failed."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(["GET"])
def testcase(request, id):
    question = Question.objects.prefetch_related('test_cases').filter(id=id).first()
    if not question:
        return Response({"error": "Question not found."}, status=status.HTTP_404_NOT_FOUND)
    
    ques_serializer = QuestionSerializer(question)
    test_cases = TestCase.objects.filter(question_id=question.id)
    ans_serializer = TestSerializer(test_cases, many=True)

    return Response({
        'question': ques_serializer.data,
        'options': ans_serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
def run_test_cases(request):
    user_id = request.data.get('user_id')
    language = request.data.get('language')
    question_id = request.data.get('question_id')
    code = request.data.get('source_code')
    default_input = request.data.get('input_data', '').strip()

    # Fetch test cases for the given question
    test_cases = TestCase.objects.filter(question__id=question_id)
    if not test_cases.exists():
        return Response({"error": "No test cases found for this question."}, status=status.HTTP_404_NOT_FOUND)

    passed_cases = 0
    total_cases = test_cases.count()
    test_cases_data = TestCaseSerializer(test_cases, many=True).data

    # Process each test case
    for test_case in test_cases:
        input_data = test_case.input_data.strip() if test_case.input_data else default_input
        expected_output = test_case.expected_output.strip()

        # Run the code based on the selected language
        if language == 'Java':
            response = compile_and_run_java(input_data, code)
        elif language == 'python':
            response = compile_and_run_python(input_data, code)
        elif language == 'C':
            response = compile_c_code(input_data, code)
        else:
            return Response({"error": "Unsupported language."}, status=status.HTTP_400_BAD_REQUEST)

        # Capture output from the response
        output = response.get('output', '').strip()
        print("output : ",output)
        # Check if the output matches the expected output
        if output == expected_output:
            passed_cases += 1

    pass_rate = passed_cases / total_cases if total_cases > 0 else 0

    # Retrieve user and question instances
    user_instance = get_object_or_404(CustomUser, id=user_id)
    question_instance = get_object_or_404(Question, id=question_id)
    
    

    # Save the user response
    user_response = UserResponse(
        user_id=user_instance,
        question=question_instance,
        language=language,
        code=code,
        total_cases=total_cases,
        passed=passed_cases
    )
    user_response.save()
    if pass_rate and pass_rate <= 1.0:  # Pass rate is less than 100%
        mark_value = pass_rate * 100
    # Set status to "completed" only when mark_value is exactly 100
        completed_status = "completed" if mark_value == 100 else "pending"
            
        if Marks.objects.filter(user_id=user_instance, question_id=question_instance).exists():
            Marks.objects.filter(user_id=user_instance, question_id=question_instance).update(
            user_id=user_instance,
            question=question_instance,
            marks=mark_value,
            status=completed_status
        )
        else:
            Marks.objects.create(
            user_id=user_instance,
            question=question_instance,
            marks=mark_value,
            status=completed_status
        )
  
    # if pass_rate and pass_rate <= 1.0:  # Pass rate is less than 100%
    #     mark_value = pass_rate * 100

    #     if Marks.objects.filter(user_id =user_instance,question_id =question_instance):
    #         Marks.objects.update(
    #         user_id=user_instance,
    #         question=question_instance,
    #         marks=mark_value
    #         )
    #     else:
    #         Marks.objects.create(
    #         user_id=user_instance,
    #         question=question_instance,
    #         marks=mark_value
    #         )  
    
    status_value = "completed" if passed_cases == total_cases else "Pending"

    # Try to get an existing status or create a new one
    question_status, created = QuestionStatus.objects.get_or_create(
        user_id=user_instance,
        question=question_instance,
        status=status_value
    )

    # If the record already exists, update the status only if it's not "completed"
    if not created and question_status.status != "completed":
        question_status.status = status_value
        question_status.save()

    return Response({
        "passed_cases": passed_cases,
        "total_cases": total_cases,
    }, status=status.HTTP_200_OK)



    
@api_view(['GET'])
def get_questions(request):
    question = Question.objects.all()
    ques_serializer = QuestionSerializer(question,many=True)
    return Response(ques_serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
def create_question(request):
    # Create a new serializer instance with the incoming data
    serializer = QuestionSerializer(data=request.data)
    # Check if the data is valid
    if serializer.is_valid():
        # Save the new question instance to the database
        serializer.save()
        # Return a success response with the created data
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    # If the data is invalid, return a bad request response with error details
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_topics(request):
    pass
    languages = LanguageOption.objects.all()
    # language_serializer = LangSerializer(languages, many=True)
    language_ids = [lang.id for lang in languages]
    topics = Syllabus.objects.filter(language_id__in=language_ids)
    topic_serializer = SyllabusSerializer(topics, many=True)
    response_data = {
            'topics': topic_serializer.data
        }
    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_data(request):
    content = BaseTest.objects.all()
    ques_serializer = BetaSerializer(content,many=True)
    return Response(ques_serializer.data, status=status.HTTP_200_OK) 


@api_view(['GET'])
def get_question_id(request):
    question_id = request.query_params.get('question_id')
    if question_id is None:
        return Response({'error': 'question_id is required'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        question_id = int(question_id)
    except ValueError:
        return Response({'error': 'question_id must be an integer'}, status=status.HTTP_400_BAD_REQUEST)

    question = Question.objects.filter(id=question_id)
    if not question.exists():
        return Response({'error': 'Question not found'}, status=status.HTTP_404_NOT_FOUND)

    serializer = QuestionSerializer(question, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(['POST'])
def save_marks(request):
    serializer = MarksSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()  # Save the data to the database
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Marks
from .serializers import MarksSerializer

@api_view(['GET'])
def get_marks_by_user_id(request, user_id):
    try:
        # Filter Marks based on the provided user_id
        marks = Marks.objects.filter(user_id=user_id)
        
        if not marks.exists():
            return Response({"detail": "No Marks matches the given user ID."}, status=status.HTTP_404_NOT_FOUND)

    except Marks.DoesNotExist:
        return Response({"detail": "No Marks matches the given query."}, status=status.HTTP_404_NOT_FOUND)

    # Serialize the list of Marks objects
    serializer = MarksSerializer(marks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)





@api_view(['GET'])
def get_category(request):
    """
    Get all available question categories (Technical, SoftSkill, Aptitude).
    
    Example usage:
    /api/get-category/
    """
    if request.method == 'GET':
        # Retrieve only the distinct categories (QUESTION_TYPES) as a list
        question_types = [choice[0] for choice in Sample.QUESTION_TYPES]  # Extract the first element (category name)

        # Return the categories in a structured JSON response
        return Response({"categories": question_types}, status=status.HTTP_200_OK)



@api_view(['GET'])
def get_subtypes(request):
    """
    Retrieve subtype information based on the selected category.

    Example usage:
    /api/get-subtype/?category=Technical
    """
    category = request.query_params.get('category')

    if not category:
        return Response(
            {"error": "'category' query parameter is required. Please provide a valid 'category' (Technical, SoftSkill, or Aptitude)."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Validate the 'category' parameter
    if category not in ['Technical', 'SoftSkill', 'Aptitude']:
        return Response(
            {"error": "Invalid category. Valid categories are 'Technical', 'SoftSkill', 'Aptitude'."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Fetch subtypes dynamically from the database if they exist
    subtypes = Sample.objects.filter(list=category).values_list('subtype', flat=True).distinct()

    if subtypes:
        return Response(
            {
                "message": f"The '{category}' category has the following subtypes retrieved from the database.",
                "category": category,
                "subtypes": list(subtypes),  # Convert QuerySet to a list
            },
            status=status.HTTP_200_OK
        )

    # If no subtypes exist in the database, inform users about manual entry
    return Response(
        {
            "message": f"The '{category}' category allows manual entry of subtypes. You can enter any relevant subtype.",
            "category": category,
            "subtypes": [],  # No subtypes found
        },
        status=status.HTTP_200_OK
    )



from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework import status
from .models import CustomUser, Sample, MCQ_marks

@api_view(['POST'])
def evaluate_answers(request):
    """
    Evaluate user answers based on provided type and subtype, calculate marks, and save results.
    """
    data = request.data
    user_id = data.get('user_id')
    question_type = data.get('type')  # The 'list' field value (e.g., 'Technical', 'SoftSkill', 'Aptitude')
    subtype = data.get('subtype')    # The 'subtype' value
    user_answers = data.get('answers', {})

    # Validate required inputs
    if not user_id or not question_type or not isinstance(user_answers, dict):
        return JsonResponse(
            {"error": "Invalid request. 'user_id', 'type', and 'answers' are required."},
            status=status.HTTP_400_BAD_REQUEST
        )

    total_correct = 0
    total_questions = 0

    # 🔹 Fetch all MCQs in order
    mcqs = Sample.objects.filter(list=question_type, subtype=subtype).order_by("id")  # Order by ID
    mcq_list = list(mcqs)  # Convert to a list

    # 🔹 Map user-provided indexes (1,2,3...) to actual DB IDs (74,75,76...)
    mcq_id_mapping = {index + 1: mcq for index, mcq in enumerate(mcq_list)}

    for user_index, user_selected_option in user_answers.items():
        try:
            user_index = int(user_index)  # Convert key to an integer

            # 🔹 Get the correct MCQ from the mapping
            if user_index not in mcq_id_mapping:
                print(f"MCQ with index {user_index} not found")
                continue

            mcq = mcq_id_mapping[user_index]  # Get the actual MCQ object
            total_questions += 1

            # 🔹 Check if the user's answer matches the correct answer
            if str(mcq.correct_answer) == str(user_selected_option):
                total_correct += 1

        except Exception as e:
            print(f"Error processing MCQ index {user_index}: {e}")
            continue  # Skip to the next MCQ if an error occurs

    # 🔹 Calculate percentage score
    percentage_score = (total_correct / total_questions) * 100 if total_questions > 0 else 0

    # 🔹 Retrieve user instance
    user_instance = get_object_or_404(CustomUser, id=user_id)

    # 🔹 Save the marks
    MCQ_marks.objects.create(
        user_id=user_instance,
        type=question_type,
        subtype=subtype,
        status="completed",
        marks=total_correct
    )

    return JsonResponse(
        {
            "user_id": user_id,
            "type": question_type,
            "subtype": subtype,
            "total_correct": total_correct,
            "total_questions": total_questions,
            "percentage": percentage_score
        },
        status=status.HTTP_200_OK
    )




import logging
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Sample
from .serializers import SampleSerializer

logger = logging.getLogger(__name__)


@api_view(['GET'])
def filter_questions_by_subtype(request):
    """
    Filter questions by the 'subtype' query parameter.

    Example usage:
    /api/filter-questions-by-subtype/?subtype=Backend
    """
    # Get the 'subtype' query parameter from the request
    question_subtype = request.query_params.get('subtype')

    # Check if 'subtype' is provided
    if not question_subtype:
        return Response(
            {"error": "Missing 'subtype' parameter. Please provide a valid subtype."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Filter questions based on the specified subtype
    filtered_questions = Sample.objects.filter(subtype=question_subtype)

    # Check if any questions match the specified subtype
    if not filtered_questions.exists():
        return Response(
            {"message": f"No questions found for the specified subtype '{question_subtype}'."},
            status=status.HTTP_404_NOT_FOUND
        )

    # Serialize the filtered data
    serializer = SampleSerializer(filtered_questions, many=True)

    # Return the serialized data as a response
    return Response(serializer.data, status=status.HTTP_200_OK)





@api_view(['POST'])
# @permission_classes([AllowAny])
def create_assignment(request):
    """
    Handles POST request to create an Assignment.
    """
    serializer = AssignmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_assignments(request):
    obj= Assignment.objects.all()
    serializer = AssignmentSerializer(obj,many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_assignment_questions(request, assignment_id):
    """
    Retrieve all questions and MCQs related to a specific assignment.
    """
    print(assignment_id)
    try:
        # Filter questions based on the Assignment ID
        questions = Question.objects.filter(Assignment=assignment_id)
        print(questions)
        # Filter MCQs (Samples) based on the Assignment ID
        mcqs = Sample.objects.filter(Assignment=assignment_id)

        # Serialize data
        question_serializer = QuestionSerializer(questions, many=True)
        mcq_serializer = SampleSerializer(mcqs, many=True)

        return Response({
            "assignment_id": assignment_id,
            "questions": question_serializer.data,
            "mcqs": mcq_serializer.data
        }, status=status.HTTP_200_OK)
    
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
def create_sample(request):
    """
    Create a new Sample question with assignment and category details.
    """
    if request.method == 'POST':
        # Create a serializer with the request data
        serializer = SampleSerializer(data=request.data)
        
        # Validate the data
        if serializer.is_valid():
            # Save the data to the database
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # If validation fails, return the error response
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['PUT'])
def update_date_of_expiry(request, id):
    # Retrieve the assignment instance or return 404 if not found
    assignment = get_object_or_404(Assignment, id=id)
    
    # Update the assignment with the provided data
    serializer = AssignmentSerializer(assignment, data=request.data, partial=True)  # Use partial=True for partial updates
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def filter_mcq_status(request):
    # Filter the MCQ_marks where status is "completed"
    completed_mcqs = MCQ_marks.objects.filter(status="completed")

    # Serialize the filtered data
    serializer = MCQMarksSerializer(completed_mcqs, many=True)

    # Return the serialized data as a response with status code 200 (OK)
    return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(['POST'])
def assignment_test_cases(request):
    user_id = request.data.get('user_id')
    assignment_id = request.data.get('assignment_id')
    language = request.data.get('language')
    question_id = request.data.get('question_id')
    code = request.data.get('source_code')
    default_input = request.data.get('input_data', '').strip()

    # Fetch test cases for the given question
    test_cases = TestCase.objects.filter(question__id=question_id)
    if not test_cases.exists():
        return Response({"error": "No test cases found for this question."}, status=status.HTTP_404_NOT_FOUND)

    passed_cases = 0
    total_cases = test_cases.count()
    test_cases_data = TestCaseSerializer(test_cases, many=True).data

    # Process each test case
    for test_case in test_cases:
        input_data = test_case.input_data.strip() if test_case.input_data else default_input
        expected_output = test_case.expected_output.strip()

        # Run the code based on the selected language
        if language == 'Java':
            response = compile_and_run_java(input_data, code)
        elif language == 'python':
            response = compile_and_run_python(input_data, code)
        elif language == 'C':
            response = compile_c_code(input_data, code)
        else:
            return Response({"error": "Unsupported language."}, status=status.HTTP_400_BAD_REQUEST)

        # Capture output from the response
        output = response.get('output', '').strip()
        
        # Check if the output matches the expected output
        if output == expected_output:
            passed_cases += 1

    pass_rate = passed_cases / total_cases if total_cases > 0 else 0

    # Retrieve user and question instances
    user_instance = get_object_or_404(CustomUser, id=user_id)
    question_instance = get_object_or_404(Question, id=question_id)
    assignment_instance =get_object_or_404(Assignment,id=assignment_id)
    
    print(user_instance)
    # Save the user response
    # user_response = AssignProgramResponse(
    #     user_id=user_instance,
    #     question=question_instance,
    #     assignment=assignment_instance,
    #     language=language,
    #     code=code,
    #     total_cases=total_cases,
    #     passed=passed_cases
    # )
    # user_response.save()
    # print(user_response)
    # if pass_rate and pass_rate <= 1.0:  # Pass rate is less than 100%
    #     mark_value = pass_rate * 100

    #     AssignmentScore.objects.create(
    #     user=user_instance,
    #     assignment=assignment_instance,
    #     program_marks=mark_value
    #     )  
    
    # status_value = "completed" if passed_cases == total_cases else "Pending"

    # Try to get an existing status or create a new one
    # question_status, created = QuestionStatus.objects.get_or_create(
    #     user_id=user_instance,
    #     question=question_instance,
    #     status=status_value
    # )

    # If the record already exists, update the status only if it's not "completed"
    # if not created and question_status.status != "completed":
    #     question_status.status = status_value
    #     question_status.save()

    return Response({
        "passed_cases": passed_cases,
        "total_cases": total_cases,
    }, status=status.HTTP_200_OK)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from .models import Marks
from .serializers import MarksSerializer

@api_view(['GET'])
def get_marks_by_user_and_date_range(request, user_id):
    # Get the start_date and end_date from query parameters
    start_date = request.query_params.get('start_date')
    end_date = request.query_params.get('end_date')
    
    # Check if both start_date and end_date are provided
    if not start_date or not end_date:
        return Response({"detail": "Both start_date and end_date are required."}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        # Convert the date strings to datetime objects
        start_date = datetime.strptime(start_date, '%Y-%m-%d')
        end_date = datetime.strptime(end_date, '%Y-%m-%d')

        # Ensure the end_date is greater than or equal to the start_date
        if start_date > end_date:
            return Response({"detail": "start_date cannot be after end_date."}, status=status.HTTP_400_BAD_REQUEST)

        # Filter Marks by user_id and date range
        marks = Marks.objects.filter(user_id=user_id, created_at__range=[start_date, end_date])

        if not marks.exists():
            return Response({"detail": "No Marks found for the given user and date range."}, status=status.HTTP_404_NOT_FOUND)

    except ValueError:
        return Response({"detail": "Invalid date format. Please use YYYY-MM-DD."}, status=status.HTTP_400_BAD_REQUEST)

    # Serialize the filtered marks
    serializer = MarksSerializer(marks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


def mcq_marks_list(request):
    mcq_marks = MCQ_marks.objects.select_related('user_id').all()
    return render(request, 'Marks.html', {'mcq_marks': mcq_marks})

# views.py
from django.shortcuts import get_object_or_404
from .models import CustomUser
from django.db.models.functions import Cast
from django.db.models import Avg, FloatField

@api_view(['GET'])
@permission_classes([AllowAny])
def average_mcq_marks_by_user(request):
    user_id = request.query_params.get('user_id')
    user = get_object_or_404(CustomUser, id=user_id)
    user_avg = MCQ_marks.objects.filter(user_id=user).annotate(
        numeric_marks=Cast('marks', FloatField())
    ).aggregate(avg_marks=Avg('numeric_marks'))

    return JsonResponse({'user_id': user.id, 'username': user.username, 'avg_marks': user_avg['avg_marks']})


@api_view(['GET'])
@permission_classes([AllowAny])
def average_program_marks_by_user(request):
    user_id = request.query_params.get('user_id')
    user = get_object_or_404(CustomUser, id=user_id)
    user_avg = Marks.objects.filter(user_id=user).annotate(
        numeric_marks=Cast('marks', FloatField())
    ).aggregate(avg_marks=Avg('numeric_marks'))

    return JsonResponse({'user_id': user.id, 'username': user.username, 'avg_marks': user_avg['avg_marks']})
