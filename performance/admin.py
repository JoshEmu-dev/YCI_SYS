from django.contrib import admin
from .models import Performance

@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'semester',
        'total_marks',
        'average',
        'gpa',
        'grade'
    )

    search_fields = (
        'student__first_name',
        'student__last_name',
        'student__reg_no'
    )