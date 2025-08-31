from django.db import models

# Create your models here.
  

class ChatbotData(models.Model):
    response = models.JSONField()  # Store JSON data here
    





class Users(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('member', 'Member'),
    )
    Emp_ID = models.CharField(max_length=255, primary_key=True)  # Primary Key
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='member')
    password = models.CharField(max_length=255)
    mobile =models.CharField(max_length=255,null=True,blank=True)

    def __str__(self):
        return self.name



class ChatMessage(models.Model):
    sender_id = models.ForeignKey(
        Users, on_delete=models.CASCADE, related_name='sent_messages'
    )
    receiver_id = models.ForeignKey(
        Users, on_delete=models.CASCADE, related_name='received_messages'
    )
    msg_data = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"From {self.sender_id} to {self.receiver_id} at {self.timestamp}"
    
class UserOsInfo(models.Model):
    user = models.ForeignKey(Users,on_delete=models.CASCADE)
    info =models.JSONField()

    def __str__(self):
        return self.user.name
