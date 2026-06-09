from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'reg_no',
        'first_name',
        'last_name',
        'programme',
        'year_of_study'
    )

    search_fields = (
        'reg_no',
        'first_name',
        'last_name'
    )

