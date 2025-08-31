from django.contrib import admin
import csv
from django.http import HttpResponse
from .models import *
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import *
# Register your models here.

@admin.register(Vendor)
class VendorAdmin(ImportExportModelAdmin):
    list_display = ['id','name','company_url','mobile_number']
    
@admin.register(Trainer)
class TrainerAdmin(ImportExportModelAdmin):
    list_display = ['id','image','name','mobile_number','dob','current_location','native_location','education','experience','skills','college','linkedin_url','github_url','website','training_history','projects','resume','terms_status','college_student_data']
    
# admin.py
from django.contrib import admin
from .models import Companey

@admin.register(Companey)
class CompaneyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)



@admin.register(Organization)
class OrganizationAdmin(ImportExportModelAdmin):
    list_display = ('name', 'role_type', 'contact_email', 'phone_number')
    search_fields = ('name', 'role_type', 'contact_email')
    list_filter = ('role_type',)

@admin.register(Program)
class Trainer_program(admin.ModelAdmin):
    list_display=['id','user', 'company_name', 'program_title', 'event_place', 'location', 'start_date', 'end_date', 'no_of_days', 'toc', 'status','working_days','non_working_days']


@admin.register(UnlockTokenUsers)
class UnlockTokenUsersAdmin(admin.ModelAdmin):
    list_display = ('id', 'unlock_token','json_data','users_email')
    search_fields = ('unlock_token',)