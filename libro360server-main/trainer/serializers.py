from rest_framework import serializers
from .models import *
from rest_framework import serializers
from .models import Organization
from .models import Vendor

class TrainerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trainer
        fields = '__all__'  # Includes all fields of the Trainer model



class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        fields = '__all__'

    def validate(self, data):
        """
        Validate that at least one of company_url or mobile_number is provided.
        """
        if not data.get('company_url') and not data.get('mobile_number'):
            raise serializers.ValidationError("Either company_url or mobile_number must be provided.")
        return data




class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = '__all__'  # Include all fields in the model


class ListOrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ['id','name','role_type']
        
from rest_framework import serializers
from .models import CollegeStudent

class CollegeStudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = CollegeStudent
        fields = '__all__'

class ProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = Program
        fields = ['id','user', 'company_name', 'program_title', 'event_place', 'location', 'start_date', 'end_date', 'no_of_days', 'toc', 'status','working_days','non_working_days']


# serializers.py
from rest_framework import serializers
from .models import Companey

class CompaneySerializer(serializers.ModelSerializer):
    class Meta:
        model = Companey
        fields = '__all__'


class UnlockTokenUsersSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnlockTokenUsers
        fields = '__all__'