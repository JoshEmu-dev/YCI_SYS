from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Avg

from students.models import Student
from .models import Result
from .forms import ResultForm
from django.contrib.auth.decorators import login_required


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

    subject_id = request.GET.get('subject')

    form = ResultForm(request.POST or None)

    if subject_id:
        form.fields['subject'].initial = subject_id

    if form.is_valid():
        result = form.save()

        from performance.utils import update_performance

        update_performance(
            result.student,
            result.semester
        )

        return redirect('result_list')
    return render(
        request,
        'results/add_result.html',
        {
            'form': form
        }
    )

@login_required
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
        result = form.save()

        from performance.utils import update_performance

        update_performance(
            result.student,
            result.semester
        )

        return redirect('result_list')

    return render(
        request,
        'results/edit_result.html',
        {
            'form': form,
            'result': result
        }
    )

@login_required
def delete_result(request, pk):

    result = get_object_or_404(
        Result,
        pk=pk
    )

    result.delete()

    return redirect('result_list')

@login_required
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

@login_required
def student_transcript(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    results = Result.objects.filter(
        student=student
    )

    performance = Performance.objects.filter(
        student=student
    ).first()

    return render(
        request,
        'results/transcript.html',
        {
            'student': student,
            'results': results,
            'performance': performance,
        }
    )