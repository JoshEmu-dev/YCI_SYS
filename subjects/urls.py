from django.urls import path
from .views import *

urlpatterns = [

    path(
        '',
        subject_list,
        name='subject_list'
    ),

    path(
        'add/',
        add_subject,
        name='add_subject'
    ),

    path(
        'edit/<int:pk>/',
        edit_subject,
        name='edit_subject'
    ),

    path(
        'delete/<int:pk>/',
        delete_subject,
        name='delete_subject'
    ),
]