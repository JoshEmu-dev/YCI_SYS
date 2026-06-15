from django.contrib import admin
from .models import Student, Programme, Intake


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'reg_no',
        'first_name',
        'last_name',
        'programme',
        'intake',
        'academic_year',
        'semester',
        'year_of_study',
    )

    list_filter = (
        'programme',
        'intake',
        'academic_year',
        'semester',
    )

    search_fields = (
        'reg_no',
        'first_name',
        'last_name',
    )


@admin.register(Programme)
class ProgrammeAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'level',
        'duration_years',
    )

    search_fields = (
        'name',
        'level',
    )


@admin.register(Intake)
class IntakeAdmin(admin.ModelAdmin):

    list_display = (
        'name',
    )

    search_fields = (
        'name',
    )