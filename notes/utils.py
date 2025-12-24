"""
Markdown to HTML utility with GitHub-docs style rendering.
"""
import os
import markdown
from django.conf import settings
from pygments.formatters import HtmlFormatter


def get_markdown_content(file_path):
    """
    Read and convert markdown file to styled HTML.
    Returns tuple: (html_content, toc_html, success)
    """
    full_path = os.path.join(settings.NOTES_CONTENT_DIR, file_path)
    
    if not os.path.exists(full_path):
        return None, None, False
    
    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
    except Exception as e:
        return None, None, False
    
    # Configure markdown extensions for GitHub-like rendering
    md = markdown.Markdown(
        extensions=[
            'markdown.extensions.fenced_code',    # ```code blocks```
            'markdown.extensions.tables',          # | tables |
            'markdown.extensions.toc',             # Table of contents
            'markdown.extensions.nl2br',           # Newline to <br>
            'markdown.extensions.sane_lists',      # Better lists
            'markdown.extensions.codehilite',      # Syntax highlighting
            'markdown.extensions.meta',            # Front matter
            'markdown.extensions.attr_list',       # {.class #id}
        ],
        extension_configs={
            'codehilite': {
                'css_class': 'highlight',
                'linenums': False,
                'guess_lang': True,
            },
            'toc': {
                'title': 'Table of Contents',
                'toc_depth': 3,
            }
        }
    )
    
    html_content = md.convert(md_content)
    toc_html = md.toc if hasattr(md, 'toc') else ''
    
    return html_content, toc_html, True


def get_pygments_css():
    """Get Pygments CSS for syntax highlighting."""
    formatter = HtmlFormatter(style='github-dark')
    return formatter.get_style_defs('.highlight')
