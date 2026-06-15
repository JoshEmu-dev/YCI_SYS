from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Q
from .models import Student
from .forms import StudentForm
from results.models import Result
from course_unit.models import Course
from django.http import HttpResponse
from openpyxl import Workbook




@login_required
def student_list(request):
    query = request.GET.get('q', '')

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(reg_no__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query)
        )

    context = {
        'students': students,
        'query': query,
        'male_count': students.filter(gender='Male').count(),
        'female_count': students.filter(gender='Female').count(),
    }

    return render(
        request,
        'students/student_list.html',
        context
    )


@login_required
def add_student(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(
        request,
        'students/add_student.html',
        {'form': form}
    )


@login_required
def edit_student(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/edit_student.html',
        {
            'form': form,
            'student': student
        }
    )


@login_required
def delete_student(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/delete_student.html',
        {'student': student}
    )


@login_required
def student_detail(request, pk):

    student = get_object_or_404(Student, pk=pk)

    return render(
        request,
        'students/student_detail.html',
        {'student': student}
    )


@login_required
def my_courses(request):

    courses = Course.objects.all()

    return render(
        request,
        'students/my_courses.html',
        {
            'courses': courses
        }
    )


@login_required
def student_dashboard(request):

    student = Student.objects.filter(
        user=request.user
    ).first()

    if not student:
        return render(
            request,
            'dashboard/student_dashboard.html'
        )

    results = Result.objects.filter(
        student=student
    )

    current_gpa = results.aggregate(
        Avg('gpa')
    )['gpa__avg'] or 0

    average_score = results.aggregate(
        Avg('total')
    )['total__avg'] or 0

    context = {
        'student': student,
        'current_gpa': round(current_gpa, 2),
        'average_score': round(average_score, 2),
        'total_courses': results.count(),
        'recent_results': results.order_by('-id')[:5]
    }

    return render(
        request,
        'dashboard/student_dashboard.html',
        context
    )
@login_required
def student_transcript(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    results = Result.objects.filter(
        student=student
    )

    average_gpa = results.aggregate(
        Avg("gpa")
    )["gpa__avg"] or 0

    cgpa = round(average_gpa, 2)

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
        "cgpa": cgpa,
        "remark": remark,
    }

    return render(
        request,
        "students/student_transcript.html",
        context
    )

def export_students_pdf(request):
    students = Student.objects.all()

    content = "STUDENT LIST\n\n"

    for student in students:
        content += (
            f"{student.reg_no} - "
            f"{student.first_name} "
            f"{student.last_name}\n"
        )

    response = HttpResponse(
        content,
        content_type='text/plain'
    )

    response['Content-Disposition'] = (
        'attachment; filename="students.txt"'
    )

    return response


def export_students_excel(request):

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Students"

    worksheet.append([
        "Reg No",
        "First Name",
        "Last Name",
        "Gender",
        "Course_unit",
    ])

    students = Student.objects.all()

    for student in students:
        worksheet.append([
            student.reg_no,
            student.first_name,
            student.last_name,
            student.gender,
            str(student.course_unit),
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    response["Content-Disposition"] = (
        'attachment; filename="students.xlsx"'
    )

    workbook.save(response)

    return response