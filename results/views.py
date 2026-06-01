from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Avg

from students.models import Student
from .models import Result
from .forms import ResultForm


def result_list(request):

    results = Result.objects.all()

    return render(
        request,
        'results/result_list.html',
        {
            'results': results
        }
    )


def add_result(request):

    form = ResultForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('result_list')

    return render(
        request,
        'results/add_result.html',
        {
            'form': form
        }
    )


def edit_result(request, pk):

    result = get_object_or_404(
        Result,
        pk=pk
    )

    form = ResultForm(
        request.POST or None,
        instance=result
    )

    if form.is_valid():

        form.save()

        return redirect('result_list')

    return render(
        request,
        'results/edit_result.html',
        {
            'form': form,
            'result': result
        }
    )


def delete_result(request, pk):

    result = get_object_or_404(
        Result,
        pk=pk
    )

    result.delete()

    return redirect('result_list')


def student_transcript(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    results = Result.objects.filter(
        student=student
    )

    average_gpa = results.aggregate(
        Avg('gpa')
    )['gpa__avg']

    return render(
        request,
        'results/transcript.html',
        {
            'student': student,
            'results': results,
            'average_gpa': average_gpa
        }
    )