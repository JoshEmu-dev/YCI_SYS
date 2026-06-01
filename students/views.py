from django.shortcuts import render, get_object_or_404
from django.db.models import Avg
from datetime import date

from students.models import Student
from results.models import Result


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

    form = StudentForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('student_list')

    return render(
        request,
        'students/add_student.html',
        {'form': form}
    )


def edit_student(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    form = StudentForm(
        request.POST or None,
        instance=student
    )

    if form.is_valid():

        form.save()

        return redirect('student_list')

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

    student.delete()

    return redirect('student_list')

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