from django.shortcuts import render, redirect, get_object_or_404

from .models import Parent
from .forms import ParentForm
from django.contrib.auth.decorators import login_required
from results.models import Result
from django.db.models import Avg, Sum
from attendance.models import Attendance
from django.db.models import Count
from results.models import Result
from performance.models import Performance



@login_required
def parent_list(request):

    parents = Parent.objects.all()

    return render(
        request,
        'parents/parent_list.html',
        {
            'parents': parents
        }
    )

@login_required
def add_parent(request):

    form = ParentForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('parent_list')

    return render(
        request,
        'parents/add_parent.html',
        {
            'form': form
        }
    )

@login_required
def edit_parent(request, pk):

    parent = get_object_or_404(
        Parent,
        pk=pk
    )

    form = ParentForm(
        request.POST or None,
        instance=parent
    )

    if form.is_valid():

        form.save()

        return redirect('parent_list')

    return render(
        request,
        'parents/edit_parent.html',
        {
            'form': form
        }
    )

@login_required
def delete_parent(request, pk):

    parent = get_object_or_404(
        Parent,
        pk=pk
    )

    parent.delete()

    return redirect('parent_list')



@login_required
def parent_dashboard(request):
    return render(
        request,
        'dashboard/parent_dashboard.html'
    )


@login_required
def child_profile(request):

    parent = Parent.objects.filter(
        user=request.user
    ).first()

    if not parent:
        return render(
            request,
            'parents/child_profile.html'
        )

    student = parent.student

    return render(
        request,
        'parents/child_profile.html',
        {
            'student': student,
            'parent': parent,
        }
    )

@login_required
def parent_results(request):

    parent = Parent.objects.filter(
        user=request.user
    ).first()

    if not parent:
        return render(
            request,
            'parents/results.html'
        )

    student = parent.student

    results = Result.objects.filter(
        student=student
    )

    total_subjects = results.count()

    total_marks = results.aggregate(
        Sum('total')
    )['total__sum'] or 0

    average_score = results.aggregate(
        Avg('total')
    )['total__avg'] or 0

    current_gpa = results.aggregate(
        Avg('gpa')
    )['gpa__avg'] or 0

    context = {
        'student': student,
        'results': results,
        'total_subjects': total_subjects,
        'total_marks': round(total_marks, 2),
        'average_score': round(average_score, 2),
        'current_gpa': round(current_gpa, 2),
    }

    return render(
        request,
        'parents/results.html',
        context
    )
@login_required
def parent_attendance(request):

    parent = Parent.objects.filter(
        user=request.user
    ).first()

    if not parent:

        return render(
            request,
            'parents/attendance.html'
        )

    student = parent.student

    attendance = Attendance.objects.filter(
        student=student
    ).order_by('-date')

    total_classes = attendance.count()

    present = attendance.filter(
        status='Present'
    ).count()

    absent = attendance.filter(
        status='Absent'
    ).count()

    percentage = 0

    if total_classes > 0:

        percentage = round(
            (present / total_classes) * 100,
            1
        )

    context = {

        'student': student,
        'attendance': attendance,
        'total_classes': total_classes,
        'present': present,
        'absent': absent,
        'percentage': percentage,
    }

    return render(
        request,
        'parents/attendance.html',
        context
    )

@login_required
def report_card(request):

    parent = Parent.objects.first()

    if not parent:
        return render(
            request,
            'parents/no_profile.html'
        )

    student = parent.student

    results = Result.objects.filter(
        student=student
    )

    performance = Performance.objects.filter(
        student=student
    ).first()

    context = {
        'student': student,
        'parent': parent,
        'results': results,
        'performance': performance,
    }

    return render(
        request,
        'parents/report_card.html',
        context
    )