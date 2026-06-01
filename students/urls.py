from django.urls import path
from .views import *

urlpatterns = [
    path(
        '',
        student_list,
        name='student_list'
    ),

    path(
        'add/',
        add_student,
        name='add_student'
    ),

    path(
        'edit/<int:pk>/',
        edit_student,
        name='edit_student'
    ),

    path(
        'delete/<int:pk>/',
        delete_student,
        name='delete_student'
    ),

    path(
        'transcript/<int:pk>/',
        student_transcript,
        name='student_transcript'
    ),
]