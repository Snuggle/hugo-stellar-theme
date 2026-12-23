"""Builds a small test copy of the site from made-up posts. Used by the checks in this folder.

The photos copy what Micro.blog does: .jpg files get small (-s) and medium (-m) copies,
.jpeg and .png files don't. If the theme asks for a copy that isn't there, a check fails.
"""
import json, os, shutil, subprocess
from datetime import datetime, timedelta, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HUGO = os.environ.get('HUGO', 'hugo')
WORDS = 'Some made-up words about cats, code and cake. '
# file name: (picture to use, width, height)
PHOTOS = {'one.jpg': (1, 900, 600), 'two.jpg': (2, 800, 800), 'three.jpg': (3, 600, 900), 'banner.jpg': (4, 1500, 400),
          'old.jpeg': (5, 800, 600), 'drawing.png': (6, 800, 600)}


def img(name):
    _, w, h = PHOTOS[name]
    # Micro.blog's staging sites write photo addresses like this, without a slash at the start
    return f'<img src="uploads/2026/{name}" width="{w}" height="{h}" alt="A test picture, wider > taller">'


VIDEO = '<video controls poster="uploads/2026/two.jpg" src="uploads/2026/clip.mp4" preload="metadata"></video>'
# kind of post: (title, content)
POSTS = {
    'bare': ('', img('one.jpg')),
    'photo': ('', f'<p>{WORDS}</p>{img("two.jpg")}'),
    'jpeg': ('', f'<p>An older photo.</p>{img("old.jpeg")}'),
    'png': ('', f'<p>A drawing.</p>{img("drawing.png")}'),
    'album': ('', '<p>An album.</p>' + img('one.jpg') + img('two.jpg') + img('three.jpg') + img('old.jpeg') + img('one.jpg') + img('two.jpg')),
    'wide': ('', f'<p>A banner.</p>{img("banner.jpg")}'),
    'video': ('A video', f'<p>A caption.</p>{VIDEO}'),
    'short': ('', '<p>Tiny post!</p>'),
    'text': ('', f'<p>{WORDS * 3}</p>'),
    'huge': ('', f'<p>{WORDS * 16}</p>'),
    'titled': ('A post with a title', f'<p>{WORDS * 2}</p>'),
    'titled_photo': ('A title and a photo', f'<p>{WORDS * 2}</p>{img("three.jpg")}'),
    'empty': ('Only a title', ''),
}


def write_post(folder, number, title, body, **extra):
    """Post 0 is the newest, and each one after it is a day older."""
    when = datetime.now(timezone.utc) - timedelta(days=number + 1)
    head = {'type': 'post', 'date': when.strftime('%Y-%m-%dT%H:%M:%SZ'), 'categories': ['projects', 'blogs'], **extra}
    if title:
        head['title'] = title
    os.makedirs(folder, exist_ok=True)
    with open(f'{folder}/p{number}.html', 'w') as f:
        f.write(json.dumps(head) + '\n\n' + body + '\n')


def new_site(folder, share_images=True):
    """Starts a site that uses this repo's theme files but none of its posts."""
    os.makedirs(folder + '/content/replies')
    for name in ('layouts', 'static', 'assets') if share_images else ('static',):
        os.symlink(f'{ROOT}/{name}', f'{folder}/{name}')
    if not share_images:
        # The sharing pictures are slow to draw, so the quick random sites leave them out
        shutil.copytree(ROOT + '/layouts', folder + '/layouts')
        for name in ('og-image.html', 'og-home.html'):
            if os.path.exists(f'{folder}/layouts/partials/{name}'):
                open(f'{folder}/layouts/partials/{name}', 'w').close()
    shutil.copy(ROOT + '/config.json', folder)
    shutil.copy(ROOT + '/content/projects.md', folder + '/content/')
    with open(folder + '/content/replies/_index.md', 'w') as f:
        f.write('---\ntitle: Replies\n---\n')


def build(folder):
    """Builds the site into <folder>/out and returns what Hugo printed."""
    run = subprocess.run([HUGO, '--baseURL', '/', '-d', folder + '/out'], cwd=folder, capture_output=True, text=True, timeout=90)
    if run.returncode:
        raise RuntimeError((run.stderr or run.stdout)[-1500:])
    return run.stdout + run.stderr


def add_photos(folder):
    """Puts the test photos in the built site, with the same copies Micro.blog would make."""
    to = folder + '/out/uploads/2026/'
    os.makedirs(to)
    for name, (number, _, _) in PHOTOS.items():
        base, ending = os.path.splitext(name)
        for copy in ('', '-s', '-m') if ending == '.jpg' else ('',):
            shutil.copy(f'{ROOT}/static/images/pic0{number}.jpg', to + base + copy + ending)
