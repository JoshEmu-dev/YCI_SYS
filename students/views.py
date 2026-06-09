from django.shortcuts import (render,redirect,get_object_or_404)
from django.db.models import Avg
from datetime import date
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from openpyxl import Workbook
from .models import Student
from .forms import StudentForm
from results.models import Result
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from subjects.models import Subject







def student_list(request):

    students = Student.objects.all()

    male_count = students.filter(
        gender="Male"
    ).count()

    female_count = students.filter(
        gender="Female"
    ).count()

    context = {
        "students": students,
        "male_count": male_count,
        "female_count": female_count,
    }

    return render(
        request,
        "students/student_list.html",
        context
    )


def add_student(request):

    if request.method == "POST":

        form = StudentForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect(
                'student_list'
            )

    else:

        form = StudentForm()

    return render(
        request,
        'students/add_student.html',
        {
            'form': form
        }
    )


def edit_student(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():

            form.save()

            return redirect(
                'student_list'
            )

    else:

        form = StudentForm(
            instance=student
        )

    return render(
        request,
        'students/edit_student.html',
        {
            'form': form,
            'student': student
        }
    )


def delete_student(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    if request.method == "POST":

        student.delete()

        return redirect(
            'student_list'
        )

    return render(
        request,
        'students/delete_student.html',
        {
            'student': student
        }
    )


def student_transcript(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    results = Result.objects.filter(
        student=student
    )

    average_gpa = results.aggregate(
        Avg('gpa')
    )['gpa__avg'] or 0

    cgpa = round(
        average_gpa,
        2
    )

    if cgpa >= 4.5:
        remark = "Excellent"

    elif cgpa >= 3.5:
        remark = "Very Good"

    elif cgpa >= 2.5:
        remark = "Good"

    elif cgpa >= 2.0:
        remark = "Fair"

    else:
        remark = "Poor"

    context = {
        "student": student,
        "results": results,
        "average_gpa": average_gpa,
        "cgpa": cgpa,
        "remark": remark,
        "date_generated": date.today(),
    }

    return render(
        request,
        "students/student_transcript.html",
        context
    )

def export_students_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="students.pdf"'
    )

    p = canvas.Canvas(response)

    p.setFont("Helvetica-Bold", 16)
    p.drawString(
        50,
        800,
        "YCI Student List"
    )

    y = 760

    students = Student.objects.all()

    p.setFont("Helvetica", 10)

    for student in students:

        p.drawString(
            50,
            y,
            f"{student.reg_no} | "
            f"{student.full_name} | "
            f"{student.programme}"
        )

        y -= 20

        if y < 50:

            p.showPage()

            y = 800

    p.save()

    return response


def export_students_excel(request):

    workbook = Workbook()

    sheet = workbook.active

    sheet.title = "Students"

    sheet.append([
        "Registration No",
        "Username",
        "First Name",
        "Last Name",
        "Gender",
        "Programme",
        "Year"
    ])

    students = Student.objects.all()

    for student in students:

        sheet.append([
            student.reg_no,
            student.user.username if student.user else "",
            student.first_name,
            student.last_name,
            student.gender,
            student.programme,
            student.year_of_study
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = (
        'attachment; filename="students.xlsx"'
    )

    workbook.save(response)

    return response

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)

    return render(
        request,
        "students/student_detail.html",
        {"student": student}
    )

@login_required
def student_dashboard(request):

    student = Student.objects.filter(
        user=request.user
    ).first()

    if not student:
        return render(
            request,
            'dashboard/student_dashboard.html',
        )

    results = Result.objects.filter(
        student=student
    )

    total_courses = results.count()

    average_score = results.aggregate(
        Avg('total')
    )['total__avg'] or 0

    current_gpa = results.aggregate(
        Avg('gpa')
    )['gpa__avg'] or 0

    recent_results = results.order_by(
        '-created_at'
    )[:5]

    context = {
        'student': student,
        'current_gpa': round(current_gpa, 2),
        'total_courses': total_courses,
        'average_score': round(average_score, 1),
        'recent_results': recent_results,
    }

    return render(
        request,
        'dashboard/student_dashboard.html',
        context
    )

@login_required
def my_courses(request):

    courses = Subject.objects.all()

    return render(
        request,
        'students/my_courses.html',
        {
            'courses': courses
        }
    )