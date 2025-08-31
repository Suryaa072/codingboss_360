from rest_framework import serializers
from .models import *
class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ['id', 'question', 'description', 'level', 'status', 'Assignment']

class TestSerializer(serializers.ModelSerializer):
    class Meta:
        model =TestCase
        fields=['question','expected_output']


class TestCaseSerializer(serializers.ModelSerializer):
    question_id = serializers.IntegerField(source='question.id')  # Include the question ID

    class Meta:
        model = TestCase
        fields = ['question_id','input_data', 'expected_output']

class LangSerializer(serializers.ModelSerializer):
    class Meta:
        model = LanguageOption
        fields = ['id','language']


class BetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = BaseTest
        fields = ['language', 'title', 'content', 'question', 'description', 'input_data', 'expected_output', 'position']


class SyllabusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Syllabus
        fields=['language','topics']


class MarksSerializer(serializers.ModelSerializer):
    created_at = serializers.SerializerMethodField()
    class Meta:
        model = Marks
        fields=['user_id','question','marks','created_at']
        # read_only_fields = ['created_at']

    def get_created_at(self, obj):
        # Format the timestamp to only include date and time
        return obj.created_at.strftime("%Y-%m-%d %H:%M:%S")
    


class SampleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sample
        exclude = ['correct_answer']
        # fields = '__all__'  # Include all fields


class AssignmentSerializer(serializers.ModelSerializer):
    # time =serializers.SerializerMethodField()
    # date_of_expiry =serializers.SerializerMethodField()
    class Meta:
        model= Assignment
        fields = '__all__'

    
class MCQMarksSerializer(serializers.ModelSerializer):
    created_at = serializers.SerializerMethodField()
    class Meta:
        model = MCQ_marks
        fields=['user_id','marks','subtype','status','type','created_at']
        # read_only_fields = ['created_at']

    def get_created_at(self, obj):
        # Format the timestamp to only include date and time
        return obj.created_at.strftime("%Y-%m-%d %H:%M:%S")