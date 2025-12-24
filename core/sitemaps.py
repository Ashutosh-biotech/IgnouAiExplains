from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from notes.models import Subject


class StaticViewSitemap(Sitemap):
    """Sitemap for static pages."""
    priority = 0.8
    changefreq = 'weekly'
    
    def items(self):
        return ['core:home', 'core:about', 'notes:subject_list']
    
    def location(self, item):
        return reverse(item)


class SubjectSitemap(Sitemap):
    """Sitemap for all subjects."""
    changefreq = 'weekly'
    priority = 0.9
    
    def items(self):
        return Subject.objects.filter(is_active=True)
    
    def location(self, obj):
        return reverse('notes:subject_detail', args=[obj.code])
    
    def lastmod(self, obj):
        return obj.updated_at
