from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.report_dashboard,
        name='report_dashboard'
    ),

    path(
        'students/',
        views.student_report,
        name='student_report'
    ),

    path(
        'results/',
        views.result_report,
        name='result_report'
    ),

    path(
        'performance/',
        views.performance_report,
        name='performance_report'
    ),

    path(
        'students/pdf/',
        views.export_student_pdf,
        name='export_student_pdf'
    ),

    path(
        'students/excel/',
        views.export_student_excel,
        name='export_student_excel'
    ),
    path(
        'results/pdf/',
        views.export_result_pdf,
        name='export_result_pdf'
    ),

    path(
        'results/excel/',
        views.export_result_excel,
        name='export_result_excel'
    ),
]



