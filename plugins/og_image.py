"""Give each article a preview image for social links (Open Graph).

An `Image:` line in the article's metadata wins. Otherwise the first <img> in the
article is used, made absolute against SITEURL so link previews can fetch it.

This runs once every generator is finalized. Reading article.content any earlier
caches it before Pelican has resolved {static} links, which breaks every image.
"""
import re
from urllib.parse import urljoin

from pelican import signals
from pelican.generators import ArticlesGenerator

FIRST_IMG = re.compile(r'<img\b[^>]*?\bsrc=["\']([^"\']+)["\']', re.IGNORECASE)


def add_og_image(generators):
    for generator in generators:
        if isinstance(generator, ArticlesGenerator):
            add_to_articles(generator)


def add_to_articles(generator):
    base = generator.settings["SITEURL"] + "/"
    for article in generator.articles:
        if getattr(article, "image", None):
            continue
        match = FIRST_IMG.search(article.content)
        if match:
            article.og_image = urljoin(base, match.group(1))


def register():
    signals.all_generators_finalized.connect(add_og_image)
