from django.urls import path
from .import views
from .views import MyTokenObtainPairView

from rest_framework_simplejwt.views import (
    
    TokenRefreshView,
)
urlpatterns = [

    path('token/',MyTokenObtainPairView .as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
 
    path('detailed-users-by-college/', views.detailed_users_grouped_by_college),
    # login urls
    path('users/', views.get_user),
    #  path('chat/login/',views.login_user),
    path('users/login/', views.login_user),
    path('send-otp/', views.send_otp, name='send_otp'),
    path('create-user/', views.create_user, name='create_user'),
    path('users/update/', views.update_user),

    #  user form
    path('create-customer', views.create_customer),
    path('customers/<int:id>', views.get_customers),

    path('create-testimonial/', views.create_testimonial,
         name='create-testimonial'),
    path('get-testimonial/', views.get_testimonial, name='get-testimonial'),


    path('post-query/', views.create_contact, name='post-enqueries'),
    path('get-testimonial/', views.get_testimonial, name='get-testimonial'),


    path('enquiry/',views.post_enquiry, name="post enquiry"),
    
    path('api/send-bulk-emails/', views.send_bulk_emails, name='send_bulk_emails'),
    path('upload-email-form/', views.email_upload_form, name='upload_email_form'),
    # path('api/send-bulk-emails/', send_bulk_emails, name='send_bulk_emails'),
]
