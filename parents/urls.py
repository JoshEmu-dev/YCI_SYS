from django.urls import path

from dashboard.views import parent_dashboard
from .views import (
    parent_list,
    add_parent,
    edit_parent,
    delete_parent,
    parent_dashboard,
    child_profile,
    parent_results,
    parent_attendance,
    report_card
)

urlpatterns = [

    path(
        '',
        parent_list,
        name='parent_list'
    ),

    path(
        'add/',
        add_parent,
        name='add_parent'
    ),

    path(
        'edit/<int:pk>/',
        edit_parent,
        name='edit_parent'
    ),

    path(
        'delete/<int:pk>/',
        delete_parent,
        name='delete_parent'
    ),
path(
        'parent_record/',
        parent_dashboard,
        name='parent_dashboard'
    ),
path(
    'child-profile/',
    child_profile,
    name='child_profile'
),
path(
    'results/',
    parent_results,
    name='parent_results'
),
path(
    'attendance/',
    parent_attendance,
    name='parent_attendance'
),
path(
    'report-card/',
    report_card,
    name='report_card'
),

]