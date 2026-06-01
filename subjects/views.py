from django.shortcuts import render, redirect, get_object_or_404

from .models import Subject
from .forms import SubjectForm


def subject_list(request):

    subjects = Subject.objects.all()

    return render(
        request,
        'subjects/subject_list.html',
        {'subjects': subjects}
    )


def add_subject(request):

    form = SubjectForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('subject_list')

    return render(
        request,
        'subjects/add_subject.html',
        {'form': form}
    )


def edit_subject(request, pk):

    subject = get_object_or_404(
        Subject,
        pk=pk
    )

    form = SubjectForm(
        request.POST or None,
        instance=subject
    )

    if form.is_valid():

        form.save()

        return redirect('subject_list')

    return render(
        request,
        'subjects/edit_subject.html',
        {
            'form': form,
            'subject': subject
        }
    )


def delete_subject(request, pk):

    subject = get_object_or_404(
        Subject,
        pk=pk
    )

    subject.delete()

    return redirect('subject_list')