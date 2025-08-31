from django.db import models
from django.contrib.auth.models import AbstractUser
import django.utils.timezone as timezone
from django.core.validators import MinValueValidator,MaxValueValidator
# from trainer.models import Organization
# from compiler.models import *
# from compiler.models import Batch

# Create your models here.    
class UserDetails(models.Model):
    name = models.CharField(max_length=50,null=True,blank=True)
    department = models.CharField(max_length=50,null=True,blank=True)
    phone = models.IntegerField(null=True,blank=True)
    file = models.FileField(upload_to='uploads/')
    aadhar_image=models.CharField(max_length=500,null=True,blank=True)
    destination= models.CharField(max_length=200,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    

    def __str__(self) -> str:
        return self.name
    

   
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('member', 'Member'),
    )
    PLAN_CHOICES = (
        ('silver', 'Silver'),
        ('gold', 'Gold'),
        ('platinum', 'Platinum'),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='member')
    location = models.CharField(max_length=255, blank=True, null=True)
    password = models.CharField(max_length=255)
    institute = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(unique=True, db_index=True)
    profileStatus = models.CharField(max_length=255, default="not completed", null=True, blank=True)
    planStatus = models.CharField(max_length=100, choices=PLAN_CHOICES, default='silver', null=True, blank=True)
    otp = models.CharField(max_length=6, blank=True, null=True)  # Field for storing OTP
    batch =models.ForeignKey('compiler.Batch',on_delete=models.CASCADE,null=True,blank=True)

    # ForeignKey to Organization
    organization = models.ForeignKey(
        'trainer.Organization',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="users",  # Reverse relation to get all users in an organization
        help_text="Organization this user belongs to",
    )

    # ManyToManyField configurations for groups and permissions
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        related_name='customuser_set',  # Unique related name for groups
        related_query_name='user',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        related_name='customuser_set',  # Unique related name for user permissions
        related_query_name='user',
    )

    def save(self, *args, **kwargs):
        if not self.profileStatus or self.profileStatus.strip() == "":
            self.profileStatus = "not completed"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    



    # def _str_(self) -> str:
        # return self.user
    






class Customer(models.Model):
    COURSE_CHOICES = (
        ('React Development', 'React Development'),
        ('React Native Development', 'React Native Development'),
        ('Android Java Development', 'Android Java Development'),
        ('PHP Laravel Development', 'PHP Laravel Development'),
        ('Python Django Development', 'Python Django Development')
        # ('member', 'React Native Development'),
    )
    # role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='member')
    username = models.CharField(max_length=50,null=True,blank=True)
    email_id = models.CharField(max_length=255,null=True,blank=True)
    course = models.CharField(max_length=100,choices=COURSE_CHOICES,null=True,blank=True)
    mobile = models.CharField(max_length=10,null=True,blank=True)
    designation= models.CharField(max_length=200,null=True,blank=True)
    college_name = models.CharField(max_length=255,null=True,blank=True)
    address =models.CharField(max_length=255,null=True,blank=True)
    resume= models.FileField(upload_to='uploads/Resume',null=True,blank=True)

    def __str__(self) -> str:
        return self.email_id
    







    
from django.db import models

class StoreChat(models.Model):
    text = models.TextField()  

    def __str__(self) -> str:
        return self.text


class Testimonial(models.Model):
    name= models.CharField(max_length=255,null=True,blank=True)
    rating = models.FloatField(
        validators=[
            MinValueValidator(0.5),
            MaxValueValidator(5.0)
        ]
    )
    image= models.FileField(upload_to='Testimonials/',null=True,blank=True)
    description =models.TextField(max_length=500,null=True,blank=True)


class Contact(models.Model):
    name= models.CharField(max_length=255,null=True,blank=True)
    contact = models.CharField(max_length=255,null=True,blank=True)
    email = models.CharField(max_length=255,null=True,blank=True)

    


class Enquiry(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    mobile_number = models.CharField(max_length=15)
    mail_status = models.CharField(max_length=50, default="pending", null=True, blank=True) 