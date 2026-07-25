"""Inline Lucide SVG icons as a template tag: {% lucide "car" class="w-5 h-5" %}

Icon markup is vendored to static/icons/lucide/ by `npm run build:icons`
(see package.json) so rendering never depends on a CDN or JS runtime.
"""

import re
from functools import lru_cache

from django import template
from django.conf import settings
from django.utils.safestring import mark_safe

register = template.Library()

ICONS_DIR = settings.BASE_DIR / 'static' / 'icons' / 'lucide'

# lucide-static SVGs already ship their own class="lucide lucide-<name>"
# attribute; replace it rather than prepending, or the tag ends up with two.
_CLASS_ATTR_RE = re.compile(r'\sclass="[^"]*"')


@lru_cache(maxsize=128)
def _read_icon(name):
    path = ICONS_DIR / f'{name}.svg'
    if not path.exists():
        return None
    return path.read_text(encoding='utf-8')


@register.simple_tag
def lucide(name, css_class='w-5 h-5'):
    svg = _read_icon(name)
    if svg is None:
        return mark_safe(f'<!-- lucide icon "{name}" not found -->')
    svg = _CLASS_ATTR_RE.sub('', svg, count=1)
    svg = svg.replace('<svg', f'<svg class="{css_class}" aria-hidden="true"', 1)
    return mark_safe(svg)
