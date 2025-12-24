from django.contrib import admin
from .models import Subject, ContentBlock, UserProgress, ReadingSession


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['code', 'title', 'icon', 'order', 'is_active', 'get_notes_count', 'get_questions_count']
    list_filter = ['is_active']
    search_fields = ['code', 'title']
    ordering = ['order', 'code']
    list_editable = ['order', 'is_active']
    
    def get_notes_count(self, obj):
        return obj.get_notes_count()
    get_notes_count.short_description = 'Notes'
    
    def get_questions_count(self, obj):
        return obj.get_questions_count()
    get_questions_count.short_description = 'Questions'


@admin.register(ContentBlock)
class ContentBlockAdmin(admin.ModelAdmin):
    list_display = ['subject', 'content_type', 'title', 'slug', 'year', 'order', 'video_url', 'is_active']
    list_filter = ['subject', 'content_type', 'is_active', 'year']
    search_fields = ['title', 'subject__code']
    ordering = ['subject', 'content_type', 'order']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['order', 'is_active', 'video_url']


@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'subject', 'completion_pct', 'time_spent_minutes', 'last_access']
    list_filter = ['subject', 'last_access']
    search_fields = ['user__username', 'subject__code']
    readonly_fields = ['completion_pct', 'time_spent_minutes', 'last_access', 'created_at']
    
    def get_progress_percentage(self, obj):
        return f"{obj.completion_pct}%"
    get_progress_percentage.short_description = 'Progress'


@admin.register(ReadingSession)
class ReadingSessionAdmin(admin.ModelAdmin):
    list_display = ['user', 'subject', 'date', 'duration_minutes', 'created_at']
    list_filter = ['subject', 'date']
    search_fields = ['user__username', 'subject__code']
    ordering = ['-date', '-created_at']
    date_hierarchy = 'date'
