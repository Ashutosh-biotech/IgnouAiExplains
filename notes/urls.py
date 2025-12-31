from django.urls import path
from . import views

app_name = 'notes'

urlpatterns = [
    # Subject list (public)
    path('', views.subject_list, name='subject_list'),
    
    # API: Toggle completion status (must be before generic patterns)
    path('api/toggle-complete/<int:content_id>/', views.toggle_complete, name='toggle_complete'),

    # Quiz & Flashcards (must be before generic patterns)
    path('quiz/<int:quiz_id>/', views.quiz_detail, name='quiz_detail'),
    path('flashcards/<int:set_id>/', views.flashcard_view, name='flashcard_view'),
    
    # Subject detail - notes & questions list (public)
    path('<str:code>/', views.subject_detail, name='subject_detail'),
    
    # Individual content view - rendered markdown (login required)
    path('<str:code>/<slug:slug>/', views.content_view, name='content_view'),
]
