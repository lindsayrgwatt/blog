from pelican import signals
from PIL import Image
import json
import os
import shutil

MAX_WIDTH = 1280
SUPPORTED_EXTS = {'.jpg', '.jpeg', '.png', '.webp'}
CACHE_DIR = '.resized_cache'
CACHE_META = '.resize_cache.json'

# Cache layout:
#   .resize_cache.json          → {rel_path: [source_mtime, needs_resize]}
#   .resized_cache/images/...   → pre-resized copies of large images
#
# needs_resize=False → source width <= MAX_WIDTH; no stored file, just skip
# needs_resize=True  → resized copy lives in CACHE_DIR; copy to output (no re-resize)


def load_meta(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_meta(path, meta):
    with open(path, 'w') as f:
        json.dump(meta, f, indent=2, sort_keys=True)


def resize_images(pelican):
    if not pelican.settings.get('RESIZE_IMAGES', False):
        return

    output_path = pelican.settings.get('OUTPUT_PATH', 'output')
    content_path = pelican.settings.get('PATH', 'content')
    images_path = os.path.join(output_path, 'images')

    if not os.path.exists(images_path):
        return

    meta = load_meta(CACHE_META)
    resized = copied = skipped = 0

    for root, _dirs, files in os.walk(images_path):
        for filename in files:
            if os.path.splitext(filename)[1].lower() not in SUPPORTED_EXTS:
                continue

            output_filepath = os.path.join(root, filename)
            rel_path = os.path.relpath(output_filepath, output_path)
            source_filepath = os.path.join(content_path, rel_path)

            if not os.path.exists(source_filepath):
                continue

            source_mtime = os.path.getmtime(source_filepath)
            cached = meta.get(rel_path)
            cached_file = os.path.join(CACHE_DIR, rel_path)

            if cached and cached[0] == source_mtime:
                if not cached[1]:
                    # Small image — no resize needed
                    skipped += 1
                    continue
                if os.path.exists(cached_file):
                    # Large image — resized copy is ready, just copy it over
                    shutil.copy2(cached_file, output_filepath)
                    copied += 1
                    continue
                # Cache file missing (e.g. CACHE_DIR was deleted) — fall through to resize

            # First time or source changed or cache file missing: do the resize
            try:
                with Image.open(source_filepath) as img:
                    needs_resize = img.width > MAX_WIDTH
                    if needs_resize:
                        new_height = round(img.height * MAX_WIDTH / img.width)
                        resized_img = img.resize((MAX_WIDTH, new_height), Image.LANCZOS)
                        fmt = img.format or 'JPEG'
                        save_kwargs = {'optimize': True}
                        if fmt == 'JPEG':
                            save_kwargs['quality'] = 85
                        os.makedirs(os.path.dirname(cached_file), exist_ok=True)
                        resized_img.save(cached_file, format=fmt, **save_kwargs)
                        shutil.copy2(cached_file, output_filepath)
                        resized += 1
                    else:
                        skipped += 1
            except Exception as e:
                print(f"image_resize: skipping {source_filepath}: {e}")
                continue

            meta[rel_path] = [source_mtime, needs_resize]

    save_meta(CACHE_META, meta)
    print(f"image_resize: resized {resized} new, copied {copied} from cache, "
          f"skipped {skipped} (small)")


def register():
    signals.finalized.connect(resize_images)
