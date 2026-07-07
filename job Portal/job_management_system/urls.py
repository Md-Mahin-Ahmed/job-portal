from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from job_management_system.views import *



from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from django.urls import path, include, re_path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',loginPage,name='login'),
    path('logout/',logoutPage,name='logout'),
    path('registrationPage/',registrationPage,name='registration'),
    path('changePasswordPage/',changePasswordPage,name='changePassword'),
    path('dashboardPage',dashboardPage,name='dashboard'),
    path('addJob',addJob,name='addJob'),
    path('jobList',jobList,name='jobList'),
    path('editJob/<int:id>',editJob,name='editJob'),
    path('deleteJob/<int:id>',deleteJob,name='deleteJob'),
    path('applyJob/<int:id>',applyJob,name='applyJob'),
    path('myApplications/',myApplications,name='myApplications'),
    path('who_applied/<int:id>',who_applied,name='who_applied'),
    path('applicationList',applicationList,name='applicationList'),
    path('deleteApplication/<int:id>',deleteApplication,name='deleteApplication'),
    
    path('shortist/<int:id>',shortist,name='shortist'),
    path('reject/<int:id>',reject,name='reject'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



urlpatterns+=re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATIC_ROOT}),
urlpatterns+=re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),

