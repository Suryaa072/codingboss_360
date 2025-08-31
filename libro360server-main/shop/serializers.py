from rest_framework import serializers
from .models import *
from .serializers import *
from Quizapp.serializers import UserSerializer


class UserCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = UserCategory
        fields =['user_id','name','image']

class UserProductsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProducts
        fields =['category_id','product_name','product_image','product_price']


# ====================================================================



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields =['name','image']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields =['category_id','product_name','product_image']


