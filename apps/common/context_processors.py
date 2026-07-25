from django.conf import settings


def site_settings(request):
    """Expose site-wide branding/contact constants to every template."""

    return {
        'SITE_NAME': settings.SITE_NAME,
        'SITE_TAGLINE': settings.SITE_TAGLINE,
        'SUPPORT_PHONE': settings.SUPPORT_PHONE,
        'CONTACT_EMAIL': settings.CONTACT_EMAIL,
        'SOCIAL_LINKS': settings.SOCIAL_LINKS,
    }
