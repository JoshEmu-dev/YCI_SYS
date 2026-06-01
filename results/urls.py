from django.urls import path

from .views import (
    result_list,
    add_result,
    edit_result,
    delete_result,
    student_transcript
)

urlpatterns = [

    path(
        '',
        result_list,
        name='result_list'
    ),

    path(
        'add/',
        add_result,
        name='add_result'
    ),

    path(
        'edit/<int:pk>/',
        edit_result,
        name='edit_result'
    ),

    path(
        'delete/<int:pk>/',
        delete_result,
        name='delete_result'
    ),

    path(
        'transcript/<int:student_id>/',
        student_transcript,
        name='student_transcript'
    ),

]