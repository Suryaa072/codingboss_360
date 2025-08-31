import csv
from django.contrib import admin
from django.http import HttpResponse
from .models import *

from import_export import resources
from import_export.admin import ImportExportModelAdmin

# Register your models here.
@admin.register(UserDetails)
class UserDetailsAdmin(admin.ModelAdmin):
    list_display=['name','department','phone','file','aadhar_image','destination']



@admin.register(CustomUser)
class CustomUserAdmin(ImportExportModelAdmin):
    list_display = ('id','username', 'email', 'role', 'organization')  # Display organization in the admin
    list_filter = ('role', 'organization')

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display =['username','email_id','course','mobile','designation','college_name','address','resume']



