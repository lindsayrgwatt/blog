AUTHOR = 'Lindsay Watt'
SITENAME = 'Random Dispatches'
SITEURL = ""

PATH = "content"

TIMEZONE = 'America/Los_Angeles'

DEFAULT_LANG = 'en'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
LINKS = (
    ("Home", "https://www.lindsayrgwatt.com/"),
)

PORT = 8080 # Locally: pelican --listen

MARKUP = ('md')

THEME = 'themes/dispatch'

# Social widget
SOCIAL = (
    ("Instagram", "https://www.instagram.com/lindsayrgwatt/"),
    ("LinkedIn", "https://www.linkedin.com/in/lindsayrgwatt/"),
    ("Github", "https://github.com/lindsayrgwatt")
)

ARTICLE_URL = 'blog/{date:%Y}/{date:%m}/{slug}/'
ARTICLE_SAVE_AS = 'blog/{date:%Y}/{date:%m}/{slug}/index.html'

STATIC_PATHS = ['images', 'audio']

PLUGIN_PATHS = ['plugins']
PLUGINS = ['image_resize', 'og_image']

DEFAULT_PAGINATION = 0

# Static paths
STATIC_URL = 'blog/{path}'
STATIC_SAVE_AS = 'blog/{path}'

# Theme assets
THEME_STATIC_DIR = 'blog/theme'

# All generated pages live under blog/ so the dev server mirrors
# the prod nginx alias (which serves output/ at /blog/)
INDEX_URL = 'blog/'
INDEX_SAVE_AS = 'blog/index.html'

ARCHIVES_URL = 'blog/archives.html'
ARCHIVES_SAVE_AS = 'blog/archives.html'

TAGS_URL = 'blog/tags.html'
TAGS_SAVE_AS = 'blog/tags.html'

TAG_URL = 'blog/tag/{slug}.html'
TAG_SAVE_AS = 'blog/tag/{slug}.html'

CATEGORIES_URL = 'blog/categories.html'
CATEGORIES_SAVE_AS = 'blog/categories.html'

CATEGORY_URL = 'blog/category/{slug}.html'
CATEGORY_SAVE_AS = 'blog/category/{slug}.html'

AUTHORS_URL = 'blog/authors.html'
AUTHORS_SAVE_AS = 'blog/authors.html'

AUTHOR_URL = 'blog/author/{slug}.html'
AUTHOR_SAVE_AS = 'blog/author/{slug}.html'