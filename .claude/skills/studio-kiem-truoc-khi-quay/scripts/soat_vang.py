"""Soát liền mạch bằng toạ độ, không mở Blender, vài giây. python -X utf8 soat_vang.py [thư mục chứa stage3.py khác] [S15,S16-08]
1) VẮNG: nhân vật có ở shot trước và shot sau cùng cảnh, đứng gần như một chỗ, mà shot giữa không có dù máy nhìn thấy chỗ đó.
   NGHI: shot trước có, sau đó không thấy nữa trong cảnh (có thể đã đi thật), máy vẫn nhìn thấy chỗ đó.
2) LẤM: mức bồ hóng của một người tụt xuống giữa hai lần xuất hiện liền nhau.
Chỉ là danh sách để mở ra xem: máy đứng xuyên qua người (cảnh cận) vẫn có thể bị kêu oan khi vật cản che."""
import sys, os, json, math
H = os.path.dirname(os.path.abspath(__file__)); A = sys.argv[1:]; NGUON = next((a for a in A if os.path.isdir(a)), H); CHON = next((a.split(',') for a in A if not os.path.isdir(a)), None)
sys.path.insert(0, os.path.abspath(NGUON)); sys.dont_write_bytecode = True; import stage3 as st  # noqa
E = json.load(open(os.path.join(H, '..', '..', '..', 'productions', 'my-dad-was-santa', 'ep03', 'shots.json'), encoding='utf-8'))
CAM = {'CU1': (85, 282), 'CU2': (85, 516), 'MS1': (50, 415), 'MS2': (50, 455), 'WS': (35, 566), 'WSW': (35, 871), 'TELE': (100, 1000), 'MAC': (100, 360)}
CAO = {'Dad': 112, 'Mom': 104}                                             # cao xấp xỉ, mm; trẻ con 84


def nguoi(s, sc, h):
    """{tên: (chỗ đầu, chỗ cuối, lấm đầu, lấm cuối)}; toạ độ gồm z."""
    S, X, R = st.SC[sc], st.SH.get(s, {}), {}
    ten = [(c['char'], X.get('c', {}).get(c['char'], {})) for c in h['chars']] + list(X.get('plus', {}).items())
    for n, v in ten:
        if n in X.get('minus', ()): continue
        b = {**S.get('wear', {}).get(n, {}), **X.get('wear', {}).get(n, {})}; m = S.get('marks', {}).get(n)
        if m: b.update(at=m[:3], **(m[3] if len(m) > 3 else {}))
        b.update(v)
        if 'at' not in b: continue
        P = [(b['at'], b.get('z', 0))]; L = [b.get('boi', 0)]
        for k in b.get('keys', ()):
            if 'at' in k[1] or 'z' in k[1]: P.append((k[1].get('at', P[-1][0]), k[1].get('z', P[-1][1])))
            if 'boi' in k[1]: L.append(k[1]['boi'])
        R[n] = (P[0], P[-1], L[0], L[-1], b.get('stance'))
    return R


def may(s, sc, h, N):
    X = st.SH.get(s, {}).get('cam', {}); code = h['cam']['code'] if h['cam']['code'] in CAM else 'MS1'; lens, d = CAM[code]
    if 'w' in X: lens = X.get('lens', lens); d = X['w'] * lens / 36
    if 'at' in X: at = X['at']
    else:
        P = [(*v[0][0][:2], v[0][1] + (62 if code[:2] == 'CU' else 50)) for k, v in N.items() if k not in st.SH.get(s, {}).get('plus', {})]
        if not P: return None
        at = tuple(sum(p[i] for p in P) / len(P) + X.get('off', (0, 0, 0))[i] for i in range(3))
    if 'pos' in X: pos = X['pos']; lens = 36 * math.dist(pos, at) / X['w']
    else:
        az, el = math.radians(X.get('az', st.SC[sc].get('az', -90))), math.radians(X.get('el', 9.4 if code != 'MAC' else 22)); lens *= 1 if code == 'MAC' else X.get('siet', 1.12)
        pos = (at[0] + d * math.cos(el) * math.cos(az), at[1] + d * math.cos(el) * math.sin(az), at[2] + d * math.sin(el))
    return pos, at, lens


