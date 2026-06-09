from django.shortcuts import render
from django.db.models import Avg

from students.models import Student
from lecturers.models import Lecturer
from subjects.models import Subject
from results.models import Result
from django.contrib.auth.decorators import login_required

@login_required
def admin_dashboard(request):

    total_students = Student.objects.count()

    total_lecturers = Lecturer.objects.count()

    total_subjects = Subject.objects.count()

    total_results = Result.objects.count()

    pass_count = Result.objects.filter(
        remark="PASS"
    ).count()

    fail_count = Result.objects.filter(
        remark="FAIL"
    ).count()

    average_gpa = Result.objects.aggregate(
        Avg("gpa")
    )["gpa__avg"]

    pass_rate = 0

    if total_results > 0:

        pass_rate = round(
            (pass_count / total_results) * 100,
            2
        )


    recent_results = Result.objects.order_by(
        '-created_at'
    )[:10]

    context = {

        "total_students": total_students,

        "total_lecturers": total_lecturers,

        "total_subjects": total_subjects,

        "total_results": total_results,

        "pass_count": pass_count,

        "fail_count": fail_count,

        "pass_rate": pass_rate,

        "average_gpa": average_gpa,

        # ADD THIS HERE
        "recent_results": recent_results,

    }

    return render(
        request,
        "dashboard/admin_dashboard.html",
        context
    )



@login_required
def lecturer_dashboard(request):

    total_students = Student.objects.count()

    total_subjects = Subject.objects.count()

    total_results = Result.objects.count()

    pass_count = Result.objects.filter(
        remark='PASS'
    ).count()

    context = {

        'total_students': total_students,
        'total_subjects': total_subjects,
        'total_results': total_results,
        'pass_count': pass_count,

    }

    return render(
        request,
        'lecturers/lecturer_dashboard.html',
        context
    )

@login_required
def student_dashboard(request):

    return render(
        request,
        "dashboard/student_dashboard.html"
    )


def parent_dashboard(request):

    return render(
        request,
        "dashboard/parent_dashboard.html"
    )


