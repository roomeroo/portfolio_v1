from django.contrib import admin
from django.urls import path
from portfolio.views import index, contact, about_me, projects

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name="index"),
    path('about/', about_me, name="about"),
    path('projects/', projects, name="projects"),
    path('contact/', contact, name="contact"),  
]
