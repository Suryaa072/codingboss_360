from django.db import models
from django.forms import ValidationError

# Create your models here.
class Users(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('vendor','Vendor'),
        ('member', 'Member'),
    )
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='member')
    password = models.CharField(max_length=255)
    mobile =models.CharField(max_length=255,null=True,blank=True)

    def __str__(self):
        return self.name




class Vendor(models.Model):
    name = models.CharField(max_length=255)
    company_url = models.URLField(null=True, blank=True)
    mobile_number = models.CharField(max_length=15, null=True, blank=True)

    def clean(self):
        """
        Ensure at least one of `company_url` or `mobile_number` is provided.
        """
        if not self.company_url and not self.mobile_number:
            raise ValidationError("Either company_url or mobile_number must be provided.")

    def __str__(self):
        return self.name


class Trainer(models.Model):
    user = models.ForeignKey('Quizapp.CustomUser',on_delete=models.CASCADE)
    image = models.ImageField(upload_to='uploads/trainer_images/', null=True, blank=True)
    name = models.CharField(max_length=255,null=True, blank=True)
    mobile_number = models.CharField(max_length=15, null=True, blank=True)
    dob = models.DateField(verbose_name='Date of Birth')
    current_location = models.CharField(max_length=255,null=True, blank=True)
    native_location = models.CharField(max_length=255,null=True, blank=True)
    education = models.JSONField(null=True, blank=True)
    experience = models.JSONField(null=True, blank=True)
    skills = models.JSONField(null=True, blank=True)
    college = models.JSONField(null=True, blank=True)
    linkedin_url=models.CharField(max_length=255,null=True, blank=True)
    github_url=models.CharField(max_length=255,null=True, blank=True)
    website= models.JSONField(null=True, blank=True)
    training_history=models.JSONField(null=True, blank=True)
    projects=models.JSONField(null=True, blank=True)
    resume = models.FileField(upload_to='uploads/Trainer_resume', null=True, blank=True)
    terms_status=models.BooleanField(null=True,blank=True)
    college_student_data=models.JSONField(null=True, blank=True)
    status = models.CharField(max_length=50,null=True,blank=True)
    # def __str__(self):
    #     return self.name



class Organization(models.Model):
    ROLE_CHOICES = [
        ('college', 'College'),
        ('school', 'School'),
        ('company', 'Company'),
        ('other', 'Other'),
        ('trainer','trainer')
    ]

    name = models.CharField(max_length=255, help_text="Name of the organization")
    role_type = models.CharField(max_length=50, choices=ROLE_CHOICES,help_text="Type of organization")
    address = models.TextField(blank=True, help_text="Address of the organization")
    contact_email = models.EmailField(blank=True, help_text="Contact email for the organization")
    phone_number = models.CharField(max_length=20, blank=True, help_text="Phone number")
    established_date = models.DateField(null=True, blank=True, help_text="Date when the organization was established")
    website = models.URLField(blank=True, help_text="Website URL of the organization")
    description = models.TextField(blank=True, help_text="A brief description about the organization")

    def __str__(self):
        return f"{self.name} ({self.get_role_type_display()})"
    
    def save(self, *args, **kwargs):
        if not self.role_type == "":
            self.profileStatus = "not completed"
        super().save(*args, **kwargs)


class CollegeStudent(models.Model):
    user = models.ForeignKey('Quizapp.CustomUser',on_delete=models.CASCADE)
    image = models.ImageField(upload_to='uploads/student_images/', null=True, blank=True)   
    name = models.CharField(max_length=255,null=True, blank=True)
    mobile_number = models.CharField(max_length=15, null=True, blank=True)
    dob = models.DateField(verbose_name='Date of Birth')
    current_location = models.CharField(max_length=255,null=True, blank=True)
    native_location = models.CharField(max_length=255,null=True, blank=True)
    education = models.JSONField(null=True, blank=True)
    experience = models.JSONField(null=True, blank=True)
    skills = models.JSONField(null=True, blank=True)
    college = models.JSONField(null=True, blank=True)
    linkedin_url=models.CharField(max_length=255,null=True, blank=True)
    github_url=models.CharField(max_length=255,null=True, blank=True)
    website= models.JSONField(null=True, blank=True)
    projects=models.JSONField(null=True, blank=True)
    resume = models.FileField(upload_to='uploads/Student_Resume', null=True, blank=True)    
    college_student_data=models.JSONField(null=True, blank=True)
    
    def __str__(self):
        return self.name
    
class Program(models.Model):
    user = models.ForeignKey('Quizapp.CustomUser', on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255, null=True, blank=True)
    program_title = models.CharField(max_length=255, null=True, blank=True)
    event_place = models.CharField(max_length=255, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    no_of_days = models.CharField(max_length=255, null=True, blank=True)
    toc = models.FileField(upload_to='uploads/trainer_toc/', null=True, blank=True)
    status = models.CharField(max_length=255, null=True, blank=True)
    working_days = models.JSONField(null=True, blank=True)  # List of working days
    non_working_days = models.JSONField(null=True, blank=True)  # List of non-working days

    def __str__(self):
        return f"{self.program_title} - {self.company_name}"

class TrainerBooking(models.Model):
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    program = models.ForeignKey(Program, on_delete=models.CASCADE)
    booking_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=[('booked', 'Booked'), ('completed', 'Completed'), ('cancelled', 'Cancelled')], default='booked')

    def __str__(self):
        return f"Booking for {self.trainer.name} on {self.program.program_title}"
    

class Companey(models.Model):
    name=models.CharField(max_length=255,unique=True)
    
    
class UnlockTokenUsers(models.Model):
    unlock_token = models.CharField(max_length=255)
    json_data = models.JSONField()
    users_email = models.JSONField(default=list)  # Store email list as JSON

    def _str_(self):
        return self.unlock_token