"""The page: every link and picture is there, the licence is there, and nothing lies here that does not belong to the page."""
import pathlib, re, subprocess, sys
bad = []
files = subprocess.run(['git', 'ls-files'], capture_output=True, text=True, check=True).stdout.split('\n')[:-1]
for f in files:
    if not re.fullmatch(r'README\.md|CHANGELOG\.md|LICENSE\.txt|\.gitignore|pictures/[\w-]+\.(jpg|png)|\.github/[\w/-]+\.(yml|py)', f): bad.append('does not belong here: ' + f)
    if pathlib.Path(f).stat().st_size > 5_000_000: bad.append('too big, games go into the releases: ' + f)
page = pathlib.Path('README.md').read_text(encoding='utf-8')
for link in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', page):
    link = link[0] or link[1]
    if not link.startswith(('http', '../../', '#')) and not pathlib.Path(link).is_file(): bad.append('broken link: ' + link)
if 'Nerd Studio. All rights reserved.' not in pathlib.Path('LICENSE.txt').read_text(encoding='utf-8')[:200]: bad.append('the licence does not start with the notice')
if not re.search(r'^## \d+\.\d+\.\d+ ', pathlib.Path('CHANGELOG.md').read_text(encoding='utf-8'), re.M): bad.append('no version in CHANGELOG.md')
print('\n'.join(bad) or 'the page is fine: %d files' % len(files)); sys.exit(bool(bad))
