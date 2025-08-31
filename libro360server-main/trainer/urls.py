from django.urls import path
from .views import VendorView
from . import views

urlpatterns = [
    path('trainers/post', views.post, name='trainer_list'),  # Endpoint for GET and POST
    path('trainers/get/<int:user_id>', views.get, name='trainer_list'),  # Endpoint for GET and POST

    path('vendors/', VendorView.as_view(), name='vendor_list'),  # GET and POST endpoint for vendors
    path('trainers/<int:pk>/', views.update_trainer, name='update_trainer'),

    path('organizations/<str:role_type>/', views.organization_by_role, name='organization_by_role'),
    path('organizations/', views.organization_list, name='organization_list'),
    path('post-organizations/',views.post_organization,name='create_organization'),
    path('post/college-student/', views.create_college_student, name='create_college_student'),

    path('student/post', views.student_post, name='trainer_list'),  

    path('student/get/<int:user_id>', views.student_get, name='trainer_list'),
    path('program/',views.trainer_program,name='post-trainer-program'),
    path('program/update/<int:program_id>',views.update_program,name="update_trainer_program"),
    path('filter_by_status/<str:program_status>/',views.filter_by_status,name="filter_program_by_status"),
    path('filter_by_company/<str:role_type>/',views.filter_by_company,name="filter_by_company"),
    path('filter_program_by_user_id/',views.get_programs_by_user,name="filter_program_by_user_id"),

    path('list_profiles/',views.profile_list),
    
    path('companies/', views.companey_list_create, name='companey-list-create'),
    
    path('api/unlock-token/create/', views.CreateUnlockToken.as_view()),
    path('api/unlock-token/list/', views.ListUnlockTokens.as_view()),
    path('api/unlock-token/add-user/<int:token_id>/', views.AddUserEmailToToken.as_view()),
    path('api/unlock-token/by-email/<str:email>/', views.GetTokenByEmail.as_view()),
    path('update-unlock-token/', views.UpdateUnlockTokenByCode.as_view(), name='update-unlock-token'),
    
]
