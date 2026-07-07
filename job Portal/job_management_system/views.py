from django.shortcuts import render, redirect,HttpResponse
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from myApp.models import *


def registrationPage(request):
    if request.method =="POST":
        username = request.POST.get('username') 
        full_name = request.POST.get('full_name')        
        user_type = request.POST.get('user_type')
        email = request.POST.get('email')
        password = request.POST.get('password')        
        confirm_password = request.POST.get('confirm_password')
        
        user_exist = UserInfoModel.objects.filter(username=username).exists()
        email_exist = UserInfoModel.objects.filter(email=email).exists()
        
        if user_exist or email_exist:
            
            return HttpResponse("User Already Exist")
        elif password==confirm_password:
            UserInfoModel.objects.create_user(
                username = username,
                full_name = full_name,
                user_type = user_type,
                email = email,
                password = password,
            )
            return redirect('login')
    return render(request,"auth/registration.html")



def loginPage(request):
    if request.method =="POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user =  authenticate(request, username=username, password=password)
        if user:
            login(request,user)
            return redirect('dashboard')
        else:
            return redirect('registration')
            
    return render(request,"auth/login.html")
@login_required
def homePage(request):
    return render(request,'home/home.html')

def logoutPage(request):
    logout(request)
    return redirect('login')




@login_required
def changePasswordPage(request):
    if request.method == "POST":
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        pasword_check = check_password(old_password,request.user.password)
        if pasword_check:
            if new_password==confirm_password:
                request.user.set_password(new_password)
                request.user.save()
                return redirect('login')
    
    
    
    return render(request,"auth/change_password.html")
    
@login_required    
def dashboardPage(request):
    jobList = JobAddModel.objects.all()
    context = {
        'jobList':jobList,
    }
    
    return render(request,"dashboard/dashboard.html",context)




@login_required    
def addJob(request):    
    if request.method == "POST":
        job_titel = request.POST.get('job_titel')
        company_name = request.POST.get('company_name')
        location = request.POST.get('location')
        position = request.POST.get('position')
        experience = request.POST.get('experience')
        key_skills = request.POST.get('key_skills')
        salary = request.POST.get('salary')
        deadline = request.POST.get('deadline')
        job_descriptions = request.POST.get('job_descriptions')
        
        
        saveData = JobAddModel(
            job_titel = job_titel,
            company_name = company_name,
            location = location,
            position =position,
            experience = experience,
            key_skills = key_skills,
            salary = salary,
            job_descriptions = job_descriptions,
            deadline = deadline,
            created_by = request.user,
        )
        
        saveData.save()
    return render(request,"job/addJob.html")

@login_required    
def editJob(request,id):    
    job_data = JobAddModel.objects.get(id=id)
    if request.method == "POST":
        job_titel = request.POST.get('job_titel')
        company_name = request.POST.get('company_name')
        location = request.POST.get('location')
        position = request.POST.get('position')
        experience = request.POST.get('experience')
        key_skills = request.POST.get('key_skills')
        salary = request.POST.get('salary')
        deadline = request.POST.get('deadline')
        job_descriptions = request.POST.get('job_descriptions')
        
        
        saveData = JobAddModel(
            id=id,
            job_titel = job_titel,
            company_name = company_name,
            location = location,
            position =position,
            experience = experience,
            key_skills = key_skills,
            salary = salary,
            job_descriptions = job_descriptions,
            deadline = deadline,
            created_by = request.user,
        )
        
        saveData.save()
        return redirect('applicationList')
        
    context={
        'job_data':job_data
    }
    return render(request,"job/editJob.html",context)
@login_required
def deleteJob(request,id):
    JobAddModel.objects.get(id=id).delete()
    return redirect('jobList')
@login_required
def jobList(request):
#     created_by = JobAddModel.objects.get(created_by = request.user.username)
    job_data = JobAddModel.objects.filter(created_by =   request.user )
    context = {
        'job_data':job_data
    }
    
    return render(request,'job/jobList.html',context)


@login_required
def applyJob(request,id):
    job_id = JobAddModel.objects.get(id=id)    
    if request.method == "POST":   
           
        status = "Pending"
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        experience = request.POST.get('experience')
        skills = request.POST.get('skills')
        resume = request.FILES.get('resume')
        message = request.POST.get('message')
        
        
        saveData = JobApplyModel(            
            job_name = job_id.job_titel,
            jon_position = job_id.position,
            company_name = job_id.company_name,
            fullname = request.user.full_name,
            email = request.user.email,
            phone = phone,
            experience = experience,
            skills = skills,
            resume = resume,
            message = message,
            created_by = request.user,
            status = status,
        )
        
        saveData.save()
    context={
        'job_id':job_id,
    }
    return render(request,"job/applyJob.html")

@login_required
def applicationList(request):
    application_data = JobApplyModel.objects.all()
    context = {
        'application_data':application_data
    }
    
    return render(request,'job/applicationList.html',context)

def deleteApplication(request,id):
    JobApplyModel.objects.get(id=id).delete()
    return redirect('applicationList')

@login_required
def myApplications(request):
    myApplication_data = JobApplyModel.objects.filter(created_by = request.user)
    context = {
        'myApplication_data':myApplication_data
    }
    return render(request,'job/myApplications.html',context)


def who_applied(request,id):
    job_title = JobAddModel.objects.get(id=id)    
    job_name = JobApplyModel.objects.filter(job_name = job_title)
    context = {
        'job_name':job_name
    }
    return render(request,'job/who_applied.html',context)


def shortist(request,id):
    applicants_id = JobApplyModel.objects.get(id=id)
    applicants_id.status = "Shortisted"
    
    applicants_id.save()
    return redirect('applicationList')

def reject(request,id):
    applicants_id = JobApplyModel.objects.get(id=id)
    applicants_id.status = "Rejected"
    
    applicants_id.save()
    return redirect('applicationList')