"""
URL configuration for college_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# from django.contrib import admin
# from django.urls import path
# from .import views

# urlpatterns = [
#     path('',views.index,name='index'),
#     path('search',views.search,name='search'),
#     path('admin',views.admin,name="admin"),
# ]

# above code have some error 

#  creating the url patter for the user so that he/she can search there result 
from django.urls import path
from .views import StudentSearchResultView

urlpatterns = [
    path('search/', StudentSearchResultView.as_view(), name='student-search'),
]