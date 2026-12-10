from urllib.parse import unquote
from django import template

register = template.Library()


@register.filter
def urldecode(value):
    return unquote(str(value))


@register.filter
def replace(value, arg):
    """
    Replaces all occurrences of a substring with another.
    Usage: {{ value|replace:"old,new" }}
    """
    if "," not in arg:
        return value
    old, new = arg.split(",", 1)
    return value.replace(old, new)