def chieu(c, p):
    """(x, y, sâu): khung là -1..1 theo cả hai chiều."""
    pos, at, f = c; w = [a - b for a, b in zip(at, pos)]; n = math.hypot(*w); w = [q / n for q in w]; r = (w[1], -w[0], 0); k = math.hypot(*r[:2]) or 1; r = (r[0] / k, r[1] / k, 0)
    u = (r[1] * w[2], -r[0] * w[2], r[0] * w[1] - r[1] * w[0]); v = [a - b for a, b in zip(p, pos)]; z = sum(a * b for a, b in zip(v, w))
    return (sum(a * b for a, b in zip(v, r)) / z * f / 18, sum(a * b for a, b in zip(v, u)) / z * f / 10.125, z) if z > 1 else (9, 9, z)


def thay(c, ten, cho, dang):
    """Phần thân (0..1) lọt vào khung, tính ở 5 độ cao; người đứng giữa máy và chủ thể thì bỏ qua (quy ước cảnh đơn: máy đứng thay chỗ họ)."""
    (at, z), cao = cho, CAO.get(ten, 84); H_ = [(at[0], at[1] - 50, z + q) for q in (4, 12, 20, 28, 36)] if dang == 'lie' else [(*at[:2], z - (17 if dang == 'sit' else 0) + cao * q) for q in (.15, .35, .55, .75, .92)]
    q = [chieu(c, p) for p in H_]; return 0 if q[2][2] < math.dist(c[0], c[1]) - 38 else sum(abs(x) < 1.04 and abs(y) < 1 for x, y, _ in q) / 5


def chay():
    ra, truoc, CU = [], {}, []                                              # CU: (shot, người, phòng) của cảnh liền trước
    for sc in E['scenes']:
        I = [h['id'] for h in sc['shots']]; G = {h['id']: h for h in sc['shots']}; N = {s: nguoi(s, sc['id'], G[s]) for s in I}; phong = {s: st.SH.get(s, {}).get('set', st.SC[sc['id']]['set']) for s in I}
        for i, s in enumerate(I):
            for n, v in N[s].items():
                if n in truoc and truoc[n][1] > v[2]: ra.append((s, 'LẤM', f'{n} từ mức {truoc[n][1]} ({truoc[n][0]}) xuống {v[2]}'))
                truoc[n] = (s, v[3])
            c = may(s, sc['id'], G[s], N[s])
            if s in st.LOP and st.LOP[s] == 'B' or c is None: continue
            for n in {k for t in I for k in N[t]} | {k for _, v, r in CU if r == phong[s] for k in v}:
                if n in N[s]: continue
                t = next((t for t in reversed(I[:i]) if n in N[t] and phong[t] == phong[s]), None); m = next((t for t in I[i + 1:] if n in N[t] and phong[t] == phong[s]), None)
                nt = N
                if not t and m: t = next((q for q, v, r in reversed(CU) if n in v and r == phong[s]), None); nt = {q: v for q, v, r in CU}
                if not t: continue
                P1, P2 = nt[t][n][1], N[m][n][0] if m else None
                if P2 and math.dist(P1[0][:2], P2[0][:2]) > 70: continue
                q = min(thay(c, n, P, nt[t][n][4]) for P in ([P1, P2] if P2 else [P1]))
                if q >= .4: ra.append((s, 'VẮNG' if m else 'NGHI', f'{n}: {t} đứng ở {tuple(round(x) for x in P1[0][:2])}' + (f', {m} vẫn ở đó' if m else ', sau đó không thấy nữa') + f'; khung thấy {q:.0%} thân'))
        CU = [(s, N[s], phong[s]) for s in I]
    return [r for r in ra if not CHON or any(r[0] == x or r[0].rsplit('-', 1)[0] == x for x in CHON)]


if __name__ == '__main__':
    R = chay()
    for r in R: print(*r)
    print(len(R), 'chỗ cần mở ra xem')
