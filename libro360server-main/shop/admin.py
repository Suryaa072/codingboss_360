from import_export import resources
from import_export.admin import ImportExportModelAdmin
from django.contrib import admin
from .models import *# Register your models here.



class UserCategoryResource(resources.ModelResource):
    class Meta:
        model =UserCategory
@admin.register(UserCategory)
class UserCategoryAdmin(ImportExportModelAdmin):
    resource_classes = [UserCategoryResource]
    list_display =['id','user_id','name','image']


class UserProductResource(resources.ModelResource):
    class Meta:
        model =UserProducts
        
@admin.register(UserProducts)
class UserProductAdmin(ImportExportModelAdmin):
    resource_classes = [UserProductResource]
    list_display =['user_id','category_id','product_name','product_image','product_price']

@admin.register(Category)
class Category(ImportExportModelAdmin):
    list_display =['id','name']


@admin.register(Product)
class Product(ImportExportModelAdmin):
    list_display =['category_id','product_name']
