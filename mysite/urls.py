"""
Main URL configuration for IGNOU Notes Hub.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from core.sitemaps import StaticViewSitemap, SubjectSitemap

sitemaps = {
    'static': StaticViewSitemap,
    'subjects': SubjectSitemap,
}

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # Core app (homepage, about)
    path('', include('core.urls')),
    
    # Accounts (login, logout, dashboard)
    path('', include('accounts.urls')),
    
    # Social auth (Google OAuth)
    path('oauth/', include('social_django.urls', namespace='social')),
    
    # Notes (subjects and content)
    path('subject/', include('notes.urls')),
    
    # API endpoint for reading time
    path('api/update-reading-time/', 
         include([path('', __import__('notes.views', fromlist=['update_reading_time']).update_reading_time, name='update_reading_time')]),
    ),
    
    # Markdownx
    path('markdownx/', include('markdownx.urls')),
    
    # Sitemap
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
]

# Serve static and media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
