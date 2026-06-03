from django.urls import path
from .views import *

urlpatterns = [

    path(
        '',
        lecturer_list,
        name='lecturer_list'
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

]