from django.shortcuts import render

from Quizapp.serializers import UserSerializer
from .serializers import *
from .serializers import OrganizationSerializer
# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Trainer
from .serializers import TrainerSerializer
from .serializers import *
from Quizapp.models import CustomUser
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import AllowAny
from .models import UnlockTokenUsers
from .serializers import UnlockTokenUsersSerializer



@api_view(['GET'])
def get(request, user_id):
    trainers = Trainer.objects.filter(user=user_id)
    
    if not trainers:
        return Response({'message': 'No trainers found with this name'}, status=status.HTTP_404_NOT_FOUND)

    # Pass many=True to handle a QuerySet of multiple Trainer instances
    serializer = TrainerSerializer(trainers, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
def post(request):
    # Get user identifier (email in this case)
    user = request.data.get('user')  # Assuming you're using email as a unique identifier
    print(user)

    if user:
        # Check if a user with the same email already exists
        existing_user = Trainer.objects.filter(user=user).first()
        print(existing_user)

        if existing_user:
            # If the user exists, update the existing user record
            serializer = TrainerSerializer(existing_user, data=request.data, partial=True)  # partial=True allows updating only fields that are provided
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # If the user does not exist, create a new user entry
    serializer = TrainerSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Trainer
from .serializers import TrainerSerializer

@api_view(['PUT'])
def update_trainer(request, pk):
    try:
        trainer = Trainer.objects.get(pk=pk)  # Fetch the specific trainer record by primary key
    except Trainer.DoesNotExist:
        return Response({'error': 'Trainer not found.'}, status=status.HTTP_404_NOT_FOUND)

    serializer = TrainerSerializer(trainer, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Vendor
from .serializers import VendorSerializer

class VendorView(APIView):
    def get(self, request, *args, **kwargs):
        """
        Handles GET requests to retrieve all vendors.
        """
        vendors = Vendor.objects.all()
        serializer = VendorSerializer(vendors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        """
        Handles POST requests to create a new vendor.
        """
        serializer = VendorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Organization
from .serializers import OrganizationSerializer

@api_view(['GET'])
def organization_list(request):
    # Handle GET requests
    if request.method == 'GET':
        role_type = request.query_params.get('role_type', None)
        if role_type:  # Filter by role_type if provided
            organizations = Organization.objects.filter(role_type=role_type)
        else:  # Return all organizations if no filter is applied
            organizations = Organization.objects.all()
        serializer = OrganizationSerializer(organizations, many=True)
        return Response(serializer.data)
    
    
@api_view(['POST'])
def post_organization(request):
    if request.method == 'POST':
        serializer = OrganizationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Organization
from .serializers import ListOrganizationSerializer

@api_view(['GET'])
def organization_by_role(request, role_type):
    organizations = Organization.objects.filter(role_type=role_type)
    serializer = ListOrganizationSerializer(organizations, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def organization_list(request):
    org=Organization.objects.all()
    serializer =OrganizationSerializer(org, many=True)
    return Response(serializer.data)
    

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import CollegeStudent
from .serializers import CollegeStudentSerializer

@api_view(['POST'])
def create_college_student(request):
    serializer = CollegeStudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def student_post(request):
    serializer = CollegeStudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def student_get(request, user_id):
    trainers = CollegeStudent.objects.filter(user=user_id)

    if not trainers:
        return Response({'message': 'No trainers found with this name'}, status=status.HTTP_404_NOT_FOUND)

    # Pass many=True to handle a QuerySet of multiple Trainer instances
    serializer = CollegeStudentSerializer(trainers, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
def trainer_program(request):
    user = request.data.get('user')  # Assuming 'user' is the user ID

    if not user:
        return Response({'error': 'User is required'}, status=status.HTTP_400_BAD_REQUEST)

    # Use get_or_create to simplify the logic
    # program, created = Program.objects.get_or_create(user=user)

    # if not created:  # If the program already exists, 'created' will be False
    #     return Response(
    #         {
    #             'error': 'A program already exists for this user',
    #             'existing_program': ProgramSerializer(program).data,
    #         },
    #         status=status.HTTP_400_BAD_REQUEST,
    #     )

    # Proceed to create a new program if one did not exist
    serializer = ProgramSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Program created successfully', 'program': serializer.data}, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['PUT'])
def update_program(request, program_id):
    # Get the user identifier from the request
    # user = request.data.get('user')  # Assuming user is passed as a unique identifier (email or ID)
    
    # Check if the user is provided in the request
    try:
        user_id = int(request.data.get('user'))
    except (ValueError, TypeError):
        return Response({"detail": "Invalid user ID."}, status=status.HTTP_400_BAD_REQUEST)

    # Check if the program exists with the provided program_id
    program = Program.objects.filter(id=program_id).first()

    if not program:
        return Response({"detail": "Program not found."}, status=status.HTTP_404_NOT_FOUND)

    # Check if the program belongs to the given user
    if program.user.id != user_id:
        return Response({"detail": "You do not have permission to update this program."}, status=status.HTTP_403_FORBIDDEN)

    # Proceed to update the program with the provided data
    serializer = ProgramSerializer(program, data=request.data, partial=True)  # partial=True allows partial updates
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def filter_by_status(request, program_status):
    # Get the user ID from the request parameters (assuming it's passed as a query parameter)
    user_id = request.query_params.get('user')  # 'user' is the query parameter
    if not user_id:
        return Response({"detail": "User ID is required."}, status=status.HTTP_400_BAD_REQUEST)

    # Check if the user exists
    try:
        user = CustomUser.objects.get(id=user_id)  # Assuming 'CustomUser' is your user model
    except CustomUser.DoesNotExist:
        return Response({"detail": "User not found."}, status=status.HTTP_404_NOT_FOUND)

    # Case insensitive comparison for program status
    program_status = program_status.lower()
    print(program_status)
    
    
    if program_status == "accepted":
        programs = Program.objects.filter(user=user, status="accepted")
    elif program_status == "denied":
        programs = Program.objects.filter(user=user, status="denied")
    elif program_status == "completed":
        programs = Program.objects.filter(user=user, status="completed")
    elif program_status == "pending":
        programs = Program.objects.filter(user=user, status="pending")
    else:
        return Response({"detail": "Invalid status."}, status=status.HTTP_400_BAD_REQUEST)

    # Serialize the filtered programs
    serializer = ProgramSerializer(programs, many=True)
    
    # Return the serialized data
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def filter_by_company(request, role_type):
    # Retrieve all organizations that match the role_type
    organizations = Organization.objects.filter(role_type=role_type)

    if not organizations:
        return Response({'message': f'Organization with role_type="{role_type}" does not exist.'}, status=status.HTTP_404_NOT_FOUND)

    # Fetch users and trainers for each organization
    result_data = []
    for organization in organizations:
        users = CustomUser.objects.filter(organization=organization)

        if not users:
            continue  # Skip this organization if no users are found

        # Fetch related trainer data
        trainer_data = []
        for user in users:
            trainers = Trainer.objects.filter(user=user)  # Adjust based on your actual relations
            trainer_serializer = TrainerSerializer(trainers, many=True)
            trainer_data.append({
                'user': UserSerializer(user).data,
                'trainers': trainer_serializer.data
            })

        result_data.append({
            'organization': organization.name,
            'users_and_trainers': trainer_data
        })

    return Response({'organizations': result_data}, status=status.HTTP_200_OK)




@api_view(['GET'])
def profile_names(request):
    # Fetch all trainers and their related users
    names = Trainer.objects.values_list('name', flat=True)  # Extract only the names as a list
    
    # Return the names as a JSON response
    return Response({'names': names}, status=status.HTTP_200_OK)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Trainer

@api_view(['GET'])
def profile_list(request):
    trainers = Trainer.objects.all()

    simplified_data = []

    for index, trainer in enumerate(trainers):
        # Handle JSON fields safely
        education = trainer.education or []
        degree = education[0].get('degree') if isinstance(education, list) and education else None
        passout_year = education[0].get('year') if isinstance(education, list) and education else None

        experience_data = trainer.experience or []
        experience_count = len(experience_data)

        training_history = trainer.training_history or []
        training_count = len(training_history)

        simplified_data.append({
            "id": trainer.id,
            "user_id":trainer.user.id,
            "name": trainer.name,
            "location": trainer.current_location,
            "degree": degree,
            "passoutYear": int(passout_year) if passout_year else None,
            "experience": experience_count,
            "trainings": training_count,
            "skills": trainer.skills or [],
            "native_location":trainer.native_location,
            "current_location":trainer.current_location,
            "education":trainer.education,
            "experience":trainer.experience,
            "training_history":trainer.training_history,
            "projects":trainer.projects,
            "status": trainer.terms_status,  # You can customize this based on logic if needed
            # "photoUrl": trainer.image.url if trainer.image else ""
        })

    return Response(simplified_data, status=status.HTTP_200_OK)



from rest_framework.permissions import AllowAny
from rest_framework.decorators import permission_classes

@api_view(['GET'])
@permission_classes([AllowAny]) 
def get_programs_by_user(request):
    user_id = request.query_params.get('user_id')

    if not user_id:
        return Response({'error': 'User ID is required as a query parameter'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        user = CustomUser.objects.get(id=int(user_id))
    except (CustomUser.DoesNotExist, ValueError):
        return Response({'error': 'User not found or invalid ID'}, status=status.HTTP_404_NOT_FOUND)

    programs = Program.objects.filter(user=user)

    if not programs.exists():
        return Response({'message': 'No programs found for this user'}, status=status.HTTP_404_NOT_FOUND)

    serializer = ProgramSerializer(programs, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Companey
from .serializers import CompaneySerializer

@api_view(['GET', 'POST'])
def companey_list_create(request):
    if request.method == 'GET':
        companies = Companey.objects.all()
        serializer = CompaneySerializer(companies, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = CompaneySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




# 1. Create Token
class CreateUnlockToken(APIView):
    def post(self, request):
        serializer = UnlockTokenUsersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 2. List all tokens
class ListUnlockTokens(APIView):
    def get(self, request):
        tokens = UnlockTokenUsers.objects.all()
        serializer = UnlockTokenUsersSerializer(tokens, many=True)
        return Response(serializer.data)

# 3. Add user email to token
class AddUserEmailToToken(APIView):
    def post(self, request, token_id):
        try:
            token = UnlockTokenUsers.objects.get(id=token_id)
            email = request.data.get("email")
            if email:
                token.users_email.append(email)
                token.save()
                return Response({"message": "Email added"}, status=200)
            return Response({"error": "Email not provided"}, status=400)
        except UnlockTokenUsers.DoesNotExist:
            return Response({"error": "Token not found"}, status=404)

# 4. Get token by email
class GetTokenByEmail(APIView):
    def get(self, request, email):
        tokens = UnlockTokenUsers.objects.filter(users_email__contains=[email])
        serializer = UnlockTokenUsersSerializer(tokens, many=True)
        return Response(serializer.data)

#5
class UpdateUnlockTokenByCode(APIView):
    def post(self, request):
        email = request.data.get("email")
        code = request.data.get("code")

        if not email or not code:
            return Response({"error": "Email and code are required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            token_obj = UnlockTokenUsers.objects.get(unlock_token=code)
        except UnlockTokenUsers.DoesNotExist:
            return Response({"error": "Unlock code not found."}, status=status.HTTP_404_NOT_FOUND)

        # Only add if not already present
        if email not in token_obj.users_email:
            token_obj.users_email.append(email)
            token_obj.save()

        return Response({
            "message": "Email added successfully.",
            "data": {
                "unlock_token": token_obj.unlock_token,
                "json_data": token_obj.json_data,
                "users_email": token_obj.users_email
            }
        }, status=status.HTTP_200_OK)