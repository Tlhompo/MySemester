from django.shortcuts import render, redirect
from .models import Issue
def home(request):
    return render(request, 'home.html')

def report(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        description = request.POST.get('description')

        Issue.objects.create(
            category=category,
            description=description
        )

        return redirect('/track')

    return render(request, 'report.html')

def track(request):
    issues = Issue.objects.all()
    return render(request, 'track.html', {'issues': issues})
