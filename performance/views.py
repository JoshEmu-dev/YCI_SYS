from django.shortcuts import render
from .models import Performance

def performance_detail(request):

    performances = Performance.objects.all().order_by(
        '-gpa',
        '-average'
    )

    return render(
        request,
        'performance/performance_detail.html',
        {
            'performances': performances
        }
    )
