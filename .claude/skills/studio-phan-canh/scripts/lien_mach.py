# -*- coding: utf-8 -*-
"""Bảng liền mạch: một dòng một shot. Không đổi shots.json, không đổi lời.

Dùng trong epNN/source/lien-mach.py:
    C(cảnh, gio=, ai={tên: N(o, T, P, m, d)}, vat=)   trạng thái đầu cảnh
    S(shot, ai={tên: N(...) | None}, vat=, gio=, thay=)   chỉ ghi cái ĐỔI; cái đổi giữ tới hết cảnh
    xuat(tập, thư mục tập, đầu trang)
    T(shot, chữ)   thứ phải thấy mà rối của shot không khai (tay, chân, vai, đồ, người bị mặc định cho thấy)
o = đứng đâu, T/P = tay trái/phải ('' = trống), m = quần áo, d = dấu trên người. None = rời phòng.
Dấu * trong ô = storyboard không ghi, Phòng Nội dung đề xuất.
"""
import json, os, re, sys

TEN = {'You': r'\bYou\b(?! tí hon)|\byour\b', 'Theo': r'\bTheo\b(?! tí hon)', 'Moxie': r'\bMoxie\b(?! tí hon)', 'Dad': r'\bDad\b|\bBố\b|\bfather\b',
       'Mom': r'\bMom\b|\bMẹ\b|\bmother\b', 'Bogdan': r'\bBogdan\b', 'Kevin': r'\bKevin\b', 'Pennywhistle': r'\bPennywhistle\b'}

CANH, SHOT = {}, {}

VAT = dict(bubble='bong bóng', cap='mũ len', page='trang giấy', watch='đồng hồ quả quýt', tag20='thẻ 0120', map='bảng bản đồ', mailbox='hộp thư đỏ',
    crosses='nét X cào', lines='gạch ngắn', soot='bồ hóng', tphone='điện thoại Theo', pen='bút', cans='hũ sơn', cracker='bánh quy', marker='bút dạ', laces='dây giày buộc',
    paintlid='nắp hũ sơn', snow='tuyết', shovel='xẻng Bogdan', apron='tạp dề hướng dương', wreath='vòng lá', backpack='cặp', window='cửa sổ', pan='chảo', pancake='bánh pancake',
    milk='sữa', plate='đĩa bánh', stove='đồng hồ bếp lò', phone='điện thoại Mom', shoe='giày Mom', collar='cổ áo', clock='đồng hồ treo tường', chair='ghế', spoon='thìa',
    notes='sổ', pencil='bút chì', blank='thẻ trống', radio='bộ đàm đỏ', uphone='điện thoại You', sink='bồn rửa', water='dải nước', juice='ly nước trái cây', towel='khăn',
    strip='dải giấy SOCKS STARTS', bag='cặp Theo', crackers='bánh quy', breath='hơi trắng', car='đèn pha xe', tag21='thẻ 0121', bowl='bát', basket='giỏ quần áo', cwatch='đồng hồ đeo tay Mom',
    housefr='mép mái nhấc', disc='đĩa nhà', cereal='hộp ngũ cốc', lamp='đèn treo bếp', clerk='thư ký', thread='chỉ đỏ', sheet='tấm phủ', kettle='ấm nước', sticker='nhãn giá',
    blind='mành', plates='đĩa úp vung', dlamp='đèn bàn', pot='nồi', sugarjar='hũ đường', boil='súp trào', sugarbowl='bát đường', tin='hộp thiếc', cookie='bánh quy vỡ', glass='kính lúp',
    thermos='bình giữ nhiệt', sandwich='bánh sandwich', snowfall='tuyết rơi', boots='bốt phải Dad', gate='cổng, hàng rào', hshovel='xẻng nhà Hollis', gloves='găng', dustpan='hót rác', tag22='thẻ 0122')


def N(o=None, T=None, P=None, m=None, d=None):
    return {k: v for k, v in dict(o=o, T=T, P=P, m=m, d=d).items() if v is not None}


