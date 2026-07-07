from django.db import models
from django.contrib.auth.models import AbstractUser


class UserInfoModel(AbstractUser):
    USER_TYPE= [
        ("Employee","Employee"),
        ("Applicants","Applicants"),
    ]
    
    user_type = models.CharField(choices=USER_TYPE, max_length=50)
    full_name = models.CharField(max_length=150,null=True)
    def __str__(self):
        return self.username
    

    

class JobAddModel(models.Model):
    job_titel = models.CharField(max_length=150,null=True)
    company_name = models.CharField(max_length=150,null=True)
    location = models.CharField(max_length=150,null=True)
    position = models.CharField(max_length=250,null=True)
    experience = models.CharField(max_length=150,null=True)
    key_skills = models.CharField(max_length=150,null=True)
    salary = models.CharField(max_length=250,null=True)
    deadline = models.DateField(auto_now=True,null=True)
    job_descriptions = models.TextField(null=True)
    created_by = models.ForeignKey(UserInfoModel, on_delete=models.CASCADE,null=True)
    created_date = models.DateField(auto_now_add=True,null=True)
    
    def __str__(self):
        return self.job_titel
# Create your models here.


class JobApplyModel(models.Model):
    job_name = models.CharField(max_length=150,null=True)
    jon_position = models.CharField(max_length=150,null=True)
    fullname = models.CharField(max_length=150,null=True)
    email = models.EmailField(max_length=150,null=True)
    phone = models.CharField(max_length=150,null=True)
    company_name = models.CharField(max_length=150,null=True)
    experience = models.CharField(max_length=150,null=True)
    skills = models.CharField(max_length=150,null=True)
    resume = models.FileField(upload_to='media/resume', null=True)
    message = models.CharField(max_length=150,null=True)
    created_by = models.CharField(max_length=150,null=True)
    status = models.CharField(max_length=50,null=True)
    def __str__(self):
        return self.fullname
    