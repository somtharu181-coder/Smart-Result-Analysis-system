from django.urls import path

from .views import (
    SchoolClassAPI,
    StudentAPI,
    MarksUploadAPI,
    LoginAPI,
    LogoutAPI
)

# from below the description of hte path for the different class / function / operation

urlpatterns = [
    # AUTH
    path('login/', LoginAPI.as_view(), name='login'),
    path('logout/', LogoutAPI.as_view(), name='logout'),

    # SCHOOL CLASS
    path('classes/', SchoolClassAPI.as_view(), name='classes'),

    # STUDENT
    path('students/', StudentAPI.as_view(), name='students'),

    # MARKS UPLOAD (EXCEL)
    path('upload-marks/', MarksUploadAPI.as_view(), name='upload-marks'),
]


# below url path are somewhere inadequate to meet our student recomendation system 

# from django.urls import path
# from . import views
# from .apiviews import upload_file
# urlpatterns = [
#     path('',views.login,name='login'),
#     # path('singin',views.singin,name='singin'),
#     path('student_form',views.student_form,name='student_form'),
#     path('add_student',views.add_student,name='add_student'),
#     path('upload',views.upload,name='upload'),
#     path('uploaded_form',views.uploaded_form,name='uploaded_form'),
#     path('admin_login',views.admin_login,name="admin_login"),
#     path('admin_dashboard',views.admin_dashboard,name="admin_dashboard"),
#     path('dashboard',views.dashboard,name="dashboard"),
#     path('logout_view',views.logout_view,name="logout_view"),
#     path('api/file_upload/',upload_file)
# ]

