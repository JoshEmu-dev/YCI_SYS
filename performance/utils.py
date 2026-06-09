from django.db.models import Avg, Sum
from results.models import Result
from .models import Performance


def update_performance(student, semester):

    results = Result.objects.filter(
        student=student,
        semester=semester
    )

    if not results.exists():
        return

    total_marks = sum(result.total for result in results)

    average = total_marks / results.count()

    average_gpa = results.aggregate(
        Avg('gpa')
    )['gpa__avg'] or 0

    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    Performance.objects.update_or_create(
        student=student,
        semester=semester,
        defaults={
            'total_marks': total_marks,
            'average': average,
            'gpa': average_gpa,
            'grade': grade
        }
    )