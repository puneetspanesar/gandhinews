#!/usr/bin/env python3
"""Cut-outs for the lead picture (owner, November 30, 2026).

The lead story at the top of the front page sits on a black panel. When its
photograph shows a person, the person is cut out of the background and stands
on the black. Buildings, crowds and wide scenes keep the full photograph.

Run before every build:  python3 newsroom/scripts/cutout.py
It looks at every photograph in content/photos.map.json that has not been
checked yet, makes /photos/cut-<name>-1280.webp (and -640) when the photograph
passes the checks below, and records the result on the entry:
  "cut": {"src", "src800", "width", "height"}   cut-out made
  "cut": false                                   not suitable, full photo stays
Re-check one photograph with --redo <src name>, or every one with --redo-all.
Turn a bad cut-out off by hand with "cut": false on its entry.
"""
import json, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / 'content' / 'photos.map.json'
PUB = ROOT / 'public'

try:
    from rembg import remove, new_session
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'rembg[cpu]'], check=True)
    from rembg import remove, new_session
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

_S = {}
def sess(name):
    if name not in _S: _S[name] = new_session(name)
    return _S[name]

def mask(im, model):
    return np.asarray(remove(im, session=sess(model), only_mask=True), dtype=np.uint8)

def judge(im):
    """Return (alpha, reason). alpha is None when the photo should stay whole."""
    a = mask(im, 'isnet-general-use')
    h = mask(im, 'u2net_human_seg')
    A = a > 128; H = h > 128
    cover = A.mean()
    if cover < 0.10 or cover > 0.78: return None, f'subject covers {cover:.0%} of the frame'
    if H.mean() < 0.08: return None, 'no person found'
    if (A & H).sum() / max(A.sum(), 1) < 0.75: return None, 'subject is not mainly a person'
    lab, n = ndimage.label(A)
    sizes = ndimage.sum(A, lab, range(1, n + 1))
    keep = [i + 1 for i, s in enumerate(sizes) if s >= 0.04 * A.sum()]
    K = np.isin(lab, keep)
    if sizes.max() / A.sum() < 0.6: return None, 'subject is in pieces'
    rows = np.where(K.any(1))[0]
    if rows.max() < 0.95 * im.height: return None, 'subject does not reach the bottom of the frame'
    if rows.min() <= 2: return None, 'subject is cut off at the top'
    # Clean edges: drop faint fringe and stray specks, soften the outline by a pixel.
    al = np.where(K, a, 0).astype(np.uint8)
    al[al < 40] = 0
    al = np.asarray(Image.fromarray(al).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8)))
    return al, 'ok'

def make(src):
    path = PUB / src.lstrip('/')
    im = Image.open(path).convert('RGB')
    if im.width < 900: return None, f'source is only {im.width}px wide'
    al, why = judge(im)
    if al is None: return None, why
    rgba = im.copy(); rgba.putalpha(Image.fromarray(al))
    bb = Image.fromarray(al).point(lambda v: 255 if v > 20 else 0).getbbox()
    rgba = rgba.crop(bb)
    stem = path.name.replace('-1280.jpg', '').replace('.jpg', '')
    out, out640 = PUB / 'photos' / f'cut-{stem}-1280.webp', PUB / 'photos' / f'cut-{stem}-640.webp'
    rgba.save(out, quality=86, method=6)
    sm = rgba.copy(); sm.thumbnail((640, 640 * rgba.height // rgba.width)); sm.save(out640, quality=84, method=6)
    return {'src': f'/photos/{out.name}', 'src800': f'/photos/{out640.name}', 'width': rgba.width, 'height': rgba.height}, 'ok'

def main():
    args = sys.argv[1:]
    M = json.loads(MAP.read_text())
    redo_all = '--redo-all' in args
    redo = args[args.index('--redo') + 1] if '--redo' in args else None
    done = {}
    for k, v in M.items():
        if v.get('graphic') or not v.get('src', '').endswith('.jpg'): continue
        src = v['src']
        again = redo_all or (redo and redo in src)
        if 'cut' in v and not again: done.setdefault(src, v['cut']); continue
        if src not in done or again and src not in done:
            r, why = make(src)
            done[src] = r if r else False
            print(('cut  ' if r else 'skip ') + src + ('' if r else f'  ({why})'))
        v['cut'] = done[src]
    MAP.write_text(json.dumps(M, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    main()
