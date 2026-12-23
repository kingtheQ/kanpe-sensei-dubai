# Small drawing helpers shared by hnd/nbo/doh/rvn recipes (work canvas 160x160).
SKIN = '#f6c84a'  # Noto emoji yellow skin


def person(cx, top, h, head, shirt, pants='#3b4a6b', shoes='#3a2a20', arms=None, flip=False, hs=None):
    """A standing figure: emoji head + flat body. top = top of head, h = full height.
    arms: list of ('L'|'R', (x,y)) end points of the hands (default: hanging down)."""
    hs = hs or h * 0.40
    hy = top + hs / 2
    neck = top + hs * 0.92
    bw = h * 0.30
    by1 = neck + h * 0.30
    leg = top + h
    ops = []
    # legs
    lw = bw * 0.36
    ops.append(('rect', pants, cx - bw / 2 + 1, by1 - 4, cx + bw / 2 - 1, by1 + 2))
    ops.append(('rect', pants, cx - bw / 2 + 1, by1, cx - bw / 2 + 1 + lw, leg - 4))
    ops.append(('rect', pants, cx + bw / 2 - 1 - lw, by1, cx + bw / 2 - 1, leg - 4))
    ops.append(('rect', shoes, cx - bw / 2 - 1, leg - 6, cx - bw / 2 + 1 + lw, leg))
    ops.append(('rect', shoes, cx + bw / 2 - 1 - lw, leg - 6, cx + bw / 2 + 1, leg))
    # arms
    sl = (cx - bw / 2 + 2, neck + 5)
    sr = (cx + bw / 2 - 2, neck + 5)
    aw = max(7, int(h * 0.075))
    if arms is None:
        arms = [('L', (cx - bw / 2 - 4, by1 + 2)), ('R', (cx + bw / 2 + 4, by1 + 2))]
    for side, end in arms:
        s = sl if side == 'L' else sr
        ops.append(('line', shirt, [s, end], aw))
        ops.append(('ell', SKIN, end[0] - aw * 0.65, end[1] - aw * 0.65, end[0] + aw * 0.65, end[1] + aw * 0.65))
    # torso
    ops.append(('rrect', shirt, cx - bw / 2, neck, cx + bw / 2, by1 + 2, 5))
    # head
    ops.append(('e', head, cx, hy, hs, {'flip': 1} if flip else {}))
    return ops


def suitcase(x0, y0, x1, y1, col='#3a7bd5', dark='#24508f'):
    w = x1 - x0
    return [
        ('arc', dark, x0 + w * 0.30, y0 - 12, x0 + w * 0.70, y0 + 8, 180, 360, 6),
        ('rrect', col, x0, y0, x1, y1, 4),
        ('rect', dark, x0 + w * 0.25, y0 + 3, x0 + w * 0.32, y1 - 3),
        ('rect', dark, x0 + w * 0.68, y0 + 3, x0 + w * 0.75, y1 - 3),
    ]


def snow_ground(y=128, col='#eef4fb', x0=6, x1=154):
    return [('ell', col, x0, y, x1, y + 26)]


def xf(ops, dx=0, dy=0, s=1.0, sy=None, ox=80, oy=80):
    """Move/scale a list of ops: p' = o + (p - o) * s + d."""
    sy = s if sy is None else sy
    X = lambda x: ox + (x - ox) * s + dx
    Y = lambda y: oy + (y - oy) * sy + dy
    out = []
    for op in ops:
        k = op[0]
        if k in ('rect', 'ell', 'rrect', 'arc', 'pie'):
            x0, y0, x1, y1 = op[2:6]
            rest = list(op[6:])
            if k == 'rrect':
                rest[0] = rest[0] * min(s, sy)
            if k == 'arc' and len(rest) > 2:
                rest[2] = int(max(4, round(rest[2] * min(s, sy))))
            out.append((k, op[1], X(x0), Y(y0), X(x1), Y(y1)) + tuple(rest))
        elif k == 'poly':
            out.append((k, op[1], [(X(x), Y(y)) for x, y in op[2]]))
        elif k == 'line':
            w = op[3] if len(op) > 3 else 6
            out.append((k, op[1], [(X(x), Y(y)) for x, y in op[2]], int(max(4, round(w * min(s, sy))))))
        elif k == 'e':
            o = dict(op[5]) if len(op) > 5 else {}
            out.append(('e', op[1], X(op[2]), Y(op[3]), op[4] * s, o))
        elif k in ('erase', 'erase_ell'):
            out.append((k, X(op[1]), Y(op[2]), X(op[3]), Y(op[4])))
        else:
            out.append(op)
    return out
