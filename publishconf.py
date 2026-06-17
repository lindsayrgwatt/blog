# This file is only used if you use `make publish` or
# explicitly specify it as your config file.

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *

# If your site is available via HTTPS, make sure SITEURL begins with https://
SITEURL = "https://lindsayrgwatt.com/blog"
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

DELETE_OUTPUT_DIRECTORY = True

RESIZE_IMAGES = True

ARTICLE_URL = '{date:%Y}/{date:%m}/{slug}/'
ARTICLE_SAVE_AS = '{date:%Y}/{date:%m}/{slug}/index.html'

STATIC_URL = '{path}'
STATIC_SAVE_AS = '{path}'

THEME_STATIC_DIR = 'theme'

# Override the blog/ prefixes from pelicanconf — SITEURL already contains /blog
INDEX_URL = ''
INDEX_SAVE_AS = 'index.html'

ARCHIVES_URL = 'archives.html'
ARCHIVES_SAVE_AS = 'archives.html'

TAGS_URL = 'tags.html'
TAGS_SAVE_AS = 'tags.html'

TAG_URL = 'tag/{slug}.html'
TAG_SAVE_AS = 'tag/{slug}.html'

CATEGORIES_URL = 'categories.html'
CATEGORIES_SAVE_AS = 'categories.html'

CATEGORY_URL = 'category/{slug}.html'
CATEGORY_SAVE_AS = 'category/{slug}.html'

AUTHORS_URL = 'authors.html'
AUTHORS_SAVE_AS = 'authors.html'

AUTHOR_URL = 'author/{slug}.html'
AUTHOR_SAVE_AS = 'author/{slug}.html'