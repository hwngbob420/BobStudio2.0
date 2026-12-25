"""Soát cánh cửa phấn bằng toạ độ, không mở Blender: mỗi pose, cánh có cắt vào người không, có che người khỏi máy không. python -X utf8 soat_canh.py [S15-08,S16]
Người = cầu đầu, mũi, trụ thân, hai bàn tay (gần đúng, lệch vài mm). Cánh = hộp 57 x 9 x 86 quay quanh bản lề."""
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); T = 'C:/BobStudio2.0/_dungphim/lam-lai/tap3/'; os.environ.setdefault('BOB_KEY', T + 'khoa-gop.json'); A = [a for a in sys.argv[1:] if a.startswith('S')]; sys.argv = sys.argv[:1]
sys.path[:0] = [H, H + '/../santa_ep02', H + '/../dien_anh']; sys.dont_write_bytecode = True
import soat_vang as sv, stage3 as st, loi3, may_dong as MD  # noqa
BL, RO, DAY, CAO = (-179, 413.4), 57, 9, 86
CHON = A[0].split(',') if A else None
ease = lambda u: u * u * (3 - 2 * u)  # noqa
mix = lambda a, b, u: tuple(mix(p, q, u) for p, q in zip(a, b)) if isinstance(a, (tuple, list)) and isinstance(b, (tuple, list)) else a + (b - a) * u if isinstance(a, (int, float)) and isinstance(b, (int, float)) else (b if u > .5 else a)  # noqa


def ev(b, s, f, N):
    c = {k: v for k, v in b.items() if k != 'keys'}
    for q in b.get('keys') or ():
        t = q[0]; t = loi3.moc(s, t) if isinstance(t, str) else t * N if isinstance(t, float) else t; d = q[2] if len(q) > 2 else 5
        if isinstance(d, float): d *= N
        if f >= t: u = ease(min(1, (f - t + 1) / max(1, d))); c.update({k: mix(c[k], v, u) if c.get(k) is not None and v is not None else v for k, v in q[1].items()})
    return c


def than(v):
    """[(tên, tâm, bán kính)] quanh nhân vật."""
    x, y, yaw = v['at']; z = v.get('z', 0); a = math.radians(yaw + (v.get('head') or (0,))[0]); b = math.radians(yaw); k = {'sit': -17}.get(v.get('stance'), 0); w = lambda p, a: (x + p[0] * math.cos(a) - p[1] * math.sin(a), y + p[0] * math.sin(a) + p[1] * math.cos(a), z + p[2])  # noqa
    if v.get('stance') == 'lie': return []
    P = [('đầu', w((0, 0, 63 + k), a), 17), ('mũi', w((0, -20, 60 + k), a), 3), ('thân', w((0, 0, 32 + k), b), 11), ('chân', w((0, -2, 7), b), 9)]
    for s, dau in (('R', -1), ('L', 1)):
        q = v.get(s + 'w'); p = v.get(s); P += [('tay ' + s, tuple(q), 4)] if q else [('tay ' + s, w((p[0] if dau * p[0] > 0 else dau * abs(p[0]), p[1], p[2]), b), 4)] if p else []
    return P


def cua(rz, p):
    """Khoảng từ điểm p tới cánh đang quay rz độ (0 khi nằm trong)."""
    a = math.radians(rz); dx, dy = p[0] - BL[0], p[1] - BL[1]; u, v = dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a); return math.hypot(max(0, -u, u - RO), max(0, -v, v - DAY), max(0, p[2] - CAO, -p[2]))


def che(rz, o, p): return any(cua(rz, tuple(a + (b - a) * i / 90 for a, b in zip(o, p))) < .6 for i in range(20, 88))


def soat():
    ra = []
    for sc in sv.E['scenes']:
        for h in sc['shots']:
            s = h['id']; X = st.SH.get(s, {})
            if CHON and s not in CHON and sc['id'] not in CHON: continue
            m = {**st.SC[sc['id']].get('move', {}), **X.get('move', {})}.get('canh')
            if not m or not m.get('keys'): continue
            K_ = loi3.khoa(); N = K_.get('shots', K_)[s]['khung']; B = {}
            for n, v in [(c['char'], X.get('c', {}).get(c['char'], {})) for c in h['chars']] + list(X.get('plus', {}).items()):
                if n in X.get('minus', ()): continue
                b = {**st.SC[sc['id']].get('wear', {}).get(n, {}), **X.get('wear', {}).get(n, {})}; k = st.SC[sc['id']].get('marks', {}).get(n)
                if k: b.update(at=k[:3], **(k[3] if len(k) > 3 else {}))
                b.update(v)
                if 'at' in b: B[n] = b
            C = sv.may(s, sc['id'], h, sv.nguoi(s, sc['id'], h)); g0 = None; print(f'{s} {N} pose, người {list(B)}')
            for f in range(N):
                rz = ev({'rz': 0, **m}, s, f, N)['rz']; cam = MD.tai(s, f, N)['pos'] if s in MD.CU else C[0]; L = []
                for n, b in B.items():
                    P = than(ev(b, s, f, N)); L += [f'{n}: CẮT {t} {r - cua(rz, p):.0f}mm' for t, p, r in P if cua(rz, p) < r - (4 if 'tay' in t and rz == 0 else 1)]; q = [t for t, p, r in P if che(rz, cam, p)]
                    if len(q) >= 2 and rz: L.append(f'{n}: CHE {"+".join(q)}')
                if rz != g0 or L: print(f'   pose {f:3} cánh {rz:6.0f}  ' + ' | '.join(L)); ra += [(s, f, x) for x in L]
                g0 = rz
    return ra


if __name__ == '__main__': print(len(soat()), 'chỗ')
