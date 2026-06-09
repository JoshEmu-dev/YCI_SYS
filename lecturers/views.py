from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.db.models import Q

from .models import Lecturer
from .forms import LecturerForm
from django.contrib.auth.decorators import login_required
from subjects.models import Subject
from students.models import Student
from performance.models import Performance
from results.models import Result

@login_required
def lecturer_dashboard(request):

    total_subjects = Subject.objects.count()

    total_students = Student.objects.count()

    total_results = Result.objects.count()

    pending_results = max(
        total_students - total_results,
        0
    )

    context = {
        'total_subjects': total_subjects,
        'total_students': total_students,
        'total_results': total_results,
        'pending_results': pending_results,
    }

    return render(
        request,
        'lecturers/lecturer_dashboard.html',
        context
    )
@login_required
def lecturer_list(request):

    lecturers = Lecturer.objects.all()

    search = request.GET.get('search')

    if search:

        lecturers = lecturers.filter(

            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search) |
            Q(staff_id__icontains=search) |
            Q(department__icontains=search)

        )

    return render(
        request,
        'lecturers/lecturer_list.html',
        {
            'lecturers': lecturers
        }
    )

@login_required
def add_lecturer(request):

    if request.method == "POST":

        form = LecturerForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect(
                'lecturer_list'
            )

    else:

        form = LecturerForm()

    return render(
        request,
        'lecturers/add_lecturer.html',
        {
            'form': form
        }
    )

@login_required
def edit_lecturer(request, id):

    lecturer = get_object_or_404(
        Lecturer,
        id=id
    )

    if request.method == "POST":

        form = LecturerForm(
            request.POST,
            instance=lecturer
        )

        if form.is_valid():

            form.save()

            return redirect(
                'lecturer_list'
            )

    else:

        form = LecturerForm(
            instance=lecturer
        )

    return render(
        request,
        'lecturers/edit_lecturer.html',
        {
            'form': form,
            'lecturer': lecturer
        }
    )

@login_required
def delete_lecturer(request, id):

    lecturer = get_object_or_404(
        Lecturer,
        id=id
    )

    if request.method == "POST":

        lecturer.delete()

        return redirect(
            'lecturer_list'
        )

    return render(
        request,
        'lecturers/delete_lecturer.html',
        {
            'lecturer': lecturer
        }
    )

@login_required
def my_subjects(request):

    subjects = Subject.objects.all()

    return render(
        request,
        'lecturers/my_subjects.html',
        {
            'subjects': subjects
        }
    )

@login_required
def my_students(request):

    students = Student.objects.all()

    return render(
        request,
        'lecturers/my_students.html',
        {
            'students': students
        }
    )


def performance_detail(request):
    performances = Performance.objects.all()

    return render(
        request,
        'performance/performance_detail.html',
        {
            'performances': performances
        }
    )

