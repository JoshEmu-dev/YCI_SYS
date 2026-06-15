from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Course
from .forms import CourseForm


@login_required
def course_list(request):

    courses = Course.objects.all()

    return render(
        request,
        'course_unit/course_list.html',
        {
            'course_unit': courses
        }
    )


@login_required
def add_course(request):

    if request.method == 'POST':

        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('course_list')

    else:
        form = CourseForm()

    return render(
        request,
        'course_unit/add_course.html',
        {
            'form': form
        }
    )


@login_required
def edit_course(request, pk):

    course = get_object_or_404(
        Course,
        pk=pk
    )

    if request.method == 'POST':

        form = CourseForm(
            request.POST,
            instance=course
        )

        if form.is_valid():
            form.save()
            return redirect('course_list')

    else:

        form = CourseForm(
            instance=course
        )

    return render(
        request,
        'course_unit/edit_course.html',
        {
            'form': form,
            'course': course
        }
    )


@login_required
def delete_course(request, pk):

    course = get_object_or_404(
        Course,
        pk=pk
    )

    if request.method == 'POST':

        course.delete()

        return redirect('course_list')

    return render(
        request,
        'course_unit/delete_course.html',
        {
            'course': course
        }
    )