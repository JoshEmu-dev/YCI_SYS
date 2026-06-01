from django.contrib import admin
from .models import Result


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'subject',
        'semester',
        'total',
        'grade',
        'gpa'
    )

    list_filter = (
        'semester',
        'grade'
    )