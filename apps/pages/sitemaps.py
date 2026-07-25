from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticPagesSitemap(Sitemap):
    """SEO sitemap for the public marketing pages."""

    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return ['pages:home', 'pages:pricing', 'pages:about', 'pages:contact']

    def location(self, item):
        return reverse(item)
