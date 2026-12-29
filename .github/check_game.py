"""A packed game: the licence is beside it, and no readable code, recordings or private paths are inside, and it is the version it says.  check_game.py <folder> <version>"""
import pathlib, re, struct, sys
at = pathlib.Path(sys.argv[1]); game = next(f for f in at.iterdir() if f.suffix in ('.exe', '.x86_64')); b = game.read_bytes()
size, magic = struct.unpack('<Q4s', b[-12:]); assert magic == b'GDPC', 'no game data in ' + game.name
o = len(b) - 12 - size; fmt, *_, flags = struct.unpack_from('<5I', b, o + 4); base, table = struct.unpack_from('<2Q', b, o + 24)
p = o + table if fmt >= 3 else o + 96
if flags & 2: base += o
n, = struct.unpack_from('<I', b, p); p += 4; bad = []
for _ in range(n):
    k, = struct.unpack_from('<I', b, p); name = b[p + 4:p + 4 + k].rstrip(b'\0').decode().removeprefix('res://'); p += 4 + k
    s, z = struct.unpack_from('<2Q', b, p); p += 36; x = b[base + s:base + s + z]
    if re.search(r'\.(gd|py|wav|mp3|flac|psd|blend|sh)$|(^|/)(tests|tools)/', name): bad.append('must not be inside: ' + name)
    if name == 'project.binary' and sys.argv[2].encode() not in x: bad.append('the game is not version ' + sys.argv[2])
    if re.search(rb'[A-Z]:[\\/]Users[\\/]|@gmail\.com', x): bad.append('private words in: ' + name)
if (at / 'LICENSES.txt').read_bytes().replace(b'\r', b'') != pathlib.Path('LICENSE.txt').read_bytes().replace(b'\r', b''): bad.append('the licence differs from the one on the page')
print('\n'.join(bad) or '%s is fine: %d files inside' % (game.name, n)); sys.exit(bool(bad))
