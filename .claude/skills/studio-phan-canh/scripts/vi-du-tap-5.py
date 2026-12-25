# -*- coding: utf-8 -*-
"""Dữ liệu liền mạch tập 5. Chạy: python -X utf8 ep05/source/lien-mach.py (từ thư mục series)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', '..'))
sys.dont_write_bytecode = True
from lien_mach import C, S, N, T, xuat_visual  # noqa: E402

SC = 'sạch*'
YN = 'nhà (áo len vàng), tất lệch*'
YP = 'ngủ (pyjama), tất lệch'
YD = 'ra đường, không ba lô*'
MY = 'yếm'
TG = 'gi lê, mũ len'
TK = 'gi lê + áo khoác mở khoá, mũ len'
DN = 'nhà (sơ mi kẻ, đi tất)'
BAC = {1: '157,5°', 2: '135°', 3: '112,5°', 4: '90°', 5: '67,5°', 6: '45°', 7: '22,5°', 8: '0°, nhìn thẳng'}
G = lambda n: f'ghế thư ký nấc {n} ({BAC[n]})'  # noqa: E731

# ---------- S01: chiếu trước S04, thứ Tư ----------
C('S01', 'T4 16:00', {
    'You': N('ghế chân ngắn phía Bắc, dưới đèn', 'mái nhỏ', 'thìa', YN, SC),
    'Moxie': N('mép bàn, cằm tì mặt bàn', 'áp dưới cằm', 'áp dưới cằm', MY, SC),
    'Theo': N('đứng lùi sau, ngoài khung* (theo S04)', '', '', TK, SC)}, 'đĩa nhà trên bàn dưới đèn; bát, hộp ngũ cốc')
S('S01-01', {'You': N(T='nhấc mái nhà mình; (You tí hon) mái bé hơn')})
S('S01-02', {'You': N(T='mái nhỏ')})
S('S01-04', {'You': N(P='xoè, thìa rơi')})
S('S01-05', {'Thư ký': N('trên vành đĩa, quay lưng', d='che mắt xanh')}, vat='đĩa; mái thư ký bật mở; ghế 180°, chưa xoay')
S('S01-06', vat='đĩa; ' + G(1))

# ---------- S02: thứ Tư sáng ----------
C('S02', 'T4 sáng, khoảng 7:30*', {
    'Mom': N('kiễng chân ở tường đồng hồ', 'đồng hồ treo', 'đồng hồ treo', 'đi làm*', SC),
    'Theo': N('ngồi bàn, ăn ngũ cốc', '', 'thìa', TG + '; áo khoác treo cạnh cửa sau*', SC),
    'You': N('ngồi cạnh bàn bên kia', '', '', 'nhà (áo len vàng)', SC),
    'Dad': N('đang đi tới cửa, ngoài khung', 'giỏ quần áo', 'giỏ quần áo', DN, SC)}, 'thẻ 0121 ở lưng đồng hồ; bát ngũ cốc của You')
S('S02-02', {'Mom': N('đứng cạnh bồn, ngoài khung', '', 'đồng hồ*'), 'Theo': N(P='thẻ 0121, duỗi xa')}, vat='thìa gác trong bát')
S('S02-03', {'Dad': N('đứng giữa khung cửa, đầu thẳng')})
S('S02-04', {'Theo': N(P='thìa chống trong bát'), 'You': N(T='trên đùi', P='trên đùi')}, vat='thẻ 0121 đã để trên bàn; đồng hồ trên tay Mom*')
S('S02-05', {'Theo': N('đứng dậy, ra cửa sau (lấy áo khoác*)', P='đặt thìa xuống')}, vat='thẻ 0121 trên bàn; thìa cạnh bát')

# ---------- S03: thứ Tư sau giờ học ----------
C('S03', 'T4 khoảng 15:30*; đèn phòng bí mật treo cao', {
    'Moxie': N('phòng bí mật*', '', '', MY, SC),
    'You': N('phòng bí mật*', '', '', YN, SC),
    'Theo': N('phòng bí mật*', '', '', TK, SC)}, 'bếp: đồng hồ đã treo lại, chỉ đỏ dọc chân tường tới cửa hầm')
S('S03-02', {'Moxie': N('lần theo chỉ tới tấm phủ', 'lần chỉ', 'lần chỉ')}, vat='chỉ đỏ; tấm phủ trùm đĩa')
S('S03-03', {'Moxie': N('trước thùng gỗ, kéo phủ', 'kéo tấm phủ', 'kéo tấm phủ'), 'You': N('một bên thùng'), 'Theo': N('bên kia thùng')}, vat='đĩa trên thùng, mọi mái đóng; chỉ đỏ')
S('S03-04', {'Moxie': N('đi một vòng quanh thùng, dừng quay lưng về đèn (mặt trong BÓNG)', 'chắp sau lưng', 'chắp sau lưng')}, vat='đĩa; tấm phủ dưới sàn*')
S('S03-06', {'Moxie': N('cúi sát đĩa (mặt trong BÓNG)', '', 'cạy mái')})
S('S03-07', {'Moxie': N('chui dưới tấm phủ (mặt trong BÓNG)', 'giữ mép vải', 'kéo mái')}, vat='đĩa; tấm phủ trùm Moxie')
S('S03-08', {'Moxie': N('cạnh thùng, ngoài khung', '', ''), 'Theo': N('đứng trên bục cạnh bóng đèn', 'ngón trỏ chỉ mặt mình', 'thẻ 0121 (cầm theo từ bếp)')}, vat='đĩa; thẻ ở đầu chỉ đỏ')

# ---------- S04-S08: thứ Tư chiều, bếp ----------
C('S04', 'T4 16:00', {
    'You': N('vào từ mép trái, đặt đĩa giữa bàn, ngồi ghế chân ngắn phía Bắc', 'đĩa (bưng hai tay)', 'đĩa; rồi đổ ngũ cốc', YN, SC),
    'Moxie': N('mép bàn', '', '', MY, SC),
    'Theo': N('đứng lùi', '', '', TK, SC)}, 'đĩa dưới đèn, chậu hoa dời ra mép; ấm bốc hơi trên bếp lò')
S('S04-02', {'You': N('ngồi ghế Bắc dưới đèn', 'đặt mép bàn', 'thìa, giơ như que chỉ')}, vat='đĩa; bát ngũ cốc; ấm bốc hơi')
S('S04-03', {'You': N(T='khuỷu tì bàn', P='thìa')})
S('S04-04', {'You': N(T='')}, vat='đĩa QUAY (thuận kim đồng hồ); mái thư ký đóng; ấm')
S('S04-05', {'Theo': N(P='xoè ra phía đĩa, không chạm')})
S('S04-06', {'You': N(T='úp trên mái, bị đĩa kéo', P='thìa'), 'Theo': N(P='')}, vat='đĩa quay rồi dừng; ấm')
S('S04-07', {'You': N(T='nhấc mái nhà mình, giữ', P='thìa')}, vat='đĩa dừng; mái nhà You mở (tay trái You); ấm')
S('S04-08', {'You': N(T='giữ mái nhà mình', P='thìa lớn rơi (nửa sau shot)'), 'Moxie': N('cằm tì mặt bàn', 'áp dưới cằm', 'áp dưới cằm')}, vat='mái nhà You mở')
S('S04-09', {'You': N(P=''), 'Moxie': N('cúi nhìn vành đĩa', '', 'ngón trỏ đếm một'), 'Theo': N('cúi nhìn vành đĩa', '', ''),
             'Thư ký': N('trên vành, quay một nấc', d='che mắt xanh')}, vat='mái nhà You mở (tay trái You); ' + G(1))

C('S05', 'T4 khoảng 16:15*', {
    'You': N('ghế Bắc dưới đèn', 'giữ mái nhà mình (mở từ S04-07)', '', YN, SC),
    'Moxie': N('cạnh bàn', '', '', MY, SC),
    'Theo': N('ghế đầu bàn, xa đĩa', '', '', TK, SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa dưới đèn; mái nhà You mở; ấm bốc hơi; ' + G(1))
S('S05-01', {'Theo': N('ngồi ghế, lết dần sát đĩa', 'nắm mặt ghế', 'nắm mặt ghế')})
S('S05-03', {'Theo': N('ngồi sát đĩa', '', '')})
S('S05-04', {'Theo': N(P='bút chì')})
S('S05-05', {'Moxie': N(T='giơ mu bàn tay', P='bút dạ', d='mu tay TRÁI 1 vạch'), 'Theo': N(P='')})
S('S05-06', {'Moxie': N(T='', P='bút dạ*'), 'You': N(T='cuối shot đặt mái xuống')}, vat='đĩa; mái nhà You còn mở, qua mái thấy Moxie tí hon; ấm bốc hơi sau lưng; ' + G(1))
S('S05-07', {'You': N(T='đặt trên bàn', P='đặt trên bàn')}, vat='đĩa dưới đèn, mọi mái nhà đóng; ấm; ' + G(1))

C('S06', 'T4 khoảng 16:30*', {
    'You': N('ghế Bắc dưới đèn', 'bắt mép mái', '', YN, SC),
    'Moxie': N('cạnh bàn, chụm đầu', 'áp vào người', 'áp vào người', MY, 'mu tay TRÁI 1 vạch'),
    'Theo': N('cạnh bàn, chụm đầu', '', '', TK, SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa quay rồi dừng; ' + G(1))
S('S06-02', {'You': N(T='giữ mái Pennywhistle*'), 'Pennywhistle': N('QUA MÁI: ngồi bàn bếp nhà bà', 'vòng lá trên đùi', 'cạy nhãn giá', 'tạp dề', SC)}, vat='mái Pennywhistle mở; ' + G(1))
S('S06-04', {'Pennywhistle': N(T='vòng lá, duỗi', P='vòng lá; nhãn dính ngón cái')})
S('S06-05', {'Pennywhistle': N(T='vòng lá trên đùi', P='ngón cái còn dính nhãn')})
S('S06-06', {'Pennywhistle': N(P='ấn nhãn lại vòng lá')})
S('S06-07', vat='mái Pennywhistle mở; ' + G(2))
S('S06-08', {'Moxie': N(T='giơ mu bàn tay', P='bút dạ', d='mu tay TRÁI 2 vạch')})

C('S07', 'T4 khoảng 16:50*, nắng cam thấp', {
    'You': N('ghế Bắc dưới đèn', '', '', YN, SC),
    'Moxie': N('chen khuỷu vào dưới đèn', 'chống bàn', 'chống bàn', MY, 'mu tay TRÁI 2 vạch'),
    'Theo': N('ngồi sát đĩa', '', '', TK, SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa; mái xem trước đã đặt xuống; ' + G(2))
S('S07-02', {'Moxie': N('leo lên mặt bàn', 'chống bàn', 'chống bàn'), 'Theo': N(P='giơ cản')})
S('S07-03', {'Moxie': N('ngồi xếp bằng GIỮA ĐĨA, quay theo đĩa', 'bám mép', 'bám mép, cuối shot nhấc mái Bogdan'), 'Theo': N(P=''), 'You': N('cạnh bàn')},
  vat='đĩa quay chở Moxie rồi dừng; ' + G(2))
S('S07-04', {'Moxie': N('đã tụt khỏi đĩa, cạnh bàn', '', ''), 'You': N('cạnh bàn', 'giữ mái Bogdan (nhận từ Moxie)'),
             'Bogdan': N('QUA MÁI: giữa bếp nhà ông', 'ngang eo xẻng', 'cán xẻng', 'áo choàng, ủng', SC)}, vat='mái Bogdan mở; ' + G(2))
S('S07-07', {'Moxie': N(T='vỗ hờ', P='vỗ hờ (bút đặt trên bàn)')})
S('S07-08', {'Bogdan': N(T='', P='kéo mành (sau khi dựng xẻng tựa ghế)'), 'Moxie': N(T='', P='')}, vat='mái Bogdan còn mở, mành kéo xuống; ' + G(2))
S('S07-09', vat='mái Bogdan mở; ' + G(3))
S('S07-10', {'Theo': N('ngồi thẳng lưng', 'khoanh', 'khoanh')})
S('S07-11', {'Moxie': N(T='giơ mu bàn tay', P='bút dạ', d='mu tay TRÁI 3 vạch')})

C('S08', 'T4 chạng vạng, khoảng 17:15*', {
    'You': N('ghế Bắc dưới đèn', 'đặt cạnh đĩa', 'đặt cạnh đĩa', YN, SC),
    'Moxie': N('cạnh bàn', '', '', MY, 'mu tay TRÁI 3 vạch'),
    'Theo': N('ngồi cạnh bàn', '', '', TK, SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa; mái Bogdan đã đặt xuống; bánh quy, bát của You; ' + G(3))
S('S08-02', {'You': N(T='giữ mái Kevin*', P=''), 'Kevin': N('QUA MÁI: ngồi một mình ở bàn nhà mình', '', '', 'áo khoác ngoài áo len, đeo cặp', SC)}, vat='mái Kevin mở; ' + G(3))
S('S08-03', {'Kevin': N('QUA MÁI: đứng, co gối TRÁI, há miệng', 'đặt cặp xuống sàn', '', 'áo khoác ngoài áo len, cặp đã bỏ')})
S('S08-04', {'Moxie': N(T='bịt miệng hờ', P='bịt miệng hờ')})
S('S08-05', {'Moxie': N(T='', P='')})
S('S08-06', {'Kevin': N('QUA MÁI: ngồi ăn, còn mặc áo khoác', 'nhấc vung', 'thìa')})
S('S08-07', {'You': N(P='thìa (nhặt lại*)')})
S('S08-08', vat='mái Kevin mở; ' + G(4))
S('S08-09', {'Kevin': None, 'Theo': N('đứng dậy', 'giữ gấu áo', 'kéo khoá áo khoác', 'gi lê + áo khoác KÉO KHOÁ, mũ len')})
S('S08-10', {'Theo': N('đi ra, qua cạnh bát của You', '', 'đặt bánh quy cuối cạnh bát'), 'You': N(T='', P='')}, vat='bánh quy cạnh bát; ống bánh rỗng; mái Kevin đã đặt xuống*; ' + G(4))

# ---------- S09-S11: thứ Tư tối, phòng You ----------
C('S09', 'T4 21:00', {
    'You': N('ngồi bàn học', 'điện thoại', 'điện thoại', YP, SC),
    'Thư ký': N('trên vành, mái đóng')}, 'đĩa dưới đèn bàn, ' + G(4))
S('S09-02', {'You': N(P='ngón cái gõ, xoá')})
S('S09-04', {'You': N(T='', P='điện thoại, đặt úp xuống')})
S('S09-05', {'You': N(P='bẻ chao đèn bàn vào mặt')}, vat='điện thoại úp trên bàn; đĩa')

C('S10', 'T4 khoảng 21:05*', {
    'You': N('ngồi bàn học', 'giữ mái nhà Theo', '', YP, SC),
    'Theo': N('QUA MÁI: đứng trước bếp nhà mình', 'quai nồi', 'thìa', 'gi lê, đi tất, không mũ không áo khoác', SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa; mái Theo mở; nồi súp, bếp tắt; bộ đàm tựa hũ đường; ' + G(4))
S('S10-02', {'Theo': N(T='', P='bộ đàm, ngón cái nhấn')}, vat='thìa trong nồi; mái Theo mở; ' + G(4))
S('S10-05', {'Theo': N(P='bộ đàm')}, vat='mái Theo mở; ' + G(5))

C('S11', 'T4 khoảng 21:15*', {
    'You': N('ngồi bàn học', 'đặt mái xuống rồi nhấc lại', 'đặt trên bàn', YP, SC),
    'Theo': N('QUA MÁI: trong bếp nhà mình', '', 'bộ đàm', 'gi lê, đi tất', SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa; mái Theo mở; ' + G(5))
S('S11-02', {'You': N(T='giữ mái'), 'Theo': N('kiễng lấy bát ở kệ', 'bát, thìa', 'bát, thìa (đặt bộ đàm trước)')}, vat='bộ đàm cạnh hũ đường; nồi trên bếp tắt')
S('S11-03', {'Theo': N('đặt hai chỗ ăn, bật bếp', '', 'đặt bát, xoay thìa, vặn bếp')}, vat='hai bát hai thìa trên bàn; bếp bật; bộ đàm cạnh hũ đường')
S('S11-04', {'Theo': N('ngồi ghế Nam, mặt ra cửa sau', 'trong lòng', 'trong lòng')})
S('S11-06', {'Theo': N('đứng dậy, cất một bát một thìa', 'cất bát', 'tắt bếp, rồi cất thìa')}, vat='nồi trào rồi tắt; còn một bát một thìa trên bàn')
S('S11-07', {'You': N(T='hạ mái xuống')}, vat='mái Theo đóng dần; ' + G(6))

# ---------- S12-S14: nửa đêm ----------
C('S12', 'T5 00:00', {
    'You': N('nằm trên giường, chăn tới ngực', '', '', YP, SC),
    'Thư ký': N('trên vành, mái đóng')}, 'đĩa trên bàn, mọi mái nhà đóng; đèn bàn tắt; ' + G(6))
S('S12-02', {'You': N('ngồi bật dậy', 'nắm mép chăn', 'nắm mép chăn')})
S('S12-03', {'You': N('đi ba bước tới cửa', '', 'nắm cửa')})
S('S12-04', {'You': N('ngồi lại bàn', '', 'vặn công tắc đèn')}, vat='đèn bàn BẬT; đĩa đóng; ' + G(6))
S('S12-05', {'You': N('ngồi bàn, miệng sát đĩa', 'cuối shot bắt mép mái Dad', '')}, vat='đĩa quay rồi dừng; ' + G(6))

C('S13', 'T5 khoảng 00:05*', {
    'You': N('ngồi bàn học trên gác', 'giữ mái nhà mình', 'đặt trên bàn*', YP, SC),
    'Dad': N('QUA MÁI: ghế dời sang Nam, dưới đèn', 'trên đùi', 'trên đùi', 'nhà (sơ mi kẻ)', SC)},
  'bát đường giữa bàn, hộp thiếc cạnh tay Dad; mặt bàn trước Dad trống; ghế chân ngắn đẩy vào')
S('S13-02', {'Dad': N(T='chống mặt bàn', P='đẩy lưng ghế đối diện')}, vat='ghế chân ngắn ĐÃ kéo ra; bát đường giữa bàn, hộp thiếc')
S('S13-03', {'Dad': N(T='khuỷu trên bàn, tay đan', P='khuỷu trên bàn, tay đan')})

C('S14', 'T5 khoảng 00:10*', {
    'You': N('ngồi bàn học trên gác', 'giữ mái', 'đặt trên bàn', YP, SC),
    'Dad': N('QUA MÁI: ghế Nam, dưới đèn', 'trên bàn, tay đan', 'trên bàn, tay đan', 'nhà (sơ mi kẻ)', SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'ghế chân ngắn đã kéo ra; bát đường, hộp thiếc; đĩa; ' + G(6))
S('S14-01', {'Dad': N(T='đẩy bát đường ra mép', P='trên bàn')}, vat='ghế đã kéo ra; bát đường Ở MÉP bàn; hộp thiếc')
S('S14-02', {'Dad': N(T='trên bàn', P='nhấc, ngửa về phía ghế')})
S('S14-03', {'Dad': N(P='úp xuống bàn')})
S('S14-04', {'Dad': N(T='kéo hộp, bẻ bánh', P='bánh: đặt nửa trước ghế, giữ nửa kia')}, vat='nửa bánh trước ghế You; bát đường ở mép; hộp thiếc đã kéo lại')
S('S14-05', {'Dad': N('QUA MÁI: ghế Nam, chờ*', T='', P='nửa bánh'), 'You': N(T='giữ mái, cuối shot đặt xuống', P='đặt mặt bàn')})
S('S14-06', {'Thư ký': N('trên vành', P='kính lúp gọng rỗng')}, vat='đĩa; mái Dad mở; ' + G(7))

# ---------- S15: thứ Năm trưa, căng tin ----------
C('S15', 'T5 khoảng 12:00', {
    'Theo': N('ngồi đối diện You, bàn căng tin', 'bình giữ nhiệt', 'vặn nắp', TG, SC),
    'You': N('ngồi phía này', 'dưới bàn', 'dưới bàn', 'đồ đi học (nhà)', 'mắt díp')})
S('S15-02', {'You': N(T='sandwich', P='sandwich'), 'Theo': N(P='thìa trong bình*')})
S('S15-03', {'Theo': N(T='bình', P='thìa, dừng giữa không')})
S('S15-06', {'Theo': N(P='thìa, hạ dần cuối shot')})

# ---------- S16-S20: thứ Năm 16:00, bếp ----------
C('S16', 'T5 16:00', {
    'Theo': N('vào trước từ cửa sau, đứng nhìn đĩa', '', '', TK, SC),
    'Moxie': N('sau Theo', '', '', MY, 'mu tay TRÁI 4 vạch'),
    'You': N('sau Theo, cạnh Moxie', '', '', 'đồ đi học (nhà)', SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa trên bàn dưới đèn, mọi mái nhà đóng*; mái thư ký bật mở; ' + G(7))
S('S16-03', {'Moxie': N(T='giơ mu bàn tay', P='chỉ từng vạch')})
S('S16-05', {'Moxie': N(T='', P=''), 'You': N(T='xoè ngửa', P='xoè ngửa')})
S('S16-06', {'Theo': N('quay lại đối mặt You')})
S('S16-07', {'You': N(T='hạ tới hông', P='hạ tới hông')})
S('S16-08', {'You': N(T='', P='')})

C('S17', 'T5 khoảng 16:10*', {
    'Theo': N('kéo ghế Nam vào dưới đèn, ngồi', 'kéo ghế', 'kéo ghế', TK, SC),
    'Moxie': N('cạnh bàn', '', '', MY, 'mu tay TRÁI 4 vạch'),
    'You': N('đứng cạnh ghế Theo', '', '', 'đồ đi học (nhà)', SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa dưới đèn; mái thư ký mở; ' + G(7))
S('S17-02', {'Theo': N('ngồi ghế Nam, mặt ra sáng', '', ''), 'Moxie': N(T='giơ mu bàn tay', P='ngón trỏ giơ một')})
S('S17-03', {'Theo': N(T='kéo vành đĩa', P='kéo vành đĩa'), 'Moxie': N(T='', P='')}, vat='đĩa đã kéo về phía Theo; ' + G(7))
S('S17-04', {'Theo': N(T='giữ vành*', P='gõ cạnh chữ Say who')})
S('S17-05', {'Theo': N(T='trên đùi', P='trên đùi')})
S('S17-06', vat='đĩa QUAY chậm; mái thư ký mở; ' + G(7))
S('S17-07', {'Thư ký': N(T='hộp mực', P='đặt kính lúp xuống, chỉnh mực')})
S('S17-08', {'You': N(P='lơ lửng trên đĩa'), 'Thư ký': N(T='khoanh', P='khoanh')}, vat='đĩa quay; hộp mực, kính lúp trên bàn thư ký')

C('S18', 'T5 khoảng 16:15*', {
    'Theo': N('ngồi ghế Nam dưới đèn', '', '', TK, SC),
    'Moxie': N('cạnh bàn', '', '', MY, 'mu tay TRÁI 4 vạch'),
    'You': N('đứng cạnh bàn', '', '', 'đồ đi học (nhà)', SC),
    'Dad': N('vào từ cửa sau, cúi ở khung cửa', 'giỏ quần áo', 'giỏ quần áo', DN, SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa đang quay; mái thư ký mở; ' + G(7))
S('S18-02', {'Dad': N('đặt giỏ cạnh tủ, đứng thẳng', 'đặt giỏ', 'đặt giỏ')}, vat='giỏ quần áo trên sàn cạnh tủ; đĩa quay; ' + G(7))
S('S18-03', {'Dad': N('cạnh bàn, ghì đĩa', '', 'úp phẳng trên đĩa')})

C('S19', 'T5 khoảng 16:20*; từ S19-02 đèn kéo thấp', {
    'Theo': N('đứng dậy, lùi ra', '', '', TK, SC),
    'Dad': N('hạ người ngồi ghế Nam', '', 'giữ trên đĩa', DN, SC),
    'Moxie': N('cạnh bàn, trong bóng', '', '', MY, 'mu tay TRÁI 4 vạch'),
    'You': N('cạnh bàn', '', '', 'đồ đi học (nhà)', SC),
    'Thư ký': N('trên vành', d='che mắt xanh')}, 'đĩa (Dad giữ); giỏ quần áo trên sàn; ' + G(7))
S('S19-02', {'Dad': N('ngồi ghế Nam', 'kéo chao đèn xuống', 'giữ trên đĩa'), 'Theo': N('trong bóng')}, vat='đèn kéo thấp: chỉ Dad sáng; giỏ trên sàn; ' + G(7))
S('S19-03', {'Dad': N(T='', P='nhấc khỏi đĩa, bắt và giữ mái nhà Hollis')}, vat='đĩa dừng; mái nhà Hollis mở (tay phải Dad); ' + G(7))
S('S19-05', vat='mái nhà Hollis mở; ' + G(8))
S('S19-06', {'You': N('đứng trong bóng cạnh bàn', 'khuỷu tì mép bàn', 'khuỷu tì mép bàn')})

C('S20', 'T5 khoảng 16:40*, ánh chiều tắt dần', {
    'Dad': N('ngồi ghế Nam, đèn thấp', '', 'mái nhà Hollis', DN, SC),
    'You': N('trong bóng, khuỷu tì mép bàn', '', '', 'đồ đi học (nhà)', SC),
    'Theo': N('trong bóng', '', '', TK, SC),
    'Moxie': N('trong bóng', '', '', MY, 'mu tay TRÁI 4 vạch'),
    'Thư ký': N('trên vành, quay thẳng ra', '', 'kính lúp', None, 'che mắt xanh')}, 'đĩa; mái nhà Hollis mở; giỏ trên sàn; ' + G(8))
S('S20-03', {'Thư ký': N(T='con dấu (đóng bằng hai tay)', P='con dấu')})
S('S20-04', {'Thư ký': N('mái trên vành sập xuống', T='', P='')}, vat='mái thư ký đóng; giỏ trên sàn; ' + G(8))
S('S20-05', {'Dad': N('đặt mái nhà vào đĩa, đứng dậy (nghiêng đầu tránh đèn)', 'giỏ quần áo', 'đặt mái, rồi cầm giỏ')}, vat='đĩa đủ mái; đèn thấp; ' + G(8))
S('S20-06', {'Dad': N('ở khung cửa sau, cúi, nói rồi đi', 'giỏ quần áo', 'giỏ quần áo')})

# ---------- S21: thứ Năm chạng vạng ----------
C('S21', 'T5 khoảng 16:55*, chạng vạng', {
    'Theo': N('gần cửa sau', 'kéo khoá', 'kéo khoá', 'gi lê + áo khoác KÉO KHOÁ, mũ len', SC),
    'Moxie': N('cạnh bàn', '', '', MY, 'mu tay TRÁI 4 vạch'),
    'You': N('cạnh bàn', '', '', 'đồ đi học (nhà)', SC),
    }, 'đèn hiên bật; Dad đã ra khỏi bếp trước cảnh này*')
S('S21-02', {'Theo': None, 'Moxie': N('đứng trên bục sát cửa sổ bếp', 'vịn bậu', 'vịn bậu')}, vat='tuyết bắt đầu rơi ngoài cửa sổ')
S('S21-03', vat='sân trước: tuyết trên bậc, lối đi, chiếc bốt phải của Dad cạnh cửa; ngoài cổng khô')

# ---------- S22-S23: thứ Sáu sáng, sân trước ----------
C('S22', 'T6 khoảng 6:50*', {
    'Dad': N('xúc lối đi', 'xẻng', 'xẻng', 'đồ ấm; phải bốt, trái dép bông hồng như tập 3', SC),
    'You': N('trong nhà sau cửa*, ngoài khung', '', '', YD, SC)}, 'tuyết 30 mm trong sân; ngoài cổng khô')
S('S22-02', {'Bogdan': N('bên kia hàng rào', 'ngang eo xẻng', 'cán xẻng', 'áo choàng tắm, ủng', SC)})
S('S22-04', {'Bogdan': N('trèo qua rào, xúc đầu kia', 'vịn cọc, rồi xẻng', 'xẻng')})
S('S22-05', {'Mom': N('bước ra bậc thềm', 'đồng hồ tay (giơ xem)', 'hai đôi găng', 'áo fleece', SC)})
S('S22-06', {'You': N('ở bậc thềm, lệch trái máy'), 'Mom': N(T='')})
S('S22-07', {'You': N(T='đút túi áo', P='đút túi áo')})
S('S22-08', {'You': N(T='', P='nhận một đôi găng'), 'Mom': N(T='đôi còn lại', P='chìa một đôi')})

C('S23', 'T6 7:00', {
    'You': N('bậc thềm, lối đi', 'xẻng nhà (nhặt ở bậc)', 'xẻng nhà', YD, 'găng len'),
    'Theo': N('vào từ cổng', 'đẩy cổng', 'xẻng trên vai', 'ra đường, mũ len', SC),
    'Bogdan': N('đầu kia lối đi', 'xẻng', 'xẻng', 'áo choàng tắm, ủng', SC),
    'Mom': N('bậc thềm, ngoài khung', 'đôi găng còn lại', '', 'áo fleece', SC)}, 'tuyết trong sân; Dad đã vào nhà')
S('S23-02', {'Theo': N('cạnh You', 'nhận đôi găng', 'cắm xẻng', d='đeo găng dần'), 'Mom': N(T='', P='tay chìa găng từ mép khung*')}, vat='xẻng Theo cắm trong tuyết')
S('S23-03', {'You': N(T='xẻng', P='xẻng'), 'Theo': N('xúc cạnh You', 'xẻng', 'xẻng', d='đeo găng'), 'Mom': None}, vat='tuyết trong sân; vạch tuyết ở cổng')
S('S23-06', {'You': N(T='chồng trên đầu cán', P='chồng trên đầu cán')})
S('S23-07', {'Theo': N('đứng khựng', d='đeo găng; tuyết đắp dần trên mũ và cán')}, vat='xẻng Theo cắm trong tuyết')
S('S23-08', {'Theo': N(d='đeo găng; tuyết trên mũ')})
S('S23-09', {'You': N(T='tì trên cán', P='tì trên cán')})
S('S23-10', {'Theo': N('xúc sáu nhát', d='đeo găng; tuyết trên mũ giữ nguyên')}, vat='đống tuyết bên cạnh cao dần')
S('S23-11', {'You': N('nhích sang một bước chừa chỗ', 'xẻng', 'xẻng'), 'Kevin': N('ở cổng rồi bước vào chỗ trống', 'hót rác', 'hót rác', 'áo len + áo khoác*', SC)}, vat='đống tuyết; vạch tuyết ở cổng')

# ---------- S24-S26 ----------
C('S24', 'T6 tối', {
    'You': N('phòng bí mật, trước thùng gỗ', 'bưng đĩa', 'bưng đĩa; ấn mái', YN, SC),
    'Thư ký': N('trong mái đóng, qua ô cửa sổ')}, 'một bóng đèn; tấm phủ gấp cạnh thùng; ' + G(8))
S('S24-02', {'You': N(T='', P='')}, vat='đĩa trên thùng, mái thư ký đóng; ' + G(8))
S('S24-03', {'You': N(T='kéo tấm phủ', P='kéo tấm phủ')}, vat='tấm phủ trùm đĩa')

C('S25', 'T7 00:00', {
    'Dad': N('bếp: ghế Nam', '', 'nửa bánh', 'nhà (sơ mi kẻ)', SC),
    'You': N('trên gác*', '', '', YP, SC)}, 'đèn bếp hắt ra cầu thang; đĩa không còn ở bếp; thẻ 0122 dưới ghế (CHƯA được thấy)')
S('S25-02', {'You': N('ba bậc cuối cầu thang', '', 'vịn lan can')})
S('S25-03', {'You': N('vào tới mép khung bếp', P='')}, vat='ghế chân ngắn đã kéo ra, nửa bánh trước nó; không bát đường, hộp thiếc; thẻ 0122 CHƯA thấy')
S('S25-04', {'You': N('ngồi ghế Bắc dưới đèn', 'giữ mặt ghế', 'giữ mặt ghế'), 'Dad': N(P='đặt nửa bánh xuống bàn')}, vat='hai nửa bánh trên bàn; thẻ 0122 CHƯA thấy')
S('S25-05', {'Dad': N(T='dưới khung', P='dưới khung')})
S('S25-07', {'You': N(T='nắm mép mặt ghế', P='nắm mép mặt ghế')})
S('S25-10', {'You': N(T='', P='ngón trỏ đẩy một miếng lại'), 'Dad': N(P='ngón trỏ đẩy nửa bánh sang')}, vat='hai nửa bánh sát nhau giữa bàn')

C('S26', 'T7 khoảng 00:05*', {
    'You': N('ngồi ghế chân ngắn', '', 'với xuống dưới ghế', YP, SC),
    'Dad': N('ngồi ghế Nam', '', '', 'nhà (sơ mi kẻ)', SC)}, 'thẻ 0122 (lần đầu thấy); hai nửa bánh; tuyết rơi ngoài cửa sổ')
S('S26-02', {'You': N(P='thẻ 0122, giơ lên đèn')})
S('S26-03', {'You': N(P='ngón cái giữ mép thẻ')})
S('S26-04', {'You': N(P=''), 'Dad': N(P='ăn nửa phần bánh của mình')}, vat='thẻ cạnh tay You; tuyết rơi')

# ---------- tay, chân, vai phải thấy mà shot không khai rối ----------
T('S02-03', 'thiếu rối: TAY Theo cầm thẻ ở tiền cảnh')
T('S04-08', 'thiếu rối: TAY PHẢI You (thìa rơi), cả You tí hon')
T('S05-06', 'thiếu rối: NGÓN TAY TRÁI You ở mép khung')
T('S07-04', 'thiếu rối: TAY You và Moxie (chuyển mái)')
T('S08-10', 'thiếu rối: TAY Theo đặt bánh quy')
T('S09-02', 'thiếu rối: NGÓN CÁI You ở mép dưới')
T('S22-08', 'thiếu rối: BÀN TAY You nhận găng')
T('S23-02', 'thiếu rối: TAY Mom chìa găng')
T('S25-10', 'thiếu rối: NGÓN TAY You đẩy miếng bánh')
T('S25-03', 'soát: You vào tới mép khung (Bố ngẩng lên lúc đó)')

# cỡ trung, người đứng quanh bàn: chưa có toạ độ set, xem khi nháp
T('S17-01', 'soát: Moxie cạnh bàn có thể lọt khung')
T('S19-01', 'soát: You, Moxie trong bóng có thể lọt khung')
T('S20-05', 'soát: You, Theo, Moxie trong bóng có thể lọt khung')
T('S22-05', 'soát: Bố đang xúc tuyết có thể lọt nền sau Mẹ')

NGAY = dict(S01='thứ Tư, 4 giờ chiều', S02='thứ Tư, sáng', S03='thứ Tư, sau giờ học', S04='thứ Tư, 4 giờ chiều', S05='thứ Tư, chiều', S06='thứ Tư, chiều', S07='thứ Tư, chiều', S08='thứ Tư, chạng vạng',
            S09='thứ Tư, 9 giờ tối', S10='thứ Tư, tối', S11='thứ Tư, tối', S12='thứ Tư, nửa đêm', S13='thứ Tư, nửa đêm', S14='thứ Tư, nửa đêm', S15='thứ Năm, trưa', S16='thứ Năm, 4 giờ chiều', S17='thứ Năm, chiều',
            S18='thứ Năm, chiều', S19='thứ Năm, chiều', S20='thứ Năm, chiều tắt nắng', S21='thứ Năm, chạng vạng', S22='thứ Sáu, sáng', S23='thứ Sáu, 7 giờ sáng', S24='thứ Sáu, tối', S25='thứ Sáu, nửa đêm', S26='thứ Sáu, nửa đêm')
DAU = [
    '# Tập 5 "Look Back": ai đứng đâu, có vết gì, cầm gì',
    '',
    'Phòng Nội dung, 25/12/2026. Sinh bằng `python -X utf8 ep05/source/lien-mach.py`, cùng dạng bảng tập 4 của Phòng Hình ảnh. Muốn sửa thì sửa tệp mã rồi chạy lại.',
    'Tập 5 **chưa có toạ độ set**: cột chỗ đứng ghi bằng chữ. Dấu * là storyboard không ghi, Nội dung đề xuất. "QUA MÁI" là người đang ở nhà mình, thấy qua mái nhấc.',
    '',
    '## Chốt cho cả tập',
    '',
    '- Trong nhà Bố **đi tất**. Ngoài sân S22 Bố đi một bốt (phải), một dép bông hồng (trái).',
    '- S21-03: cạnh cửa chỉ có **chiếc bốt phải**. Lời đã đổi "boots" thành "boot" (Trợ lý duyệt 25/12).',
    '- Theo mặc **áo khoác mở khoá** ngoài gi lê: S01 đến S08 (kéo khoá ở S08-09), S16 đến S20 (kéo khoá ở S21-01).',
    '- Sau S02-01 Mẹ đứng cạnh bồn, ngoài khung. Sợi chỉ đỏ trong bếp không còn thấy sau S03.',
    '- S14-05: You đặt mái nhà Hollis xuống ở cuối shot, khung cho phép thì thấy bàn tay đặt.',
    '- S20: You, Theo, Moxie vẫn đứng trong bóng; soát mép khung S20-05.',
    '- Đĩa không bao giờ quay ngược; mái giống hệt nhau (bible, luật đĩa). Cả tập không ai lấm bồ hóng.',
    '',
    '## Trang phục theo ngày (đề nghị)',
    '',
    '| Từ shot | Bộ |',
    '|---|---|',
    '| S01-01 | thứ Tư chiều, y S04 |',
    '| S02-01 | thứ Tư sáng: You áo len vàng; Theo gi lê, mũ len, áo khoác treo cạnh cửa sau*; Mom đồ đi làm*; Dad sơ mi kẻ, đi tất |',
    '| S03-01 | thứ Tư chiều: You áo len vàng, tất lệch*; Moxie yếm; Theo gi lê, áo khoác mở, mũ len |',
    '| S09-01 | You pyjama, tất lệch (đến S14); Theo ở nhà mình: gi lê, đi tất, không mũ không áo khoác |',
    '| S15-01 | đồ đi học (You mắt díp) |',
    '| S16-01 | đồ đi học; Theo thêm áo khoác mở; Dad sơ mi kẻ, đi tất |',
    '| S22-01 | đồ ấm ra sân; Theo ra đường, mũ len; ông Bogdan áo choàng tắm, ủng |',
    '| S24-01 | You áo len vàng |',
    '| S25-01 | You pyjama; Dad sơ mi kẻ |',
]
xuat_visual('ep05', os.path.join(H, '..'), DAU, NGAY, may_ngoai=('S21-03',), dat_lai_nac=('S01',), khong_nac=('S02', 'S03', 'S15', 'S21', 'S22', 'S23', 'S25', 'S26'))   # S21-03 máy ở hiên, không thấy người trong bếp
