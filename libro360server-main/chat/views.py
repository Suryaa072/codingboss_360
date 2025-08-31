from django.http import JsonResponse
from django.shortcuts import render
from django.contrib.auth.hashers import make_password, check_password
import traceback
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from chat.models import *
from chat.serializers import *

# Create your views here.
@api_view(['POST'])
def post_chat(request):
        serializer = ChatbotDataSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_chat(request):
    chat = ChatbotData.objects.all()
    serializer = ChatbotDataSerializer(chat,many=True)
    print(serializer)
    return Response(serializer.data,status=status.HTTP_200_OK)



# ==========================================================================================
# Login and Signup Functionality
# ==========================================================================================

@api_view(['POST'])
def login_user(request):
    try:
        username = request.data.get('name')
        password = request.data.get('password')
        print(username,'fghjk',password)
        if not username or not password:
            return JsonResponse({'error': 'Username and password are required'}, status=status.HTTP_400_BAD_REQUEST)

        user = Users.objects.filter(name=username).first()

        if not user or not check_password(password, user.password):
            return JsonResponse({'error': 'Invalid credentials','status': 'Failed'}, status=status.HTTP_400_BAD_REQUEST)

        return JsonResponse({
            'success': 'Login successful',
            'user_id': user.Emp_ID,
            'role': user.role,
            'mobile':user.mobile,
            'status': 'success'
        }, status=status.HTTP_200_OK)

    except Exception:
        traceback.print_exc()
        return JsonResponse({'error': 'Internal server error'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def create_user(request):
    serializer = userSerializer(data=request.data)
    if serializer.is_valid():
        serializer.validated_data['password'] = make_password(serializer.validated_data['password'])
        user = serializer.save()
        return Response({'message': 'User created successfully', 'user': serializer.data}, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET'])
def get_user(request):
    users = Users.objects.all()
    serializer = userSerializer(users, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def user_info(request):
        serializer = OsInfoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_user_info(request, mobile):
    if not mobile:
        return Response({"error": "Mobile number is required."}, status=status.HTTP_400_BAD_REQUEST)

    # Retrieve data by mobile number
    try:
        data = UserOsInfo.objects.filter(mobile=mobile)
        if not data.exists():
            return Response({"message": "No records found for the given mobile number."}, status=status.HTTP_404_NOT_FOUND)

        serializer = OsInfoSerializer(data, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:  # General exception handling for unexpected errors
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
def message(request):
        serializer = ChatMessageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_message( request):
        sender_id = request.query_params.get('sender_id')
        receiver_id = request.query_params.get('receiver_id')

        if not sender_id or not receiver_id:
            return Response(
                {"error": "sender_id and receiver_id are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Filter messages between the sender and receiver, ordered by timestamp
        messages = ChatMessage.objects.filter(
            sender_id=sender_id, receiver_id=receiver_id
        ).order_by('timestamp')

        serializer = ChatMessageSerializer(messages, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)