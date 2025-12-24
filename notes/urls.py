from django.urls import path
from . import views

app_name = 'notes'

urlpatterns = [
    # Subject list (public)
    path('', views.subject_list, name='subject_list'),
    
    # Subject detail - notes & questions list (public)
    path('<str:code>/', views.subject_detail, name='subject_detail'),
    
    # Individual content view - rendered markdown (login required)
    path('<str:code>/<slug:slug>/', views.content_view, name='content_view'),
    
    # API: Toggle completion status
    path('api/toggle-complete/<int:content_id>/', views.toggle_complete, name='toggle_complete'),
]
