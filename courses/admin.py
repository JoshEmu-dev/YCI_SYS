from django.contrib import admin
from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        'code',
        'course_name',
        'credit_units'
    )

    search_fields = (
        'code',
        'course_name'
    )