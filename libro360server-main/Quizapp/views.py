from django.http import JsonResponse, HttpResponse
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view,permission_classes
from rest_framework import status
from django.contrib.auth.hashers import make_password, check_password
from collections import defaultdict
import traceback
from rest_framework.permissions import AllowAny

from trainer.models import Organization
from .models import *
from .serializers import *
from .models import *
from .serializers import *
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.template.loader import render_to_string
from django.template.loader import get_template
class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims
        token['username'] = user.username
        # ...

        return token
    
class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

# ==========================================================================================
# Login and Signup Functionality
# ==========================================================================================

import random
from django.core.mail import send_mail
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import CustomUser

from django.core.mail import EmailMultiAlternatives, get_connection
from django.template.loader import render_to_string
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework import status
from .models import CustomUser
from .utils import generate_otp
import logging

logger = logging.getLogger(__name__)

from django.core.mail import EmailMultiAlternatives, get_connection
from django.template.loader import render_to_string
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework import status
from .models import CustomUser
from .utils import generate_otp
import logging
import smtplib

logger = logging.getLogger(__name__)

# Gmail account pool (priority order)
EMAIL_ACCOUNTS = [
    {
        "email": "info.codingboss@gmail.com",
        "password": "rthe lmaq ykbz scdq",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "portal.codingboss@gmail.com",
        "password": "oiss fype rnzj mpra",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "codingboss.pro@gmail.com",
        "password": "hkov qvqi xvvs gljf",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "codingboss.in@gmail.com",
        "password": "axgy nlhp tczi vaox",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "web.codingboss@gmail.com",
        "password": "yjaq wfwj fpwy lrbk",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "tech.codingboss@gmail.com",
        "password": "yynk hbdn rlog npcg",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "ai.codingboss@gmail.com",
        "password": "bxpx gaqv ndrm vpfx",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "codingboss.edutech@gmail.com",
        "password": "nhmu kjta paaf hkyw",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "project.codingboss@gmail.com",
        "password": "uoxm vhdh srvr ttov",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "verify.codingboss@gmail.com",
        "password": "euzk cdjl ajqd kljq",
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
]


@permission_classes([AllowAny])
@api_view(['POST'])
def send_otp(request):
    email = request.data.get('email')
    if not email:
        return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)

    # Create or get the user
    try:
        user, _ = CustomUser.objects.get_or_create(email=email, defaults={"username": email.split('@')[0]})
    except Exception as e:
        return Response({"error": "Error retrieving user"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    # Generate OTP
    otp = generate_otp()
    user.otp = otp
    user.save()

    # Render email content
    try:
        html_content = render_to_string('email/otp_email_template.html', {'otp': otp})
        text_content = (
            f"Hello from CodingBoss!\n\n"
            f"Your One-Time Password (OTP) is: {otp}\n"
            f"Use this code to verify your account.\n\n"
            f"If you did not request this OTP, please ignore this email or contact us at info.codingboss@gmail.com.\n\n"
            f"Thanks,\nThe CodingBoss Team"
        )
        subject = "CodingBoss Verification – Your OTP Code"
    except Exception as e:
        logger.error(f"Email template error: {e}")
        return Response({"error": "Email template error"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    # Try sending with all available accounts
    for acc in EMAIL_ACCOUNTS:
        try:
            connection = get_connection(
                host=acc["smtp_host"],
                port=acc["smtp_port"],
                username=acc["email"],
                password=acc["password"],
                use_tls=True
            )

            msg = EmailMultiAlternatives(
                subject=subject,
                body=text_content,
                from_email=f'CodingBoss <{acc["email"]}>',
                to=[email],
                connection=connection
            )
            msg.attach_alternative(html_content, "text/html")
            msg.extra_headers = {'Reply-To': 'info@codingboss.in'}
            msg.send()

            logger.info(f"OTP sent successfully via {acc['email']}")
            return Response({"message": f"OTP sent successfully via {acc['email']}"}, status=status.HTTP_200_OK)

        except smtplib.SMTPResponseException as smtp_err:
            logger.warning(f"SMTP Error from {acc['email']}: {smtp_err.smtp_code} - {smtp_err.smtp_error}")
            if smtp_err.smtp_code in [421, 450, 451, 452, 535, 550]:
                continue  # Try next account

        except Exception as e:
            logger.warning(f"Failed with {acc['email']}: {str(e)}")
            continue  # Try next account

    return Response({"error": "Failed to send email via all available accounts"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# @permission_classes([AllowAny])
# @api_view(['POST'])
# def send_otp(request):
#     """
#     Send OTP to the user's email address with an HTML template.
#     """
#     email = request.data.get('email')
#     logger.debug(f"Received email: {email}")  # Log the received email

#     if not email:
#         return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)

#     try:
#         # Check if user exists
#         user = CustomUser.objects.get(email=email)
#     except CustomUser.DoesNotExist:
#         # If the user doesn't exist, create a temporary user with the email
#         user = CustomUser(email=email, username=email.split('@')[0])  # Use email prefix as username
#         user.save()

#     # Generate OTP
#     otp = generate_otp()
#     user.otp = otp
#     user.save()

#     # Render the email template
#     try:
#         email_html_content = render_to_string('email/otp_email_template.html', {'otp': otp})
#     except Exception as e:
#         logger.error(f"Error rendering email template: {str(e)}")
#         return Response({"error": "Error generating email template"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

#     try:
#         # Send the email using the settings from settings.py
#         send_mail(
#             subject="Your OTP Code",
#             message=f"Your OTP code is {otp}. Use this to complete your process.",
#             from_email=settings.EMAIL_HOST_USER,  # Sender email from settings
#             recipient_list=[email],  # Recipient email
#             fail_silently=False,  # Set to False to raise errors if email sending fails
#             html_message=email_html_content  # Include HTML content in the email
#         )
#         logger.info(f"OTP sent successfully to {email}")
#         return Response({"message": "OTP sent successfully to the email"}, status=status.HTTP_200_OK)
#     except Exception as e:
#         logger.error(f"Failed to send email: {str(e)}")
#         return Response({"error": f"Failed to send email: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])
def create_user(request):
    """
    Create a user after OTP verification.
    """
    # Step 1: Validate OTP input
    otp_serializer = OTPVerificationSerializer(data=request.data)
    if not otp_serializer.is_valid():
        return Response(
            {"success": False, "errors": otp_serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )

    email = otp_serializer.validated_data['email']
    otp = otp_serializer.validated_data['otp']

    # Step 2: Fetch user
    try:
        user = CustomUser.objects.get(email=email)
    except CustomUser.DoesNotExist:
        return Response(
            {"success": False, "message": "Email not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    # Step 3: Validate OTP
    if user.otp != otp:
        return Response(
            {"success": False, "message": "Invalid or expired OTP"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Step 4: Validate and update user details
    user_serializer = CustomUserSerializer(user, data=request.data, partial=True)
    
    
    if not user_serializer.is_valid():
        return Response(
            {"success": False, "errors": user_serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Step 5: Handle organization field
    organization_id = request.data.get('organization')
    if organization_id:
        try:
            organization = Organization.objects.get(id=organization_id)
            user.organization = organization
        except Organization.DoesNotExist:
            return Response(
                {"success": False, "message": "Invalid organization ID"},
                status=status.HTTP_400_BAD_REQUEST
            )

    # Step 6: Hash password and save user
    user.password = make_password(user_serializer.validated_data['password'])
    user.save()

    return Response(
        {"success": True},
        status=status.HTTP_201_CREATED
    )

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from .models import CustomUser
from .serializers import CustomUserSerializer
from rest_framework.permissions import AllowAny

@permission_classes([AllowAny])
@api_view(['POST'])
def login_user(request):
    try:
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({"detail": "Email and password are required."}, status=status.HTTP_400_BAD_REQUEST)

        # Normalize email and fetch user
        user = CustomUser.objects.filter(email__iexact=email).first()
        if not user:
            return Response({"detail": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

        # Check password
        if not user.check_password(password):
            return Response({"detail": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)
        refresh_token = str(refresh)

        # Serialize user data
        serializer = CustomUserSerializer(instance=user)

        # Return response
        response_data = {
            "access": access_token,
            "refresh": refresh_token,
            "success": "Login successful",
            "user_id": user.id,
            "role": getattr(user.organization, 'role_type', None),  # Safely access role_type
            "status": "success"
        }

        return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        return Response(
            {"error": "Internal server error", "detail": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


# ==========================================================================================
# User Management APIs
# ==========================================================================================

@api_view(['PUT'])
def update_user(request):
    user_id = request.query_params.get('user_id')

    if not user_id or not user_id.isdigit():
        return Response({'error': 'Valid user_id is required'}, status=status.HTTP_400_BAD_REQUEST)

    user = get_object_or_404(CustomUser, id=int(user_id))
    serializer = CustomUserSerializer(user, data=request.data, partial=True)

    if serializer.is_valid():
        if 'password' in serializer.validated_data:
            serializer.validated_data['password'] = make_password(serializer.validated_data['password'])
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_user(request):
    users = CustomUser.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def detailed_users_grouped_by_college(request):
    users = CustomUser.objects.all()
    grouped_users = defaultdict(list)

    for user in users:
        grouped_users[user.college].append({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'college': user.college
        })

    return Response(grouped_users)

@api_view(['GET'])
def get_customers(request, id):
    customer = get_object_or_404(CustomUser, id=id)
    serializer = CustomUserSerializer(customer)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
def create_customer(request):
    user_details = Customer.objects.create(
        username=request.data.get('username'),
        designation=request.data.get('designation'),
        mobile=request.data.get('mobile'),
        resume=request.data.get('resume'),
        college_name=request.data.get('college_name'),
        email_id=request.data.get('email_id'),
        address=request.data.get('address'),
        course=request.data.get('course')
    )
    return HttpResponse("Data successfully inserted!", status=status.HTTP_201_CREATED)


@api_view(['POST'])
def create_testimonial(request):
    serializer = TestimonialSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_testimonial(request):
    testimonials = Testimonial.objects.all()  # Retrieve all testimonials
    serializer = TestimonialSerializer(testimonials, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_contact(request):
    serializer = ContactSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_contact(request):
    contact = Contact.objects.all()  # Retrieve all testimonials
    serializer = ContactSerializer(contact, many=True)
    return Response(serializer.data)

from Quiz.settings import EMAIL_HOST_USER


@api_view(['POST'])
def post_enquiry(request):
    serializer = EnquirySerializer(data=request.data)
    if serializer.is_valid():
        enquiry = serializer.save()  # Save instance and get object

        # Prepare email content
        name = serializer.validated_data.get('name', 'No Name')
        email = serializer.validated_data.get('email', 'No Email')
        mobile_number = serializer.validated_data.get('mobile_number', 'No mobile_number')

        subject = f"New Contact Submission from {name}"
        message_body = f"""
        A new contact form has been submitted:

        Name: {name}
        Email: {email}
        Mobile Number:
        {mobile_number}
        """
        admin_email = "gokulrajalp@gmail.com"
        cc_email = ["manikvasu2000@gmail.com" ]

        try:
            mail = EmailMessage(
                subject=subject,
                body=message_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[admin_email],
                cc=[cc_email],
            
                fail_silently=False,
            )

            # Update mail status to "success"
            enquiry.mail_status = "success"
            enquiry.save()
            print('mail sent')

        except Exception as e:
            # Optional: log or update mail_status to "failed"
            enquiry.mail_status = "failed"
            enquiry.save()

        return Response(EnquirySerializer(enquiry).data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# import pandas as pd
# from django.core.files.storage import default_storage


# EMAIL_ACCOUNT = [
#     {
#         "email": "teamlead@thiran360ai.com",
#         "password": "UBEUDmHF9Hku",  # App-specific password, not regular password
#         "smtp_host": "smtp.zoho.com",
#         "smtp_port": 587
#     }
# ]




# @permission_classes([AllowAny])
# @api_view(['POST'])
# def send_bulk_emails(request):
#     excel_file = request.FILES.get('file')
#     if not excel_file:
#         return Response({"error": "Excel file is required"}, status=status.HTTP_400_BAD_REQUEST)

#     file_path = default_storage.save(f'temp/{excel_file.name}', excel_file)
#     file_full_path = default_storage.path(file_path)

#     try:
#         df = pd.read_excel(file_full_path)

#         required_columns = {'Email', 'Name', 'Message'}
#         if not required_columns.issubset(df.columns):
#             return Response({"error": "Excel must have 'Email', 'Name', and 'Message' columns"},
#                             status=status.HTTP_400_BAD_REQUEST)
#     except Exception as e:
#         return Response({"error": f"Error processing Excel file: {str(e)}"},
#                         status=status.HTTP_500_INTERNAL_SERVER_ERROR)

#     sent_count = 0
#     failed_list = []

#     for index, row in df.iterrows():
#         email = row['Email']
#         name = row['Name']
#         message_body = row['Message']

#         subject = "Internship Update from Thiran360AI"

#         html_content = render_to_string('email/bulk_email_template.html', {'name': name, 'message': message_body})
#         text_content = f"Hi {name},\n\n{message_body}\n\nRegards,\nThiran360AI Team"

#         for acc in EMAIL_ACCOUNT:
#             try:
#                 connection = get_connection(
#                     host=acc["smtp_host"],
#                     port=acc["smtp_port"],
#                     username=acc["email"],
#                     password=acc["password"],
#                     use_tls=True
#                 )

#                 msg = EmailMultiAlternatives(
#                     subject=subject,
#                     body=text_content,
#                     from_email=f'Thiran360AI <{acc["email"]}>',
#                     to=[email],
#                     connection=connection
#                 )
#                 msg.attach_alternative(html_content, "text/html")
#                 msg.extra_headers = {'Reply-To': 'thiran360ai.com'}
#                 msg.send()

#                 sent_count += 1
#                 logger.info(f"Email sent to {email} via {acc['email']}")
#                 break

#             except Exception as e:
#                 logger.warning(f"Failed to send to {email} with {acc['email']}: {str(e)}")
#                 continue
#         else:
#             failed_list.append(email)

#     return Response({
#         "message": "Bulk email process completed.",
#         "sent": sent_count,
#         "failed": failed_list
#     }, status=status.HTTP_200_OK)

import logging
import time
import pandas as pd
from django.core.mail import EmailMultiAlternatives, get_connection
from django.core.files.storage import default_storage
from django.template.loader import render_to_string
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status




import os
import time
import logging
import pandas as pd
from email.mime.image import MIMEImage
from django.core.files.storage import default_storage
from django.core.mail import EmailMultiAlternatives, get_connection
from django.template.loader import render_to_string
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)

EMAIL_ACCOUNT = [
    {
        "email": "thiran360ai@gmail.com",
        "password": "frlc zmos fmxu zfje",  # App password
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    },
    {
        "email": "info.thiran360ai@gmail.com",
        "password": "phzw phgb cyjk tmew",  # App password
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587
    }
]

@permission_classes([AllowAny])
@api_view(['POST'])
def send_bulk_emails(request):
    excel_file = request.FILES.get('file')
    uploaded_image = request.FILES.get('image')  # ✅ Get uploaded image

    if not excel_file:
        return Response({"error": "Excel file is required"}, status=status.HTTP_400_BAD_REQUEST)
    if not uploaded_image:
        return Response({"error": "Image file is required"}, status=status.HTTP_400_BAD_REQUEST)

    # Save Excel and image temporarily
    excel_path = default_storage.save(f'temp/{excel_file.name}', excel_file)
    image_path = default_storage.save(f'temp/{uploaded_image.name}', uploaded_image)
    excel_full_path = default_storage.path(excel_path)
    image_full_path = default_storage.path(image_path)

    # Read Excel file
    try:
        df = pd.read_excel(excel_full_path)
        required_columns = {'Email', 'Name', 'Message'}
        if not required_columns.issubset(df.columns):
            return Response({"error": "Excel must have 'Email', 'Name', and 'Message' columns"},
                            status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({"error": f"Error reading Excel file: {str(e)}"},
                        status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    sent_count = 0
    failed_list = []

    for index, row in df.iterrows():
        email = str(row['Email']).strip()
        name = str(row['Name']).strip()
        message_body = str(row['Message']).strip()

        subject = "Internship Update from Thiran360AI"
        html_content = render_to_string('email/bulk_email_template.html', {
            'name': name,
            'message': message_body
        })
        text_content = f"Hi {name},\n\n{message_body}\n\nRegards,\nThiran360AI Team"

        email_sent = False
        for acc in EMAIL_ACCOUNT:
            try:
                connection = get_connection(
                    host=acc["smtp_host"],
                    port=acc["smtp_port"],
                    username=acc["email"],
                    password=acc["password"],
                    use_tls=True
                )

                msg = EmailMultiAlternatives(
                    subject=subject,
                    body=text_content,
                    from_email=f'Thiran360AI <{acc["email"]}>',
                    to=[email],
                    connection=connection,
                    headers={'Reply-To': acc["email"]}
                )
                msg.attach_alternative(html_content, "text/html")

                # ✅ Attach uploaded image
                with open(image_full_path, 'rb') as img_file:
                    image_data = img_file.read()
                    image = MIMEImage(image_data)
                    image.add_header('Content-ID', '<uploaded_image>')
                    image.add_header('Content-Disposition', 'inline', filename=uploaded_image.name)
                    msg.attach(image)

                msg.send()
                logger.info(f"✅ Email sent to {email} via {acc['email']}")
                sent_count += 1
                email_sent = True
                time.sleep(20)  # Prevent hitting email limits
                break  # Exit loop if email sent successfully

            except Exception as e:
                logger.warning(f"❌ Failed with {acc['email']} for {email}: {str(e)}")
                continue

        if not email_sent:
            failed_list.append(email)

    return Response({
        "message": "✅ Bulk email process completed.",
        "sent": sent_count,
        "failed": failed_list
    }, status=status.HTTP_200_OK)



from django.shortcuts import render

def email_upload_form(request):
    return render(request, 'send_bulk_emails.html')
