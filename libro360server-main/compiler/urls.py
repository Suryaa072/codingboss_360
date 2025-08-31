from django.urls import path
from .views import *



urlpatterns = [

    # Assignments Module
    path('assignments/', create_assignment, name='create-assignment'),
    path('get-assignments/', get_assignments, name='get-assignment'),
    path('assignments/<int:assignment_id>/details/', get_assignment_questions, name='assignment-details'),
    path('assignment/<int:id>',update_date_of_expiry,name="update date of expiry"),
    
    # Evaluate Assignment 
    path('evaluate/',evaluate_answers,name='evaluate answers'),
   
    # Compiler 
    path('compile/',compile_code,name="compile code"),
    path('languages/',language),
    path('test-case/<int:id>',testcase),
    path('run-test/',run_test_cases,name="run test cases"),
    
    path('questions/',get_questions),
    path('create-questions/',create_question),
    path('question/',get_question_id),
    path('topics/',get_topics),
    path('content/',get_data),
    path('samples/', create_sample, name='create_sample'),
    path('save-marks/', save_marks, name='save-marks'),
    path('get-mark/<int:user_id>',get_marks_by_user_id),
    path('marks/<int:user_id>/',get_marks_by_user_and_date_range),
    path('filter-by-subtype/', filter_questions_by_subtype),
    path('mcq_marks/', mcq_marks_list, name='mcq_marks_list'),
    path('filter-mcq-status/',filter_mcq_status),
    path('assignment/run-test/',assignment_test_cases),

    path('get-category/',get_category),
    path('get-subtype/', get_subtypes),
    
    path('average_mcq_marks/',average_mcq_marks_by_user),
    path('average_program_marks/',average_program_marks_by_user),
    
]
