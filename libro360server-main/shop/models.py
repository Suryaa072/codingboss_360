from django.db import models
from Quizapp.models import CustomUser
# Create your models here.

class UserCategory(models.Model):
    user =models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    name = models.CharField(max_length=100,null=True,blank=True)
    image = models.FileField(upload_to='uploads/category')
    

    def __str__(self) -> str:
        return self.name
    
class UserProducts(models.Model):
    category= models.ForeignKey(UserCategory,on_delete=models.CASCADE)
    user =models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    product_name = models.CharField(max_length=255,null=True,blank=True)
    product_image = models.CharField(max_length=255,null=True,blank=True)
    product_price= models.IntegerField(null=True,blank=True)

    def __str__(self) -> str:
        return self.product_name
    

# ===========================================================



class Category(models.Model):
    name = models.CharField(max_length=100,null=True,blank=True)
    image = models.CharField(max_length=255,null=True,blank=True)
    

    def __str__(self) -> str:
        return self.name
    
class Product(models.Model):
    category_id =models.ForeignKey(Category,on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100,null=True,blank=True)
    product_image = models.CharField(max_length=255,null=True,blank=True)

    def __str__(self) -> str:
        return self.product_name
    