from django.urls import path
from .views import *

urlpatterns = [

    path(
        '',
        lecturer_list,
        name='lecturer_list'
    ),

    path(
        'dashboard/',
        lecturer_dashboard,
        name='lecturer_dashboard'
    ),

    path(
        'add/',
        add_lecturer,
        name='add_lecturer'
    ),

    path(
        'edit/<int:id>/',
        edit_lecturer,
        name='edit_lecturer'
    ),

    path(
        'delete/<int:id>/',
        delete_lecturer,
        name='delete_lecturer'
    ),

    path(
        'my-courses/',
        my_courses,
        name='my_courses'
    ),

    path(
        'students/',
        my_students,
        name='my_students'
    ),

    path(
        'performance/',
        performance_detail,
        name='performance_detail'
    ),

]