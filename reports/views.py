from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from students.models import Student
from results.models import Result
from course_unit.models import Course
from django.db.models import Avg, Max, Min
from reportlab.pdfgen import canvas
from openpyxl import Workbook


@login_required
def report_dashboard(request):

    if not request.user.is_superuser:
        return redirect('admin_dashboard')

    context = {
        'student_count': Student.objects.count(),
        'result_count': Result.objects.count(),
        'course_count': Course.objects.count(),
    }

    return render(
        request,
        'reports/report_dashboard.html',
        context
    )


@login_required
def student_report(request):

    if not request.user.is_superuser:
        return redirect('admin_dashboard')

    students = Student.objects.all()

    return render(
        request,
        'reports/student_report.html',
        {
            'students': students
        }
    )


@login_required
def result_report(request):

    if not request.user.is_superuser:
        return redirect('admin_dashboard')

    results = Result.objects.all()

    return render(
        request,
        'reports/result_report.html',
        {
            'results': results
        }
    )



@login_required
def performance_report(request):
    results = Result.objects.select_related(
        'student',
        'course',
        'semester'
    )
    total_results = results.count()

    average_gpa = results.aggregate(
        Avg('gpa')
    )['gpa__avg'] or 0

    highest_gpa = results.aggregate(
        Max('gpa')
    )['gpa__max'] or 0

    lowest_gpa = results.aggregate(
        Min('gpa')
    )['gpa__min'] or 0

    pass_count = results.filter(
        remark='PASS'
    ).count()

    fail_count = results.filter(
        remark='FAIL'
    ).count()

    pass_rate = 0

    if total_results > 0:
        pass_rate = round(
            (pass_count / total_results) * 100,
            1
        )

    context = {
        'results': results,
        'total_results': total_results,
        'average_gpa': round(average_gpa, 2),
        'highest_gpa': highest_gpa,
        'lowest_gpa': lowest_gpa,
        'pass_count': pass_count,
        'fail_count': fail_count,
        'pass_rate': pass_rate,
    }

    return render(
        request,
        'reports/performance_report.html',
        context
    )


@login_required
def export_student_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="student_report.pdf"'
    )

    p = canvas.Canvas(response)

    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, 800, "YCI Student Report")

    y = 760

    students = Student.objects.all()

    for student in students:

        full_name = f"{student.first_name} {student.last_name}"

        p.drawString(
            50,
            y,
            f"{student.reg_no} - "
            f"{full_name} - "
            f"{student.programme}"
        )

        y -= 20

        if y < 50:
            p.showPage()
            y = 800

    p.save()

    return response

@login_required
def export_student_excel(request):

    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Students"

    sheet.append([
        "Reg Number",
        "Full Name",
        "Username",
        "Gender",
        "Programme",
        "Year"
    ])

    students = Student.objects.all()

    for student in students:
        sheet.append([
            student.reg_no,
            f"{student.first_name} {student.last_name}",
            student.user.username if student.user else "N/A",
            student.gender,
            student.programme.name if student.programme else "",
            student.year_of_study
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = (
        'attachment; filename="student_report.xlsx"'
    )

    workbook.save(response)

    return response

@login_required
def export_result_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="result_report.pdf"'
    )

    p = canvas.Canvas(response)

    p.setTitle("YCI Result Report")

    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, 800, "YCI Result Report")

    p.setFont("Helvetica", 11)
    p.drawString(50, 780, "Student Examination Results")

    y = 750

    results = Result.objects.select_related(
        'student',
        'course',
        'semester'
    )

    for result in results:

        line = (
            f"{result.student} | "
            f"{result.subject} | "
            f"Total: {result.total} | "
            f"Grade: {result.grade} | "
            f"GPA: {result.gpa}"
        )

        p.drawString(40, y, line)

        y -= 20

        if y < 50:
            p.showPage()
            y = 800

    p.save()

    return response
@login_required
def export_result_excel(request):

    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Results Report"

    sheet.append([
        "Student",
        "Subject",
        "Semester",
        "Coursework",
        "Test",
        "Exam",
        "Total",
        "Grade",
        "GPA",
        "Remark"
    ])

    results = Result.objects.select_related(
        'student',
        'course',
        'semester'
    )

    for result in results:

        sheet.append([
            str(result.student),
            str(result.course),
            str(result.semester),
            result.total_coursework,
            result.test,
            result.exam,
            result.total,
            result.grade,
            result.gpa,
            result.remark
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = (
        'attachment; filename="result_report.xlsx"'
    )

    workbook.save(response)

    return response