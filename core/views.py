from django.shortcuts import render
from notes.models import Subject


def home(request):
    """Homepage with subject preview."""
    subjects = Subject.objects.filter(is_active=True).order_by('order', 'code')[:6]
    return render(request, 'core/index.html', {'subjects': subjects})


def about(request):
    """About page."""
    return render(request, 'core/about.html')


def terms(request):
    """Terms of Service page."""
    return render(request, 'core/terms.html')


def privacy(request):
    """Privacy Policy page."""
    return render(request, 'core/privacy.html')
