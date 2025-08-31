from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(ChatbotData)
class UserDetailsAdmin(admin.ModelAdmin):
    list_display=['response']


@admin.register(ChatMessage)
class UserDetailsAdmin(admin.ModelAdmin):
    list_display=['sender_id','receiver_id','msg_data','timestamp']


@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display=['Emp_ID','name','role','password']