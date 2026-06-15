from django.urls import path
from . import views
from .views import (student_dashboard,my_courses,)


urlpatterns = [

    path(
        '',
        views.student_list,
        name='student_list'
    ),

    path(
        'add/',
        views.add_student,
        name='add_student'
    ),

    path(
        'edit/<int:pk>/',
        views.edit_student,
        name='edit_student'
    ),

    path(
        'delete/<int:pk>/',
        views.delete_student,
        name='delete_student'
    ),

    path(
        'transcript/<int:pk>/',
        views.student_transcript,
        name='student_transcript'
    ),

    path(
        'export/pdf/',
        views.export_students_pdf,
        name='export_students_pdf'
    ),

    path(
        'export/excel/',
        views.export_students_excel,
        name='export_students_excel'
    ),

path(
    "students/<int:pk>/",
    views.student_detail,
    name="student_detail"
),

path(
        'dashboard/',
        student_dashboard,
        name='student_dashboard'
    ),

path(
        'my-course_unit/',
        my_courses,
        name='my_courses'
    ),

]