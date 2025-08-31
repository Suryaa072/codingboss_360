from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import *


@admin.register(LanguageOption)
class LanguageAdmin(ImportExportModelAdmin):
    list_display = ['id',"language"]

@admin.register(Sample)
class SampleAdmin(ImportExportModelAdmin):
    list_display = ['id', 'question', 'options', 'correct_answer', 'list','subtype']

@admin.register(Question)
class QuestionAdmin(ImportExportModelAdmin):
    list_display=['id','question','description','level','status','Assignment']


@admin.register(TestCase)
class TestcaseAdmin(ImportExportModelAdmin):
    list_display=['id','question','input_data','expected_output']



@admin.register(Batch)
class BAtchAdmin(ImportExportModelAdmin):
    list_display = ['id','total_student']

@admin.register(UserResponse)
class UserResponseAdmin(ImportExportModelAdmin):
    list_display=['user_id','total_cases','question_id','language','code','passed','created_at']

@admin.register(Marks)
class MarksAdmin(ImportExportModelAdmin):
    list_display = ['user_id',"question",'marks','status','created_at']
    
@admin.register(Assignment)
class Assignment(admin.ModelAdmin):
    list_display = ['id','time','status','date_of_expiry','batch','total_score']
    

@admin.register(MCQ_marks)
class MCQ_marksAdmin(ImportExportModelAdmin):
    list_display = ['user_id','marks','subtype','status','type','created_at']

@admin.register(BaseTest)
class BaseTestAdmin(ImportExportModelAdmin):
    list_display = ['id','language','title','content','question','description','input_data','expected_output','level','position']