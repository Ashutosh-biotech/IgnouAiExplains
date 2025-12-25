from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.http import HttpResponse
from django.utils import timezone
from django.db.models import Sum
from datetime import timedelta
import json

from notes.models import Subject, UserProgress, ReadingSession


def login_view(request):
    """Login page with Google OAuth button."""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    return render(request, 'accounts/login.html')


@login_required
def dashboard(request):
    """User dashboard with study progress tracking and charts."""
    subjects = Subject.objects.filter(is_active=True).order_by('order', 'code')
    
    # Calculate progress for each subject
    progress_data = []
    total_time = 0
    
    for subject in subjects:
        total_content = subject.content_blocks.filter(content_type='note', is_active=True).count()
        
        user_progress, created = UserProgress.objects.get_or_create(
            user=request.user,
            subject=subject
        )
        
        completed_count = user_progress.completed_content.filter(content_type='note', is_active=True).count()
        percentage = int((completed_count / total_content) * 100) if total_content > 0 else 0
        
        total_time += user_progress.time_spent_minutes
        
        progress_data.append({
            'subject': subject,
            'completed': completed_count,
            'total': total_content,
            'percentage': percentage,
            'time_spent': user_progress.time_spent_minutes,
            'last_read': user_progress.last_read_block,
        })
    
    # Calculate completed and in-progress counts
    completed_count = sum(1 for p in progress_data if p['percentage'] == 100)
    in_progress_count = sum(1 for p in progress_data if 0 < p['percentage'] < 100)
    
    # Weekly study hours for Chart.js
    today = timezone.now().date()
    week_ago = today - timedelta(days=6)
    
    # Get daily study time for last 7 days
    weekly_sessions = ReadingSession.objects.filter(
        user=request.user,
        date__gte=week_ago,
        date__lte=today
    ).values('date').annotate(total=Sum('duration_minutes'))
    
    # Build weekly data
    weekly_dict = {s['date']: s['total'] / 60 for s in weekly_sessions}  # Convert to hours
    weekly_labels = []
    weekly_data = []
    
    for i in range(7):
        day = week_ago + timedelta(days=i)
        weekly_labels.append(day.strftime('%a'))
        weekly_data.append(round(weekly_dict.get(day, 0), 1))
    
    return render(request, 'accounts/dashboard.html', {
        'progress_data': progress_data,
        'completed_count': completed_count,
        'in_progress_count': in_progress_count,
        'total_time_hours': round(total_time / 60, 1) if total_time > 0 else 0,
        'weekly_data': json.dumps(weekly_data),
        'weekly_labels': json.dumps(weekly_labels),
    })



def logout_view(request):
    """Logout and redirect to home."""
    logout(request)
    return redirect('core:home')


def axes_lockout_view(request, credentials, *args, **kwargs):
    """Custom lockout page for django-axes (12 hour lockout)."""
    return render(request, 'accounts/lockout.html', {
        'lockout_time': '12 hours',
        'message': 'Too many failed login attempts. Please try again in 12 hours.',
    }, status=403)
