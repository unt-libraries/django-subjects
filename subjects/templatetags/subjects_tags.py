import markdown as mkdn

from django import template
from django.conf import settings
from django.utils.safestring import mark_safe

register = template.Library()


@register.simple_tag
def maintenance_message():
    return (getattr(settings, 'MAINTENANCE_MSG', '') or '').strip()


@register.filter
def markdown(value):
    return mark_safe(mkdn.markdown(value, safe_mode='escape'))
