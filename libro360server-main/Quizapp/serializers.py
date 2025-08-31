# serializers.py
from rest_framework import serializers
from .models import *

class OTPVerificationSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)

class UserDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDetails
        fields=['name','department','phone','file','aadhar_image','destination']




class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id','username','role']


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model =Customer
        fields ='__all__'



class UserTest(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id']


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = '__all__'


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'





class EnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model =Enquiry
        fields = '__all__'



