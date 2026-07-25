from django import template

register = template.Library()


@register.filter
def times(number):
    """Usage: {% for _ in 5|times %}...{% endfor %} — loop N times in a template."""
    return range(int(number))
