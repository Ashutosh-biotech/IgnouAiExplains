from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404, JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone
import json

from .models import Subject, ContentBlock, UserProgress, ReadingSession, Quiz, FlashcardSet
from .utils import get_markdown_content


def subject_list(request):
    """List all subjects with content counts - PUBLIC ACCESS."""
    subjects = Subject.objects.filter(is_active=True).order_by('order', 'code')
    return render(request, 'notes/subject_list.html', {'subjects': subjects})


def subject_detail(request, code):
    """
    Subject page showing all notes and questions - PUBLIC ACCESS.
    URL: /subject/BCOC-131/
    """
    subject = get_object_or_404(Subject, code=code.upper(), is_active=True)
    
    notes = subject.content_blocks.filter(
        content_type='note', 
        is_active=True
    ).order_by('order')
    
    questions = subject.content_blocks.filter(
        content_type='question', 
        is_active=True
    ).order_by('-year', 'order')
    
    # Get user progress if authenticated
    completed_ids = []
    if request.user.is_authenticated:
        user_progress, _ = UserProgress.objects.get_or_create(
            user=request.user, 
            subject=subject
        )
        completed_ids = list(user_progress.completed_content.values_list('id', flat=True))
    
    return render(request, 'notes/subject_detail.html', {
        'subject': subject,
        'notes': notes,
        'questions': questions,
        'completed_ids': completed_ids,
    })


def content_view(request, code, slug):
    """
    Render individual markdown content - LOGIN REQUIRED.
    URL: /subject/BCOC-131/unit-1/
    """
    subject = get_object_or_404(Subject, code=code.upper(), is_active=True)
    content = get_object_or_404(
        ContentBlock, 
        subject=subject, 
        slug=slug, 
        is_active=True
    )
    
    # Check if user is authenticated - if not, show login prompt
    if not request.user.is_authenticated:
        return render(request, 'notes/login_required.html', {
            'subject': subject,
            'content': content,
        }, status=401)
    
    # Get markdown content
    html_content, toc_html, success = get_markdown_content(content.file_path)
    
    if not success:
        return render(request, 'notes/content_not_found.html', {
            'subject': subject,
            'content': content,
        }, status=404)
    
    # Track progress
    progress, _ = UserProgress.objects.get_or_create(
        user=request.user, 
        subject=subject
    )
    is_completed = content in progress.completed_content.all()
    
    # Update last read block
    progress.last_read_block = content
    progress.save(update_fields=['last_read_block', 'last_access'])
    
    # Get prev/next content
    all_notes = list(subject.content_blocks.filter(
        content_type=content.content_type, 
        is_active=True
    ).order_by('order'))
    
    current_idx = next((i for i, n in enumerate(all_notes) if n.id == content.id), 0)
    prev_content = all_notes[current_idx - 1] if current_idx > 0 else None
    next_content = all_notes[current_idx + 1] if current_idx < len(all_notes) - 1 else None
    
    # Generate meta description from content
    from django.utils.html import strip_tags
    plain_text = strip_tags(html_content)
    meta_description = plain_text[:160] + '...' if len(plain_text) > 160 else plain_text
    # Remove extra whitespace/newlines
    meta_description = " ".join(meta_description.split())

    # Check for related quiz and flashcards
    quiz = getattr(content, 'quiz', None)
    flashcard_set = getattr(content, 'flashcard_set', None)

    return render(request, 'notes/content_view.html', {
        'subject': subject,
        'content': content,
        'html_content': html_content,
        'toc_html': toc_html,
        'is_completed': is_completed,
        'prev_content': prev_content,
        'next_content': next_content,
        'meta_description': meta_description,
        'quiz': quiz,
        'flashcard_set': flashcard_set,
    })


@login_required
@require_POST
def toggle_complete(request, content_id):
    """Toggle content completion status via AJAX."""
    content = get_object_or_404(ContentBlock, id=content_id)
    progress, _ = UserProgress.objects.get_or_create(
        user=request.user, 
        subject=content.subject
    )
    
    if content in progress.completed_content.all():
        progress.completed_content.remove(content)
        is_completed = False
    else:
        progress.completed_content.add(content)
        is_completed = True
    
    # Update cached completion percentage
    progress.update_completion_pct()
    
    # Calculate new progress
    total = content.subject.content_blocks.filter(content_type='note', is_active=True).count()
    completed = progress.completed_content.filter(content_type='note', is_active=True).count()
    percentage = int((completed / total) * 100) if total > 0 else 0
    
    return JsonResponse({
        'success': True,
        'is_completed': is_completed,
        'percentage': percentage,
        'completed_count': completed,
        'total_count': total,
    })


@login_required
@require_POST  
def update_reading_time(request):
    """Update reading time for a subject - called periodically via AJAX."""
    try:
        data = json.loads(request.body)
        subject_id = data.get('subject_id')
        content_id = data.get('content_id')
        minutes = data.get('minutes', 1)
        
        subject = get_object_or_404(Subject, id=subject_id)
        content = get_object_or_404(ContentBlock, id=content_id)
        
        # Update UserProgress
        progress, _ = UserProgress.objects.get_or_create(
            user=request.user,
            subject=subject
        )
        progress.time_spent_minutes += int(minutes)
        progress.last_read_block = content
        progress.save(update_fields=['time_spent_minutes', 'last_read_block', 'last_access'])
        
        # Update or create ReadingSession for today
        today = timezone.now().date()
        session, created = ReadingSession.objects.get_or_create(
            user=request.user,
            subject=subject,
            date=today,
            defaults={'duration_minutes': 0}
        )
        session.duration_minutes += int(minutes)
        session.save(update_fields=['duration_minutes'])
        
        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)


def quiz_detail(request, quiz_id):
    """Render quiz page."""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.all()
    
    if request.method == 'POST':
        score = 0
        total = questions.count()
        results = []
        
        for question in questions:
            selected_ids = request.POST.getlist(f'question_{question.id}')
            # Convert strings to integers for comparison
            selected_ids = [int(i) for i in selected_ids if i.isdigit()]
            
            correct_ids = list(question.choices.filter(is_correct=True).values_list('id', flat=True))
            
            is_correct = set(selected_ids) == set(correct_ids)
            if is_correct:
                score += 1
            
            results.append({
                'question': question,
                'selected_ids': selected_ids,
                'correct_ids': correct_ids,
                'is_correct': is_correct
            })
            
        percentage = int((score / total) * 100) if total > 0 else 0
        
        return render(request, 'notes/quiz_result.html', {
            'quiz': quiz,
            'score': score,
            'total': total,
            'percentage': percentage,
            'results': results,
        })

    return render(request, 'notes/quiz_detail.html', {
        'quiz': quiz,
        'questions': questions,
    })


def flashcard_view(request, set_id):
    """Render flashcard set."""
    flashcard_set = get_object_or_404(FlashcardSet, id=set_id)
    cards = flashcard_set.cards.all()
    return render(request, 'notes/flashcard_view.html', {
        'flashcard_set': flashcard_set,
        'cards': cards,
    })

