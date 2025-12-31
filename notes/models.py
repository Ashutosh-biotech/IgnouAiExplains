import re
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Subject(models.Model):
    """Course/Subject metadata (e.g., BCOC-131)."""
    code = models.CharField(max_length=20, unique=True, help_text="Subject code like BCOC-131")
    title = models.CharField(max_length=200, help_text="Full subject title")
    description = models.TextField(blank=True, help_text="Brief description of the subject")
    icon = models.CharField(max_length=50, default='📚', help_text="Emoji icon for the subject")
    order = models.IntegerField(default=0, help_text="Display order (lower = first)")
    is_active = models.BooleanField(default=True, help_text="Show/hide subject on site")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'code']
        verbose_name = 'Subject'
        verbose_name_plural = 'Subjects'

    def __str__(self):
        return f"{self.code} - {self.title}"
    
    def get_notes_count(self):
        return self.content_blocks.filter(content_type='note').count()
    
    def get_questions_count(self):
        return self.content_blocks.filter(content_type='question').count()


# Content type choices
CONTENT_TYPES = [
    ('note', 'Notes'),
    ('question', 'Practice Questions'),  # Custom questions for mastery, not PYQ
]


class ContentBlock(models.Model):
    """Individual markdown file (notes OR practice questions)."""
    subject = models.ForeignKey(
        Subject, 
        on_delete=models.CASCADE, 
        related_name='content_blocks'
    )
    content_type = models.CharField(
        max_length=20, 
        choices=CONTENT_TYPES, 
        default='note',
        help_text="Type of content: notes or practice questions"
    )
    title = models.CharField(max_length=200, help_text="Display title")
    slug = models.SlugField(max_length=200, help_text="URL-friendly identifier")
    file_path = models.CharField(
        max_length=500, 
        help_text="Relative path to .md file in notes_content/"
    )
    video_url = models.URLField(
        blank=True,
        null=True,
        help_text="Optional: YouTube video URL (e.g., https://youtu.be/...)"
    )
    year = models.IntegerField(
        null=True, 
        blank=True, 
        help_text="Unit/Chapter number (for organizing practice questions)"
    )
    order = models.IntegerField(default=0, help_text="Display order within subject")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']
        unique_together = ['subject', 'slug']
        verbose_name = 'Content Block'
        verbose_name_plural = 'Content Blocks'

    def __str__(self):
        type_label = 'Notes' if self.content_type == 'note' else f'Question {self.year or ""}'
        return f"{self.subject.code} - {type_label}: {self.title}"

    def get_video_id(self):
        """Extract YouTube video ID from URL."""
        if not self.video_url:
            return None
            
        # Regex for various standard YouTube URL formats
        regex = r'(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:[^\/\n\s]+\/\S+\/|(?:v|e(?:mbed)?)\/|\S*?[?&]v=)|youtu\.be\/)([a-zA-Z0-9_-]{11})'
        match = re.search(regex, self.video_url)
        return match.group(1) if match else None


class UserProgress(models.Model):
    """Track user's study progress per subject with time tracking."""
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='study_progress'
    )
    subject = models.ForeignKey(
        Subject, 
        on_delete=models.CASCADE, 
        related_name='user_progress'
    )
    last_read_block = models.ForeignKey(
        ContentBlock,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='last_read_by',
        help_text="Last content block the user was reading"
    )
    completed_content = models.ManyToManyField(
        ContentBlock, 
        blank=True,
        related_name='completed_by',
        help_text="Content blocks marked as completed"
    )
    completion_pct = models.IntegerField(default=0, help_text="Cached completion percentage")
    time_spent_minutes = models.IntegerField(default=0, help_text="Total study time in minutes")
    last_access = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'subject']
        verbose_name = 'User Progress'
        verbose_name_plural = 'User Progress'

    def __str__(self):
        return f"{self.user.username} - {self.subject.code}"
    
    def get_progress_percentage(self):
        """Calculate completion percentage."""
        total = self.subject.content_blocks.filter(content_type='note', is_active=True).count()
        if total == 0:
            return 0
        completed = self.completed_content.filter(content_type='note', is_active=True).count()
        return int((completed / total) * 100)
    
    def update_completion_pct(self):
        """Update cached completion percentage."""
        self.completion_pct = self.get_progress_percentage()
        self.save(update_fields=['completion_pct'])


class ReadingSession(models.Model):
    """Track individual study sessions for weekly chart visualization."""
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='reading_sessions'
    )
    subject = models.ForeignKey(
        Subject, 
        on_delete=models.CASCADE, 
        related_name='reading_sessions'
    )
    date = models.DateField(default=timezone.now)
    duration_minutes = models.IntegerField(default=0, help_text="Session duration in minutes")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']
        verbose_name = 'Reading Session'
        verbose_name_plural = 'Reading Sessions'

    def __str__(self):
        return f"{self.user.username} - {self.subject.code} - {self.date} ({self.duration_minutes}min)"


class Quiz(models.Model):
    """Quiz linked to a subject and optionally a content block."""
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='quizzes')
    content_block = models.OneToOneField(
        ContentBlock, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='quiz',
        help_text="Optional: Content block this quiz belongs to"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = 'Quizzes'

    def __str__(self):
        return self.title


class Question(models.Model):
    """Question for a quiz."""
    QUESTION_TYPES = [
        ('single', 'Single Choice'),
        ('multi', 'Multiple Choice'),
    ]
    
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField(help_text="Question text")
    question_type = models.CharField(max_length=10, choices=QUESTION_TYPES, default='single')
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.text[:50]


class Choice(models.Model):
    """Answer choice for a question."""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)
    
    def __str__(self):
        return self.text


class FlashcardSet(models.Model):
    """Set of flashcards linked to a subject and optionally a content block."""
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='flashcard_sets')
    content_block = models.OneToOneField(
        ContentBlock, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='flashcard_set',
        help_text="Optional: Content block these flashcards belong to"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Flashcard(models.Model):
    """Individual flashcard."""
    flashcard_set = models.ForeignKey(FlashcardSet, on_delete=models.CASCADE, related_name='cards')
    front = models.TextField(help_text="Front/Question side")
    back = models.TextField(help_text="Back/Answer side")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.front[:30]}..."

