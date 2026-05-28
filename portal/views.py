from django.shortcuts import render, get_object_or_404, redirect
from .models import Work
import random

def dashboard(request):
    works = Work.objects.all().order_by('-created_at')
    stats = {
        'total': works.count() + 121,
        'verified': 86,
        'pending': 28,
        'flagged': 10
    }
    return render(request, 'portal/dashboard.html', {'works': works, 'stats': stats})

def officer_dashboard(request):
    works = Work.objects.all().order_by('-created_at')
    stats = {
        'pending_approval': 28,
        'flagged_critical': 10,
        'team_active': 24,
        'resolved_today': 12
    }
    return render(request, 'portal/officer_dashboard.html', {'works': works, 'stats': stats})

def work_detail(request, pk):
    work = get_object_or_404(Work, pk=pk)
    return render(request, 'portal/work_detail.html', {'work': work})

def create_work(request):
    if request.method == "POST":
        title = request.POST.get('title')
        dept = request.POST.get('department')
        budget = request.POST.get('budget')
        location = request.POST.get('location')
        desc = request.POST.get('description')
        
        new_work = Work.objects.create(
            title=title,
            department=dept,
            budget=f"₹{budget} Crores",
            location=location,
            description=desc,
            order_number=f"ORD-2026-{random.randint(1000, 9999)}"
        )
        return redirect('dashboard')
    return render(request, 'portal/create_work.html')

def login_view(request):
    return render(request, 'portal/login.html')
