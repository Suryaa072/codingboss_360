from django.db import models
from Quizapp.models import CustomUser
from Quizapp.models import *
class LanguageOption(models.Model):
    language= models.CharField(max_length=255)

    def __str__(self) -> str:
        return self.language

class Batch(models.Model):
    total_student =models.CharField(max_length=255,null=True,blank=True)

from datetime import date

class Assignment(models.Model):
    status = models.CharField(max_length=255, null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    date_of_expiry = models.DateField(null=True, blank=True)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    total_score = models.CharField(max_length=255, null=True, blank=True)

    def save(self, *args, **kwargs):
        # If the current date matches the expiry date, update the status
        if self.date_of_expiry and self.date_of_expiry == date.today() and self.time == timezone.now():
            self.status = 'Expired'

        # Allow manual updates of status
        if 'status' in kwargs:
            self.status = kwargs.pop('status')

        # Call the original save method
        super().save(*args, **kwargs)


# class AssignmentScore(models.Model):
#     user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
#     assignment = models.ForeignKey(Assignment,on_delete=models.CASCADE)
#     date_time =models.
#     mcq_marks = models.CharField(max_length=255,null=True,blank=True)
#     program_marks = models.CharField(max_length=255,null=True,blank=True)

    
class Question(models.Model):
    question = models.TextField(max_length=500, null=True, blank=True)
    description = models.TextField(null=True, blank=True)  # Detailed explanation
    level=models.CharField(max_length=20)
    status= models.CharField(max_length=255,null=True,blank=True)
    Assignment = models.ForeignKey(Assignment,on_delete=models.CASCADE,null=True,blank=True)
    
    def __str__(self):
        return self.question

class TestCase(models.Model):

    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='test_cases')
    input_data = models.TextField(null=True, blank=True)  # Change to TextField for multiline support
    expected_output = models.TextField(null=True, blank=True)  # Ensure expected_output can also be multiline

    
    def __str__(self):
        return f"TestCase for {self.question.question}"
    
class BaseTest(models.Model):
    language = models.ForeignKey(LanguageOption, on_delete=models.CASCADE,null=True, blank=True)
    title=models.CharField(max_length=255)
    content=models.TextField( null=True, blank=True)
    question = models.TextField(max_length=500, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    input_data = models.TextField(null=True, blank=True)  # Change to TextField for multiline support
    expected_output = models.TextField(null=True, blank=True)
    level=models.CharField(max_length=20,null=True,blank=True)
    position=models.CharField(max_length=255)

    def __str__(self):
        return self.title
    
class Syllabus(models.Model):
    language = models.ForeignKey(LanguageOption, on_delete=models.CASCADE,null=True, blank=True)
    topics=models.TextField(null=True, blank=True)

    def __str__(self):
        return f"TestCase for {self.language.language}"
    

class Category(models.Model):
    topic=models.ForeignKey(BaseTest,on_delete=models.CASCADE)
    
from django.db import models
from django.contrib.auth.models import User

class UserResponse(models.Model):
    user_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    question=models.ForeignKey(Question,on_delete=models.CASCADE)  # Assuming you use Django's built-in User model
    language = models.CharField(max_length=50)
    code = models.TextField()
    total_cases=models.CharField(max_length=255)
    passed = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

class Marks(models.Model):
    user_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    question=models.ForeignKey(Question,on_delete=models.CASCADE)  # Assuming you use Django's built-in User model
    marks = models.CharField(max_length=255,null=True,blank=True)
    status= models.CharField(max_length=255,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class QuestionStatus(models.Model):
    user_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    question=models.ForeignKey(Question,on_delete=models.CASCADE) 
    status= models.CharField(max_length=255,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    



class Sample(models.Model):
    QUESTION_TYPES = [
        ('Technical', 'Technical'),
        ('SoftSkill', 'SoftSkill'),
        ('Aptitude', 'Aptitude'),
    ]

    # Fields for the MCQ question
    question = models.TextField()  # The question text
    options = models.JSONField()  # The options will be stored as a JSON array
    correct_answer = models.CharField(max_length=255)  # Correct answer (as text)
    Assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, null=True, blank=True)
    list = models.CharField(
        max_length=50,
        choices=QUESTION_TYPES,
        help_text="Select the question category: Technical, SoftSkill, or Aptitude."
    )
    subtype = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Enter a subtype manually, if applicable."
    )

    def __str__(self):
        return f"{self.list} - {self.question}"





class MCQ_marks(models.Model):
    user_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    marks = models.CharField(max_length=255, null=True, blank=True)
    subtype = models.CharField(max_length=255, null=True, blank=True)
    type = models.CharField(max_length=255, null=True, blank=True)
    status = models.CharField(max_length=50, default='completed', null=True, blank=True)  # Add status field
    created_at = models.DateTimeField(auto_now_add=True)
