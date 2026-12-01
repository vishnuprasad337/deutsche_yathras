import html
import re

from django import template
from django.utils.html import strip_tags

register = template.Library()

_SPLIT = re.compile(r'</li>|</p>|</div>|<br\s*/?>|[\r\n]+', re.I)


@register.filter
def split_items(value):
    """
    Turns a list, an HTML list (<ul><li>..</li></ul>), or plain text
    (one item per line) into a clean list of separate plain-text items.
    """
    if not value:
        return []
    chunks = value if isinstance(value, (list, tuple)) else [value]
    items = []
    for chunk in chunks:
        for part in _SPLIT.split(str(chunk)):
            text = html.unescape(strip_tags(part)).strip(" \t\u00a0•·–-*")
            if text:
                items.append(text)
    return items