def C(sc, gio, ai, vat=''):
    assert sc not in CANH, sc
    CANH[sc] = dict(gio=gio, ai=ai, vat=vat)


def S(sid, ai=None, vat=None, gio=None, thay=None):
    assert sid not in SHOT, sid
    SHOT[sid] = dict(ai=ai or {}, vat=vat, gio=gio, thay=thay)


def T(sid, thay):
    """Thứ phải thấy mà rối của shot không khai (tay, chân, vai, đồ): ghi thêm vào cột 'Phải thấy'."""
    SHOT.setdefault(sid, dict(ai={}, vat=None, gio=None, thay=None))['thay'] = thay


def _o(x):
    return str(x).replace('|', '/').replace('\n', ' ')


def xuat(ep, thu_muc, dau_trang, chen=False):
    """chen=True: ghi thêm dòng '- Liền mạch:' dưới mỗi shot trong storyboard.md (chạy sau build.py, chạy lại không nhân đôi)."""
    d = json.load(open(os.path.join(thu_muc, 'shots.json'), encoding='utf-8'))
    ids = [s['id'] for sc in d['scenes'] for s in sc['shots']]
    thua = sorted(set(SHOT) - set(ids))
    assert not thua, f'shot không có trong shots.json: {thua}'
    assert {sc['id'] for sc in d['scenes']} == set(CANH), f"cảnh lệch: {set(CANH) ^ {sc['id'] for sc in d['scenes']}}"
    L, loi, dem, nghi, DONG = list(dau_trang), [], 0, [], {}
    nhac = []
    for sc in d['scenes']:
        c = CANH[sc['id']]
        ai = {k: dict(v) for k, v in c['ai'].items()}
        vat, gio = c['vat'], c['gio']
        L += ['', f"## {sc['id']} · {sc['title']}", '',
              '| Shot | Trong phòng, đứng đâu | Phải thấy trong khung | Tay (T trái, P phải) | Quần áo · dấu trên người | Đồng hồ / giờ | Vật giữ nguyên |',
              '|---|---|---|---|---|---|---|']
        for s in sc['shots']:
            x = SHOT.get(s['id'], {})
            for k, v in x.get('ai', {}).items():
                if v is None:
                    assert k in ai, f"{s['id']}: {k} rời phòng mà chưa có mặt"
                    del ai[k]
                else:
                    ai.setdefault(k, {}).update(v)
            vat = x['vat'] if x.get('vat') is not None else vat
            gio = x['gio'] if x.get('gio') is not None else gio
            thay = []
            for ch in s['chars']:
                ten = ch['char']
                if ten not in ai:
                    loi.append(f"{s['id']}: {ten} có trong shot nhưng bảng ghi không có mặt")
                thay.append(ten + (' (lưng/tay)' if 'quay lưng' in ch.get('face', '') else ''))
            chu = ' '.join(str(s.get(k, '')) for k in ('vat_tay', 'action', 'dien'))
            co_roi = {c['char'] for c in s['chars']}
            goi = [k for k, r in TEN.items() if k not in co_roi and re.search(r, chu)]
            if goi and not x.get('thay'):
                nhac.append(f"{s['id']} ({', '.join(goi)})")
            p = []
            for i in s['props']:
                if i not in VAT:
                    loi.append(f"{s['id']}: đạo cụ chưa có tên: {i}")
                p.append(VAT.get(i, i))
            t = ', '.join(thay) + (' · ' if thay and p else '') + ', '.join(p)
            if x.get('thay'):
                t = (t + ' · ' if t else '') + x['thay']
            phong = '; '.join(f"{k}: {v.get('o', '?')}" for k, v in ai.items()) or 'không ai'
            tay = []
            for k, v in ai.items():
                h = [f'{n} {v[n]}' for n in ('T', 'P') if v.get(n)]
                if h:
                    tay.append(f"{k} {', '.join(h)}")
            mac = []
            for k, v in ai.items():
                q = ' '.join(z for z in (v.get('m'), f"[{v['d']}]" if v.get('d') else None) if z)
                if q:
                    mac.append(f'{k}: {q}')
            o = [_o(z) for z in (phong, t or '(chỉ bối cảnh)', '; '.join(tay) or 'trống', '; '.join(mac) or '-', gio, vat or '-')]
            L.append('| ' + ' | '.join([s['id']] + o) + ' |')
            DONG[s['id']] = ' · '.join(f'{n}: {z}' for n, z in zip(('trong phòng', 'phải thấy', 'tay', 'mặc và dấu', 'giờ', 'vật giữ'), o))
            if s['size'].startswith(('WS', 'MS', 'TELE')):
                co = {c['char'] for c in s['chars']}
                v_ = [k for k, v in ai.items() if k not in co and not any(w in v.get('o', '') for w in ('ngoài khung', 'QUA MÁI', 'trên gác', 'đã '))]
                if v_:
                    nghi.append(f"{s['id']}: {', '.join(v_)}")
            dem += 1
    assert not loi, '\n'.join(loi)
    assert dem == len(ids)
    ra = os.path.join(thu_muc, 'lien-mach.md')
    open(ra, 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
    print(ep, dem, 'dòng ->', ra)
    if nghi:
        print('  Cỡ trung, rộng mà người đang có mặt không nằm trong rối của shot (mở ra xem):', '; '.join(nghi))
    if nhac:
        print('  Ghi chú shot nhắc tên mà rối không khai (mở xem: có tay, chân, vai trong khung thì ghi thay=):', '; '.join(nhac))
    if chen:
        sb = os.path.join(thu_muc, 'storyboard.md')
        cu = [x for x in open(sb, encoding='utf-8').read().split('\n') if not x.startswith('- Liền mạch:')]
        moi, xong = [], set()
        for x in cu:
            moi.append(x)
            sid = x[2:].split('**')[0] if x.startswith('**S') else None
            if sid in DONG:
                moi.append('- Liền mạch: ' + DONG[sid])
                xong.add(sid)
        assert xong == set(ids), f'storyboard.md thiếu đầu shot: {sorted(set(ids) - xong)[:5]}'
        open(sb, 'w', encoding='utf-8', newline='\n').write('\n'.join(moi))
        print(' đã chèn vào', sb)


THU = {'T2': 'thứ Hai', 'T3': 'thứ Ba', 'T4': 'thứ Tư', 'T5': 'thứ Năm', 'T6': 'thứ Sáu', 'T7': 'thứ Bảy'}


def xuat_visual(ep, thu_muc, dau_trang, ngay, may_ngoai=(), dat_lai_nac=(), khong_nac=()):
    """dat_lai_nac: cảnh chiếu trước, hết cảnh thì quên nấc ghế. khong_nac: cảnh không có đĩa, không in nấc."""
    """Bảng theo dạng của Phòng Hình ảnh (visual/santa-tap-4/LIEN-MACH.md). ngay = {cảnh: chữ cột Ngày}."""
    d = json.load(open(os.path.join(thu_muc, 'shots.json'), encoding='utf-8'))
    ids = [s['id'] for sc in d['scenes'] for s in sc['shots']]
    assert not set(SHOT) - set(ids), sorted(set(SHOT) - set(ids))
    assert {sc['id'] for sc in d['scenes']} == set(CANH) == set(ngay)
    bang, rong, nac_doi, thieu, nac, dem = [], [], [], [], '', 0
    for sc in d['scenes']:
        c = CANH[sc['id']]
        ai = {k: dict(v) for k, v in c['ai'].items()}
        vat = c['vat']
        bang += ['', f"### {sc['id']} · {sc['title']} · {sc['set']}", '',
                 '| Shot | Ngày | Trong khung, chỗ đứng | Còn trong phòng, storyboard không ghi | Vết | Đĩa, mái, nấc ghế | Tay cầm (T trái, P phải) | Vật khác |',
                 '|---|---|---|---|---|---|---|---|']
        for s in sc['shots']:
            x = SHOT.get(s['id'], {})
            for k, v in x.get('ai', {}).items():
                if v is None:
                    del ai[k]
                else:
                    ai.setdefault(k, {}).update(v)
            vat = x['vat'] if x.get('vat') is not None else vat
            co = [q['char'] for q in s['chars']]
            assert not [n for n in co if n not in ai], (s['id'], co)
            phan = [p.strip() for p in (vat or '').split(';') if p.strip() and p.strip() != '-']
            dia = [p for p in phan if re.search(r'đĩa|mái|nấc', p)]
            m = re.search(r'ghế thư ký nấc (\d)', vat or '')
            if m and m[1] != nac:
                nac = m[1]
                nac_doi.append((s['id'], nac))
            if nac and not m and sc['id'] not in khong_nac:
                dia.append(f'ghế nấc {nac}')
            trong = '; '.join(f"{n}: {ai[n].get('o', '?')}" for n in co) or '(không có người)'
            ngoai = [n for n, v in ai.items() if n not in co and not v.get('o', '').startswith('QUA MÁI')]
            vet = '; '.join(f"{n}: {v['d']}" for n, v in ai.items() if v.get('d') and v['d'] != 'sạch*')
            tay = []
            for n, v in ai.items():
                h = [f'{t} {v[t]}' for t in ('T', 'P') if v.get(t)]
                if h:
                    tay.append(f"{n}: {', '.join(h)}")
            khac = [p for p in phan if p not in dia] + [VAT.get(i, i) for i in s['props']]
            khac = list(dict.fromkeys(y.strip() for p in khac for y in p.split(', ') if y.strip() != 'đĩa nhà'))
            if x.get('thay'):
                khac.append(x['thay'])
                if x['thay'].startswith('thiếu rối'):
                    thieu.append((s['id'], x['thay'].split(': ', 1)[1]))
            o = [_o(z) for z in (ngay[sc['id']], trong, ', '.join(ngoai), vet, '; '.join(dia), '; '.join(tay), ', '.join(khac))]
            bang.append('| ' + ' | '.join([s['id']] + o) + ' |')
            nguoi = [n for n in ngoai if n != 'Thư ký']
            qua_mai = co and all(ai[n].get('o', '').startswith('QUA MÁI') for n in co)
            if nguoi and not qua_mai and s['id'] not in may_ngoai and s['size'].startswith(('WS', 'MS', 'TELE')):
                rong.append((s['id'], s['size'], '; '.join(f"{n}: {ai[n].get('o', '?')}" for n in nguoi)))
            dem += 1
        if sc['id'] in dat_lai_nac:
            nac = ''
    assert dem == len(ids)
    L = list(dau_trang)
    L += ['', '## Ghế thư ký: nấc đổi ở shot nào', '', '| Từ shot | Nấc |', '|---|---|'] + [f'| {a} | {b} |' for a, b in nac_doi]
    L += ['', f'## Phải khai thêm người trong `plus` ({len(thieu)} shot, chỉ thấy một phần)', '', '| Shot | Phải thấy |', '|---|---|'] + [f'| {a} | {b} |' for a, b in thieu]
    L += ['', '## Người còn trong phòng mà storyboard không ghi', '',
          'Mặc định cho thấy (Trợ lý chốt); khung nào thấy chỗ đứng thì khai trong `plus`, không muốn thấy thì đổi góc. Không kể thư ký trên vành đĩa.', '',
          f'### {len(rong)} shot khung trung và rộng: phải xét từng shot', '', '| Shot | Cỡ | Ai, ở đâu |', '|---|---|---|'] + [f'| {a} | {b} | {c} |' for a, b, c in rong]
    L += ['', '## Bảng từng shot'] + bang
    ra = os.path.join(thu_muc, 'lien-mach.md')
    open(ra, 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
    print(ep, dem, 'dòng ->', ra, '| thiếu rối', len(thieu), '| khung trung, rộng phải xét', len(rong))
