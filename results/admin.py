from django.contrib import admin
from .models import Result


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'course_unit',
        'semester',
        'total',
        'grade',
        'gpa',
        'status'
    )

    list_filter = (
        'semester',
        'grade',
        'course_unit',
    )

    search_fields = (
        'student__reg_no',
        'student__first_name',
        'student__last_name',
        'course_unit__name'
    )

    ordering = (
        '-id',
    )