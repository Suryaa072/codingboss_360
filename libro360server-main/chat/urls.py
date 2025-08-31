
from django.urls import path
from .import views

urlpatterns = [

   
    path('chatbot-data/', views.post_chat),
    path('get/chatbot-data/', views.get_chat),
    path('create-user/',views.create_user),
    path('login/',views.login_user),
    path('total-users/',views.get_user),
    path('info/',views.user_info),
    path('post-chat/',views.message),
    path('chat/messages/',views.get_message),
    path('user-info/<int:mobile>/', views.get_user_info, name='user-info-detail'),
]



