from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.db.models import Q

from .models import Lecturer
from .forms import LecturerForm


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