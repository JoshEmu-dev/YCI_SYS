from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.db.models import Avg
from django.contrib.auth.decorators import login_required

from students.models import Student
from performance.models import Performance
from .models import Result
from .forms import ResultForm
from django.db.models import Q

@login_required
def result_list(request):

    results = Result.objects.select_related(
        'student',
        'course_unit',
        'semester'
    )

    query = request.GET.get('q')

    if query:
        results = results.filter(
            Q(student__reg_no__icontains=query) |
            Q(student__first_name__icontains=query) |
            Q(student__last_name__icontains=query) |
            Q(course_unit__course_name__icontains=query)
        )

    context = {
        'results': results,
        'pass_count': results.filter(remark='PASS').count(),
        'fail_count': results.filter(remark='FAIL').count(),
    }

    return render(
        request,
        'results/result_list.html',
        context
    )


@login_required
def add_result(request):

    if request.method == "POST":

        print("POST DATA:")
        print(request.POST)

    form = ResultForm(request.POST or None)

    if form.is_valid():

        print("FORM IS VALID")

        result = form.save()

        print("RESULT SAVED:", result)

        return redirect('result_list')

    else:

        if request.method == "POST":
            print("FORM ERRORS:")
            print(form.errors)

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

    if request.method == 'POST':

        result.delete()

        return redirect(
            'result_list'
        )

    return render(
        request,
        'results/delete_result.html',
        {
            'result': result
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
    ).select_related(
        'course_unit',
        'semester'
    )

    average_gpa = results.aggregate(
        Avg('gpa')
    )['gpa__avg'] or 0

    performance = Performance.objects.filter(
        student=student
    ).first()

    return render(
        request,
        'results/transcript.html',
        {
            'student': student,
            'results': results,
            'average_gpa': round(
                average_gpa,
                2
            ),
            'performance': performance,
        }
    )
