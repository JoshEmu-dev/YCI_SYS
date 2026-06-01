from django.urls import path
from .views import *

urlpatterns = [

    path(
        'admin-dashboard/',
        admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'lecturer-dashboard/',
        lecturer_dashboard,
        name='lecturer_dashboard'
    ),

    path(
        'student-dashboard/',
        student_dashboard,
        name='student_dashboard'
    ),

    path(
        'parent-dashboard/',
        parent_dashboard,
        name='parent_dashboard'
    ),
]