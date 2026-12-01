# Clean links for the posts: door/N/ is the sheet viewer itself (a copy of viewer.html with the door fixed),
# so the address bar keeps door/N/. Each page has its own social preview (door number and title).
# Run again after any change to viewer.html or to DAYS in index.html.
import re, os, html, shutil
base = os.path.dirname(os.path.abspath(__file__))
U = 'https://youth-ai-lab.github.io/advent-calendar/'
src = open(os.path.join(base, 'index.html')).read()
viewer = open(os.path.join(base, 'viewer.html')).read()
days = re.findall(r"\{ t: (['\"])(.*?)\1, d: (['\"])(.*?)\3, v: '([^']+)', u: ([^,}]+?)(?:, b: '([^']+)')? \}", src)
# drop the viewer's generic title and social tags, they are replaced per door
generic = re.compile(r'<title>.*?</title>\n|<meta name="description"[^>]*>\n|<meta property="og:[^>]*>\n|<meta name="twitter:[^>]*>\n')
body = generic.sub('', viewer)
out = os.path.join(base, 'door')
shutil.rmtree(out, ignore_errors=True)
count = 0
for n, (_, t, _, d, v, u, b) in enumerate(days, 1):
    if u.strip() != 'SHEET':
        continue
    t = html.escape(t.replace("\\'", "'")); d = html.escape(d.replace("\\'", "'"))
    head = f'''<base href="../../">
<title>Door {n} · {t} · Youth AI Lab</title>
<meta name="description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Youth AI Lab">
<meta property="og:url" content="{U}door/{n}/">
<meta property="og:title" content="Door {n} · {t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{U}assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script>window.YAL_DAY = {n};</script>
'''
    page = body.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + head, 1)
    os.makedirs(os.path.join(out, str(n)), exist_ok=True)
    open(os.path.join(out, str(n), 'index.html'), 'w').write(page)
    count += 1
print(count, 'door pages')
