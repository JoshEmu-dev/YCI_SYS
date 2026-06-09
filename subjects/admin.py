from django.contrib import admin
from .models import Subject


class SubjectAdmin(admin.ModelAdmin):

    list_display = (
        'code',
        'name',
        'credit_units',
        'semester',
        'lecturer'
    )

    search_fields = (
        'code',
        'name'
    )


admin.site.register(Subject, SubjectAdmin)