import re

def format_method_name(method):
    return re.sub(r'([a-z])([A-Z])', r'\1 \2', method.__class__.__name__)