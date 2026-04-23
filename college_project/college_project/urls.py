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
# from django.urls import path,include

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('',include('user.urls')),
#     path('custom_admin/',include('custom_admin.urls')),
#     path('admin/', admin.site.urls),
    
#     # API routes
#     path('api/', include('yourapp.urls')),
# ]


# below url patter is fixed version above contain some error 

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # USER APP ROUTES
    path('', include('user.urls')),

    # CUSTOM ADMIN APP ROUTES
    path('custom_admin/', include('custom_admin.urls')),

    # API ROUTES (MAIN BACKEND)
    path('api/', include('api.urls')),
]