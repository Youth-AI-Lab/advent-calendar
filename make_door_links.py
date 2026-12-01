# Short links for the posts: door/N/ opens viewer.html?d=N (ideation sheets only).
# Each page carries its own social preview (door number and title). Run again if DAYS changes in index.html.
import re, os, html, shutil
base = os.path.dirname(os.path.abspath(__file__))
U = 'https://youth-ai-lab.github.io/advent-calendar/'
src = open(os.path.join(base, 'index.html')).read()
days = re.findall(r"\{ t: (['\"])(.*?)\1, d: (['\"])(.*?)\3, v: '([^']+)', u: ([^,}]+?)(?:, b: '([^']+)')? \}", src)
out = os.path.join(base, 'door')
shutil.rmtree(out, ignore_errors=True)
n_pages = 0
for n, (_, t, _, d, v, u, b) in enumerate(days, 1):
    if u.strip() != 'SHEET':
        continue
    t = html.escape(t.replace("\\'", "'")); d = html.escape(d.replace("\\'", "'"))
    target = f'../../viewer.html?d={n}'
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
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
<meta http-equiv="refresh" content="0; url={target}">
<link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
<script>location.replace('{target}');</script>
</head>
<body style="font-family:sans-serif;text-align:center;padding:40px">
<p><a href="{target}">Open door {n}: {t}</a></p>
</body>
</html>
'''
    os.makedirs(os.path.join(out, str(n)), exist_ok=True)
    open(os.path.join(out, str(n), 'index.html'), 'w').write(page)
    n_pages += 1
print(n_pages, 'door pages')
