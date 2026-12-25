# -*- coding: utf-8 -*-
"""
PRE-SUBMIT: bộ lọc máy chạy trên script.md TRƯỚC khi nộp Vy. Tổng quát, không gắn riêng video nào.
Mọi thứ riêng của một video nằm trong file config JSON (xem productions/<slug>/presubmit_config.json).

Chạy:  python -I .claude/skills/studio-viet-kich-ban/scripts/presubmit.py productions/<slug>/script.md productions/<slug>/presubmit_config.json
Thoát 1 nếu có LỖI (FAIL). CẢNH BÁO (WARN) và danh sách ứng viên là việc cho con mắt người đọc: không được bỏ qua, phải viết vào tu-qa.
Chỉ dùng thư viện chuẩn. Không điểm số headline: công cụ này không chấm "hấp dẫn".

Định dạng script.md mà công cụ hiểu:
  - mỗi cảnh bắt đầu bằng dòng "### S01 · ..." (mã cảnh là từ đầu tiên sau ###)
  - lời dẫn (VO) là các dòng bắt đầu bằng ">"; dòng ">" trống ngăn các đoạn
  - bảng liên tục: bảng markdown bắt đầu bằng "| Cảnh | Ngày | Giờ | Nơi | Mẹ | Mẹ thấy | Ai ở đó |"
"""
import re, os, sys, io, json
from datetime import datetime

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
if len(sys.argv) < 3:
    print(__doc__); sys.exit(2)
SCRIPT, CONFIG = sys.argv[1], sys.argv[2]
txt = open(SCRIPT, encoding="utf-8").read()
cfg = json.load(open(CONFIG, encoding="utf-8"))
WPM = cfg.get("wpm", 145)
FAILS, WARNS = [], []

def check(name, cond, detail=""):
    print(("OK    " if cond else "LỖI  ") + name + (" | " + detail if detail else ""))
    if not cond: FAILS.append(name)

def warn(name, items):
    if items:
        WARNS.append(name)
        print("CẢNH BÁO %s: %d" % (name, len(items)))
        for x in items: print("        ->", x[:200])
    else:
        print("OK    %s: 0" % name)

# ---------- phân tích file ----------
parts = re.split(r"\n### ", txt)
scenes = []   # (id, head, paragraphs[list of str])
for sc in parts[1:]:
    head = sc.split("\n", 1)[0]
    sid = head.split()[0]
    paras, cur = [], []
    for l in sc.splitlines():
        if l.startswith(">"):
            c = l[1:].strip()
            if c: cur.append(c)
            elif cur: paras.append(" ".join(cur)); cur = []
    if cur: paras.append(" ".join(cur))
    scenes.append((sid, head, paras))
sid_idx = {s[0]: i for i, s in enumerate(scenes)}
vo_scene = [" ".join(p) for _, _, p in scenes]
vo_all = " ".join(vo_scene)
def scene_vo(sid): return vo_scene[sid_idx[sid]]
def narr_dial(t):
    return re.sub(r'"[^"]*"', " ", t), " ".join(re.findall(r'"([^"]*)"', t))
narr_all, dial_all = narr_dial(vo_all)
def ws(t): return len(t.split())                       # cách đếm của Vy: tách theo khoảng trắng
TOK = r"[A-Za-z0-9][A-Za-z0-9'’:.,-]*"
def wr(t): return len(re.findall(TOK, t))             # cách đếm regex cũ của Lan (ít hơn ~2,5%)
def sec(w): return w / WPM * 60
def mmss(s): return "%d:%02d" % (int(s // 60), round(s % 60) if round(s % 60) < 60 else 59)

print("== 0. File ==")
check("có ít nhất 8 cảnh và lời dẫn", len(scenes) >= 8 and ws(vo_all) > 500, "%d cảnh, %d từ" % (len(scenes), ws(vo_all)))

# ---------- 1. Độ dài, hook, mốc ----------
print("\n== 1. Độ dài, hook, mốc (đếm CẢ HAI cách; hạn mức tính theo cách Vy = tách khoảng trắng) ==")
tot_ws, tot_wr = ws(vo_all), wr(vo_all)
mx = cfg.get("max_total_minutes", 15.0)
check("Tổng <= %.1f phút" % mx, tot_ws <= mx * WPM, "Vy-cách %d từ = %s; regex-cách %d từ = %s" % (tot_ws, mmss(sec(tot_ws)), tot_wr, mmss(sec(tot_wr))))
cum = 0
line = []
for sid, head, paras in scenes:
    w = ws(" ".join(paras)); line.append("%s %s(+%d)" % (sid, mmss(sec(cum)), w)); cum += w
print("      mốc cảnh (bắt đầu, +từ):", " · ".join(line))
H = cfg.get("hook", {})
vo1 = " ".join(vo_all.split())
bridge = H.get("end_marker")
if bridge and bridge in vo1:
    hook_text = vo1[: vo1.index(bridge) + len(bridge)]
    # kết hook ở hết đoạn/câu chứa marker
    rest = vo1[len(hook_text):]
    m = re.match(r"[^.!?]*[.!?]", rest)
    if m: hook_text += m.group(0)
else:
    hook_text = vo_scene[0]
    if bridge: check("marker kết hook '%s' có trong VO" % bridge, False)
hw = ws(hook_text); hmax = int(H.get("max_seconds", 45) * WPM / 60)
check("Hook <= %ds (<= %d từ, đếm kiểu Vy)" % (H.get("max_seconds", 45), hmax), hw <= hmax, "%d từ = %.1fs (regex-cách %d)" % (hw, sec(hw), wr(hook_text)))
warn("Hook sát ngưỡng: ngân sách làm việc <= %d từ (mỗi câu thêm vào hook ~ +2 giây)" % H.get("budget_words", 100), [("%d từ" % hw)] if hw > H.get("budget_words", 100) else [])
first_sent = re.split(r"(?<=[.!?])\s+", hook_text)
# câu đầu = câu thứ hai nếu câu đầu chỉ là mốc ngày giờ
fs = first_sent[0]
if re.match(r"^\W*(?:\w+day,?\s*)?\d{1,2}:\d{2}\s*(?:a\.m\.|p\.m\.)?\.?$", fs.strip()) and len(first_sent) > 1:
    fs = first_sent[1]   # câu đầu chỉ là mốc ngày giờ: đo câu kế tiếp
check("Câu đầu <= %d từ" % H.get("first_sentence_max_words", 16), ws(fs) <= H.get("first_sentence_max_words", 16), "%d từ: %s" % (ws(fs), fs))
for op in H.get("forbid_openers", []):
    check("Hook không mở bằng '%s' (câu mở của mọi kênh what-if)" % op, not hook_text.lower().startswith(op.lower()))
for tok, lim in H.get("tokens_within_words", {}).items():
    first = " ".join(hook_text.split()[:lim])
    check("Hook: '%s' trong %d từ đầu (~%.0fs)" % (tok, lim, sec(lim)), re.search(tok, first, re.I) is not None)
check("Hook KHÔNG chứa bài giảng khoa học", not re.search(H.get("lecture_regex", r"\b(psychologists?|scientists?|researchers?|studies|study|experiment)\b"), hook_text, re.I))
for rx in H.get("forbid_in_hook", []):
    check("Hook KHÔNG chứa /%s/ (hook là tình huống, không phải lời đề nghị/giảng)" % rx, re.search(rx, hook_text, re.I) is None)
if H.get("must_have_regex"):
    for k, rx in H["must_have_regex"].items():
        check("Hook có: " + k, re.search(rx, hook_text, re.I) is not None)
print("      HOOK (cho con mắt người đọc, đọc to):\n        " + hook_text)
for ms in cfg.get("milestones", []):
    if ms["phrase"] in vo1:
        w = ws(vo1[: vo1.index(ms["phrase"]) + len(ms["phrase"])])
        t = sec(w)
        check("Mốc '%s' <= %s tuyệt đối" % (ms["name"], mmss(ms["max_seconds"])), t <= ms["max_seconds"], "%s (%d từ)" % (mmss(t), w))
    else:
        check("mốc '%s' có trong VO" % ms["name"], False)

# ---------- 2. Mẫu AI / aphorism / giảng ----------
print("\n== 2. Mẫu AI, aphorism, sáo (bộ lọc máy; mục WARN là việc của người đọc) ==")
BANNED = [
 ("famously", "chữ đệm (Vy v4)"), ("lowkey", "người lớn nhái teen: 1/5.492 comment"), ("left on read", "0/5.492 comment"),
 ("in the voice of", "văn mẫu (v3)"), ("the face of someone", "văn mẫu (v4)"), ("the way seven-year-olds", "khái quát (v3/v4)"),
 ("mutually assured", "aphorism (v2)"), ("delivered to the wrong address", "aphorism (v2)"), ("evenly matched", "bình luận viên (v3)"),
 ("fridge thinking", "so sánh AI quen (v3)"), ("being played", "giảng (v3)"), ("Scientists have looked into this", "câu chuyển giả hài (v2)"),
 ("delve", "AI"), ("tapestry", "AI"), ("testament", "AI"), ("In conclusion", "AI"), ("It's not just", "AI"), ("not only", "AI"),
 ("—", "gạch dài"), ("–", "gạch dài"), ("Here's the part you don't see", "phá ngôi hai"), ("which the machine finds", "câu bình không trả về đâu (v4)"),
] + [tuple(x) for x in cfg.get("extra_banned", [])]
for w, why in BANNED:
    check("không có '%s' (%s)" % (w, why), w.lower() not in vo_all.lower())
flat = re.sub(r"\s+", " ", vo_all)
PATS = {
 "not X, it's/but Y (một câu)": r"\b(?:not|isn't|wasn't|aren't|don't|doesn't|never)\b[^.!?\"]{0,70}[,;]\s*(?:it's|it is|that's|but|it was)\b",
 "It's/That's not X. It's/That's Y": r"\b(?:It's|That's|It isn't|That isn't) not [^.!?]*[.!?]\s*(?:It's|That's|It is)\b",
 "isn't/wasn't X. It's Y liền kề": r"\b(?:isn't|wasn't|aren't|doesn't)\b[^.!?]*[.!?]\s*(?:It's|That's|It was|It is)\b",
 "less A than B": r"\bless\b[^.!?]{0,40}\bthan\b",
 "It's X. It's Y. (hai câu liền bắt đầu It's/That's)": r"(?:It's|That's) [^.!?]*[.!?]\s*(?:It's|That's) ",
 "the X of someone/who": r"\bthe \w+ of (?:someone|somebody|a person) (?:who|about|sitting|trying)",
 "like someone who": r"\blike (?:someone|somebody|a person) (?:who|about|trying)",
 "somehow/quietly/a reminder (từ đệm AI)": r"\b(?:somehow|quietly|a reminder|reminds you that|in a way that)\b",
}
cand = []
for k, p in PATS.items():
    for m in re.finditer(p, flat): cand.append("[%s] %s" % (k, m.group(0)))
warn("mẫu 'không phải X mà là Y' và họ hàng (mỗi cái: tự hỏi 'một đứa 14 tuổi có kể vậy không?'; <=2 cái giữ được nếu có hành động)", cand)
if len(cand) > cfg.get("max_pattern_hits", 3): check("Số mẫu 'not X, it's Y' <= %d" % cfg.get("max_pattern_hits", 3), False, str(len(cand)))
# khái quát ở lời NGƯỜI KỂ (ứng viên aphorism)
gen = []
for sid, head, paras in scenes:
    for para in paras:
        n, _ = narr_dial(para)
        for s in re.split(r"(?<=[.!?])\s+", n):
            if re.search(r"\b(Nobody|nobody|Everybody|Everyone|everyone|no one|always|never|the only|the worst|most people|everything)\b", s):
                if len(s.split()) >= 4: gen.append("%s: %s" % (sid, s.strip()))
warn("câu khái quát/'ai cũng' trong lời NGƯỜI KỂ (ứng viên aphorism; sửa bằng chi tiết hoặc hành động)", gen)
ends = []
for sid, head, paras in scenes:
    n, _ = narr_dial(paras[-1])
    last = [x for x in re.split(r"(?<=[.!?])\s+", paras[-1].strip()) if x.strip()][-1]
    if len(last.split()) > cfg.get("max_scene_end_words", 14) and '"' not in last: ends.append("%s (%d từ): %s" % (sid, ws(last), last))
warn("câu KẾT CẢNH dài và không phải thoại/hành động (đổi chỗ đặt aphorism?)", ends)
# so sánh 'like a' trong lời kể
sim = [m.group(0) for m in re.finditer(r"\b(?:like|as if|the way) [^.!?\"]{3,60}", narr_all)]
warn("so sánh trong lời người kể (mỗi cái phải là chi tiết CỤ THỂ, hài; so sánh 'hơi thơ' thì bỏ)", sim)
# đoạn đầu tiên bị 'bài giảng'
SCI = re.compile(cfg.get("lecture_regex", r"\b(psychologists?|scientists?|researchers?|studies|study|experiment|percent|according to)\b"), re.I)
sci_paras = []
for sid, head, paras in scenes:
    for para in paras:
        if SCI.search(narr_dial(para)[0]): sci_paras.append((sid, para))
for sid, para in sci_paras:
    check("đoạn khoa học (%s) <= %d từ (khoa học chỉ rắc)" % (sid, cfg.get("max_science_words", 45)), ws(para) <= cfg.get("max_science_words", 45), "%d từ" % ws(para))
if len(sci_paras) > cfg.get("max_science_paras", 3): check("số đoạn khoa học <= %d" % cfg.get("max_science_paras", 3), False, str(len(sci_paras)))
# lời giảng: cụm 'to be fair/it turns out that/you see'
check("không có cụm giảng 'you see,' / 'it turns out that' liền khoa học", not re.search(r"\byou see,|\bit turns out that\b", vo_all))

# ---------- 3. Tiếng lóng ----------
print("\n== 3. Tiếng lóng: người kể sạch, lời nhân vật có ==")
SLANG = cfg.get("slang_words", ["lowkey","highkey","cooked","peak","aura","ahh","gng","bro","bruh","dude","lol","lmao","literally","damn","omg","nah","kinda","honestly","insane","vibe","slay","cringe","sus","deadass","tbh","wtf","ngl","no cap","left on read","bestie","rizz","skill issue"])
def hits(t):
    out = {}
    for w in SLANG:
        n = len(re.findall(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", t.lower()))
        if n: out[w] = n
    return out
hn, hd = hits(narr_all), hits(dial_all)
print("      lời NGƯỜI KỂ:", hn or "không có", "| lời NHÂN VẬT:", hd or "không có")
check("Người kể không có slang", not hn)
check("Lời nhân vật có >= %d chỗ slang (không phải văn học khô)" % cfg.get("min_dialogue_slang", 3), sum(hd.values()) >= cfg.get("min_dialogue_slang", 3), str(sum(hd.values())))
check("Slang nhân vật không nhồi (<= %d)" % cfg.get("max_dialogue_slang", 12), sum(hd.values()) <= cfg.get("max_dialogue_slang", 12))

# ---------- 4. Bảng liên tục + mốc giờ ----------
print("\n== 4. Bảng liên tục và mốc giờ trong lời dẫn ==")
SCH = cfg["schedule"]; DAYS = cfg["table_days"]; WD = cfg["weekdays_en"]
def hm(s): a, b = s.split(":"); return int(a) * 60 + int(b)
def state(day, m):
    win = SCH.get("overrides", {}).get(str(day), SCH["awake"])
    for lo, hi in win:
        if hm(lo) <= m < hm(hi): return "awake"
    if hm(win[0][1]) <= m < hm(win[-1][0]): return "asleep"
    return "out"
rows = []
tab_start = txt.find("| Cảnh | Ngày")
if tab_start < 0: check("có bảng liên tục", False)
else:
    for line in txt[tab_start:].splitlines()[2:]:
        if not line.startswith("|"): break
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 7: continue
        hh, mm = map(int, c[2].split(":"))
        rows.append(dict(id=c[0], day=DAYS[c[1]], dn=c[1], t=hh * 60 + mm, place=c[3], mom=c[4], seen=int(c[5]), who=c[6]))
check("bảng có >= 15 dòng", len(rows) >= 15, str(len(rows)))
for r in rows:
    exp = state(r["day"], r["t"])
    check("%s %s %02d:%02d: %s = %s (lịch)" % (r["id"], r["dn"], r["t"] // 60, r["t"] % 60, SCH["name"], r["mom"]), r["mom"] == exp, "lịch nói: " + exp)
    check("   %s thấy <= %d, và = 0 nếu không thức" % (SCH["name"], SCH.get("max_seen", 1)), r["seen"] <= SCH.get("max_seen", 1) and (r["mom"] == "awake" or r["seen"] == 0))
    check("   'you' có mặt hoặc nghe/kể lại", "you" in r["who"] or "kể lại" in r["who"] or "nghe" in r["who"])
excl = set(cfg.get("chronology_exclude_ids", []))
mainr = [r for r in rows if r["id"] not in excl]
seq = [r["day"] * 1440 + r["t"] for r in mainr]
check("chuỗi chính tăng dần theo thời gian", seq == sorted(seq))
table_set = {(r["day"], r["t"]) for r in rows}
cur = None; found = 0; miss = []
for sid, head, paras in scenes:
    v = " ".join(paras)
    for m in re.finditer(r"(?:(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),?\.?\s*(?=\d{1,2}:\d{2}))?(?:(tomorrow at |At )?(\d{1,2}):(\d{2})\s*(a\.m\.|p\.m\.)?)|[Mm]idnight", v):
        s_ = m.group(0)
        if s_.lower() == "midnight":
            md = cfg.get("midnight_row", {"day": 5, "t": 0}); found += 1
            if (md["day"], md["t"]) not in table_set: miss.append("%s: Midnight" % sid)
            cur = md["day"]; continue
        if m.group(1): cur = WD[m.group(1)]
        if m.group(3) is None: continue
        hh, mi = int(m.group(3)), int(m.group(4)); ap = m.group(5); day = cur
        if cur is None: miss.append("%s: %s (chưa có ngày)" % (sid, s_.strip())); continue
        if "tomorrow" in s_: day = cur + 1
        cands = [(hh % 12) * 60 + mi] if ap == "a.m." else [(hh % 12 + 12) * 60 + mi] if ap == "p.m." else [(hh % 12) * 60 + mi, (hh % 12 + 12) * 60 + mi]
        found += 1
        if not any((day, c) in table_set for c in cands): miss.append("%s: %s (ngày %s)" % (sid, s_.strip(), day))
check("mốc giờ tìm thấy trong lời dẫn: %d" % found, found >= 10)
check("MỌI mốc giờ trong VO có dòng trong bảng", not miss, "; ".join(miss))
for tw in cfg.get("time_words", []):
    check("'%s' khớp bảng (ngày %d, %02d:%02d)" % (tw["regex"], tw["day"], tw["t"] // 60, tw["t"] % 60), re.search(tw["regex"], vo_all) is not None and (tw["day"], tw["t"]) in table_set)
for cd in cfg.get("countdowns", []):
    a = datetime.strptime(cd["at"], "%Y-%m-%d %H:%M"); b = datetime.strptime(cd["deadline"], "%Y-%m-%d %H:%M")
    mins = (b - a).total_seconds() / 60
    ok_n = int(mins // 60) == cd["claims_hours"]
    ok_p = re.search(cd["phrase_regex"], scene_vo(cd["scene"]), re.I) is not None
    check("đếm ngược %s '%s': %d phút = %dh%02d, nói %d giờ" % (cd["scene"], cd["phrase_regex"], mins, mins // 60, mins % 60, cd["claims_hours"]), ok_n and ok_p, "datetime đã chạy")
# khoảng không nhắc đồng hồ
dl = re.compile(cfg.get("clock_regex", r"hours? (?:and \w+-?\w* minutes )?left|one hundred twenty hours"), re.I)
pos = [m.start() for m in dl.finditer(vo1)]
gaps = []
for a_, b_ in zip(pos, pos[1:]):
    gaps.append(sec(ws(vo1[a_:b_])))
if pos: gaps = [sec(ws(vo1[:pos[0]]))] + gaps + [sec(ws(vo1[pos[-1]:]))]
print("      các khoảng giữa hai lần nhắc đồng hồ (giây): %s" % [int(g) for g in gaps])
if pos:
    check("Không khoảng nào > %ds không nhắc đồng hồ" % cfg.get("max_clock_gap_seconds", 200), all(g <= cfg.get("max_clock_gap_seconds", 200) for g in gaps))
else:
    print("      (phim không có đồng hồ/hạn chót theo clock_regex: bỏ qua mục này; nếu truyện CÓ hạn chót thì đây là lỗi cấu trúc)")

# ---------- 5. 'VO nói ra chưa?' ----------
print("\n== 5. Thứ không nằm trong VO thì người xem không có: mọi luật/lý do phải ở VO ==")
for r in cfg.get("in_vo", []):
    scope = scene_vo(r["scene"]) if r.get("scene") else vo_all
    ok = re.search(r["regex"], scope) is not None
    check("VO có [%s]%s: %s" % (r["id"], (" ở " + r["scene"]) if r.get("scene") else "", r["why"]), ok)
for r in cfg.get("forbidden", []):
    check("VO KHÔNG có /%s/: %s" % (r["regex"], r["why"]), re.search(r["regex"], vo_all) is None)
for a_, b_, why in cfg.get("never_together", []):
    check("không cùng có /%s/ và /%s/: %s" % (a_, b_, why), not (re.search(a_, vo_all) and re.search(b_, vo_all)))

# ---------- 6. Tấn công luật ----------
print("\n== 6. Câu hỏi 'tấn công luật' bắt buộc: câu trả lời phải nằm trong VO (không chỉ trong bảng) ==")
for q in cfg.get("attack_questions", []):
    scope = " ".join(scene_vo(s) for s in q["scenes"]) if q.get("scenes") else vo_all
    check("Q: %s" % q["q"], re.search(q["answer_regex"], scope) is not None, "trả lời: " + q["answer"])

# ---------- 7. Lời đề nghị/doạ cùng nhân vật ----------
print("\n== 7. Kiểm chéo lời ĐỀ NGHỊ và lời DOẠ của cùng một nhân vật (người viết cả hai không thấy chúng cắn nhau) ==")
kw = re.compile("|".join(cfg.get("offer_threat_keywords", ["cousin", "forever", "tell Mom", "curb", "Return", "stay"])), re.I)
for sid, head, paras in scenes:
    for para in paras:
        for q in re.findall(r'"([^"]*)"', para):
            if kw.search(q): print("      [%s] \"%s\"" % (sid, q[:160]))
for r in cfg.get("cross_checks", []):
    ok = all(re.search(x["regex"], scene_vo(x["scene"])) for x in r["all"])
    check("chéo: " + r["name"], ok, r.get("note", ""))

# ---------- 8. Callback ----------
print("\n== 8. Callback: nguồn phải có trước, trả sau; và mọi 'You told me / you said' gọi đúng thứ đã xảy ra ==")
for cb in cfg.get("callbacks", []):
    a_ok = re.search(cb["src"], scene_vo(cb["src_scene"])) is not None
    b_ok = re.search(cb["dst"], scene_vo(cb["dst_scene"])) is not None
    check("callback %s -> %s: /%s/" % (cb["src_scene"], cb["dst_scene"], cb["src"][:40]), a_ok and b_ok and sid_idx[cb["src_scene"]] <= sid_idx[cb["dst_scene"]])
refs = []
for sid, head, paras in scenes:
    for s in re.split(r"(?<=[.!?])\s+", " ".join(paras)):
        if re.search(r"\b(You told me|you told me|I told you|You said|you said|She said|he said|She told|You promised)\b", s): refs.append("%s: %s" % (sid, s.strip()))
warn("câu gọi lại lời đã nói (mở cảnh nguồn và đối chiếu từng chữ)", refs)
# câu thoại lặp lại >= 3 từ (ứng viên callback)
quotes = re.findall(r'"([^"]{12,})"', vo_all)
seen = {}
for qq in quotes:
    k = re.sub(r"\W+", " ", qq.lower()).strip()
    seen[k] = seen.get(k, 0) + 1
rep = ["x%d: %s" % (n, k) for k, n in seen.items() if n >= 2]
print("      thoại lặp lại nguyên văn (ứng viên callback; kiểm đúng chỗ):", rep or "không")

# ---------- 9. Thang động cơ (mỗi nấc có dòng 'you tự giao') ----------
print("\n== 9. Thang động cơ: mỗi nấc có đúng một dòng VO nơi 'you' TỰ CHỌN (nếu không, người xem đọc thành 'nhân vật kia tham') ==")
last_i = -1
for rg in cfg.get("ladder", []):
    ok = re.search(rg["regex"], scene_vo(rg["scene"])) is not None
    i = sid_idx[rg["scene"]]
    check("nấc %s (%s): you tự giao '%s'" % (rg["rung"], rg["scene"], rg["gives"]), ok and i >= last_i)
    last_i = max(last_i, i)
if cfg.get("ladder"):
    ch_rungs = [r for r in cfg["ladder"] if r.get("kind", "choice") != "consequence"]
    check("Có >= %d nấc 'you tự chọn' (hệ quả kind=consequence không tính)" % cfg.get("min_rungs", 4), len(ch_rungs) >= cfg.get("min_rungs", 4))
    sc_ids = [r["scene"] for r in ch_rungs]
    check("các nấc nằm ở >= 4 cảnh khác nhau (leo thang thật)", len(set(sc_ids)) >= 4)
for od in cfg.get("order", []):
    ma, mb = re.search(od["before"], vo_all), re.search(od["after"], vo_all)
    check("thứ tự: /%s/ trước /%s/ (%s)" % (od["before"][:30], od["after"][:30], od["why"]), bool(ma and mb and ma.start() < mb.start()))
for rr in cfg.get("recurring_motifs", []):
    n = len(re.findall(rr["regex"], vo_all))
    check("motif '%s' lặp %d-%d lần" % (rr["name"], rr["min"], rr["max"]), rr["min"] <= n <= rr["max"], "đếm %d" % n)

# ---------- 10. Câu ngắn của người kể kẹp cạnh thoại (đọc thành lời nhân vật) ----------
print("\n== 10. Câu ngắn của người kể nằm sát một câu thoại không có động từ nói (TTS đọc thành lời nhân vật) ==")
SPEECH = re.compile(r"\b(say|says|said|ask|asks|asked|whisper|whispers|call|calls|tell|tells|reply|replies|answer|answers)\b", re.I)
amb = []
for sid, head, paras in scenes:
    for para in paras:
        sents = re.split(r"(?<=[.!?])\s+(?=[\"A-Z0-9])", re.sub(r"\b(Ms|Mr|Mrs|Dr)\.", r"\1", para))
        for i, s in enumerate(sents):
            if '"' in s or len(s.split()) > 5: continue
            nxt = sents[i + 1] if i + 1 < len(sents) else ""
            prv = sents[i - 1] if i > 0 else ""
            if (nxt.startswith('"') or prv.rstrip().endswith('"')) and not SPEECH.search(s):
                amb.append("%s: [%s] ... %s ... [%s]" % (sid, prv[-40:], s, nxt[:40]))
warn("câu ngắn của người kể kẹp cạnh thoại (thêm 'you say', hoặc dời ra đoạn riêng)", amb)

# =====================================================================================
# TẦNG Ý NGHĨA (thêm 19/12/2026 sau review v6 của Vy: v6 lọt đúng các lỗi tầng ý nghĩa mà bộ máy cũ không bắt)
# Cảnh báo trung thực: các mục 12 đến 18 chỉ kiểm cái Lan KHAI trong config hoặc suy ra được từ chữ.
# Chúng thu hẹp điểm mù chứ không xoá nó; bước 'cố vấn đọc lạnh' vẫn bắt buộc (xem mục 19).
# =====================================================================================
scene_off, _o = {}, 0
for (sid_, _h, _p), v_ in zip(scenes, vo_scene):
    scene_off[sid_] = _o; _o += len(" ".join(v_.split())) + 1
def gpos(sid, rx, flags=0):
    m = re.search(rx, " ".join(scene_vo(sid).split()), flags)
    return None if m is None else scene_off[sid] + m.start()
STOP = set("right your you're that this with from into they there then than when what where which while have has been were will would could should about their them just only also very some more most much like each both over under again still even never ever here".split())
def stems(t): return {w[:4].lower() for w in re.findall(r"[A-Za-z]{4,}", t) if w.lower() not in STOP}

# ---------- 12. BOOKEND: hook tình huống phải được phim quay lại ĐÚNG khung ----------
print("\n== 12. BOOKEND: hook là tình huống thì phim phải quay lại đúng khung (cùng giờ, cùng chỗ của 'you', cùng đồ vật) ==")
BK = cfg.get("bookend", {})
if rows and H.get("end_marker"):
    hrow = next((r for r in rows if r["id"] == BK.get("hook_row", "S01")), rows[0])
    def you_place(r):
        segs = [s.strip() for s in r["place"].split("/")]
        for s_ in segs:
            if re.search(r"\(\s*you\b", s_, re.I): return re.sub(r"\s*\(.*?\)", "", s_).strip().lower()
        return re.sub(r"\s*\(.*?\)", "", segs[0]).strip().lower()
    same_t = [r for r in rows if r["id"] != hrow["id"] and r["day"] == hrow["day"] and r["t"] == hrow["t"]]
    back = [r for r in same_t if you_place(r) == you_place(hrow)]
    check("12a. có dòng bảng CÙNG giờ (%s %02d:%02d) với hook và 'you' ở ĐÚNG chỗ hook (%s)" % (hrow["dn"], hrow["t"] // 60, hrow["t"] % 60, you_place(hrow)),
          bool(back), "cùng giờ nhưng khác chỗ: %s" % [(r["id"], r["place"]) for r in same_t] if (same_t and not back) else ("không có dòng nào cùng giờ" if not back else back[0]["id"]))
    if back:
        rs = re.match(r"S\d+", back[0]["id"]).group(0)
        rtxt = scene_vo(rs)
        htime = re.search(r"\d{1,2}:\d{2}", hook_text)
        if htime: check("12b. cảnh quay lại %s nhắc lại mốc giờ của hook '%s'" % (rs, htime.group(0)), htime.group(0) in rtxt)
        anchor = BK.get("anchor_regex", r"Right now|right now")
        hs = re.split(r"(?<=[.!?])\s+", hook_text)
        ai = next((i for i, s_ in enumerate(hs) if re.search(anchor, s_)), None)
        if ai is None: check("12c. hook có câu neo '%s' để lấy khung" % anchor, False)
        else:
            frame = " ".join(hs[ai: ai + 2])
            fst = stems(frame)
            tail = " ".join(rtxt.split()[-BK.get("tail_words", 80):])
            ov = fst & stems(tail)
            ratio = len(ov) / max(1, len(fst))
            check("12c. khung hook ('%s...') lặp lại trong %d từ CUỐI của %s: trùng %d/%d gốc từ >= %.0f%%" % (frame[:50], BK.get("tail_words", 80), rs, len(ov), len(fst), 100 * BK.get("min_overlap", 0.5)),
                  ratio >= BK.get("min_overlap", 0.5), "trùng: %s; thiếu: %s" % (sorted(ov), sorted(fst - ov)))
        for rx in BK.get("frame_regex", []):
            check("12d. đoạn cuối %s có /%s/ (đồ vật/vị trí của hook)" % (rs, rx), re.search(rx, " ".join(rtxt.split()[-BK.get("tail_words", 80):])) is not None)
else:
    print("      (không có bảng liên tục hoặc end_marker: bỏ qua; nếu hook là tình huống thì đây là lỗi cấu trúc)")

# ---------- 13. Token lặp >= 3 lần phải có định nghĩa ----------
print("\n== 13. Token (chữ hoa giữa câu) nhắc >= %d lần phải được ĐỊNH NGHĨA trong VO (hoặc khai known_tokens / intentional_mystery) ==" % cfg.get("token_min_mentions", 3))
KNOWN = set(cfg.get("known_tokens", [])); MYST = set(cfg.get("intentional_mystery", [])); DEFS = cfg.get("definitions", {})
WDS = {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"}
cnt = {}
for m in re.finditer(r"(?<=[a-z,;] )([A-Z][A-Za-z’'-]*)", vo1):
    t_ = re.sub(r"['’]s$", "", m.group(1))
    if t_ in WDS or t_ in KNOWN or re.match(r"^I($|['’])", t_) or len(t_) < 2: continue
    cnt[t_] = cnt.get(t_, 0) + 1
cand_tokens = {t_: n_ for t_, n_ in cnt.items() if n_ >= cfg.get("token_min_mentions", 3)}
print("      ứng viên (chữ hoa giữa câu, >= %d lần, chưa trong known_tokens):" % cfg.get("token_min_mentions", 3), cand_tokens or "không")
for t_ in sorted(set(cand_tokens) | set(DEFS)):
    ms_ = [m.start() for m in re.finditer(r"(?<![A-Za-z])" + re.escape(t_) + r"(?![A-Za-z’'])", vo1)]
    if t_ in MYST: print("OK    token '%s' khai là bí ẩn có chủ ý (%d lần)" % (t_, len(ms_))); continue
    if t_ not in DEFS:
        check("token '%s' (%d lần) có định nghĩa" % (t_, len(ms_)), False, "thêm vào config.definitions {regex} hoặc known_tokens hoặc intentional_mystery"); continue
    dm = re.search(DEFS[t_], vo1)
    third = ms_[min(2, len(ms_) - 1)] if ms_ else 0
    check("token '%s' (%d lần) được định nghĩa trước lần nhắc thứ 3: /%s/" % (t_, len(ms_), DEFS[t_][:40]), dm is not None and dm.start() <= third)

# ---------- 14. Lập luận của nhân vật không được mâu thuẫn luật khoá ----------
print("\n== 14. Lập luận từ chối/doạ của nhân vật: mỗi cái phải khai luật nó dựa vào, và không chứa mệnh đề trái luật ==")
for rt in cfg.get("rules_text", []): print("      LUẬT:", rt)
ARGS = cfg.get("arguments", [])
for a in ARGS:
    okp = re.search(a["regex"], scene_vo(a["scene"])) is not None
    bad = [rx for rx in a.get("forbid_regex", []) if re.search(rx, vo_all)]
    check("lập luận [%s] ở %s dựa trên: %s" % (a["id"], a["scene"], "; ".join(a.get("rules", ["(chưa khai luật!)"]))), okp and not bad and bool(a.get("rules")), ("mệnh đề trái luật: %s" % bad) if bad else "")
for rc in cfg.get("rule_conflicts", []):
    check("không mâu thuẫn %s: không có /%s/ (%s)" % (rc["rule"], rc["forbid"], rc["why"]), re.search(rc["forbid"], vo_all) is None)
trig = re.compile(r"(?:^|\s)(?:No|Nope)[,.!]|\bNah\b|\bI won't\b|\bI can't\b|\bI'll tell\b|\bI will tell\b|\bGo ahead\b|\bYou can't\b|\bNot happening\b|\bbecause\b|\bcan't\b|\bwon't\b")
unaud = []
for sid, head, paras in scenes:
    for para in paras:
        qs = re.findall(r'"([^"]+)"', para)
        joined = " ".join(qs)
        if len(joined.split()) >= 5 and trig.search(joined) and not any(re.search(a["regex"], para) for a in ARGS if a["scene"] == sid):
            unaud.append("%s: \"%s\"" % (sid, joined[:170]))
warn("lời từ chối/doạ/giải thích CHƯA khai trong 'arguments' (đối chiếu từng câu với luật khoá, rồi khai)", unaud)

# ---------- 15. Giả định chưa cắm ----------
print("\n== 15. Giả định chưa cắm: nhân vật hành động theo một THÓI QUEN/LUẬT tính cách chưa từng được nói ra ==")
for h in cfg.get("habits", []):
    pc, cl = gpos(h["plant_scene"], h["plant_regex"]), gpos(h["claim_scene"], h["claim_regex"])
    ok = pc is not None and cl is not None and pc < cl
    wl = h.get("max_plant_words")
    pm = re.search(h["plant_regex"], scene_vo(h["plant_scene"]))
    check("thói quen [%s]: cắm ở %s TRƯỚC khi dùng ở %s" % (h["id"], h["plant_scene"], h["claim_scene"]), ok)
    if wl and pm: check("   câu cắm [%s] <= %d từ" % (h["id"], wl), len(pm.group(0).split()) <= wl, "%d từ: %s" % (len(pm.group(0).split()), pm.group(0)))
CUE = re.compile(cfg.get("habit_cue_regex", r"\b(always|every time|each time|usually|whenever|first question|asks? (?:us|you|me|him|her|them) each|every (?:day|night|morning|week)|since (?:fourth|third|second|first) grade|has never|had never|never been)\b"), re.I)
unc = []
for sid, head, paras in scenes:
    for s_ in re.split(r"(?<=[.!?])\s+", " ".join(paras)):
        if CUE.search(s_) and not any(re.search(h["claim_regex"], s_) for h in cfg.get("habits", [])) and not any(re.search(x, s_) for x in cfg.get("habit_cue_ignore", [])):
            unc.append("%s: %s" % (sid, s_.strip()))
warn("câu có tín hiệu thói quen/luật tính cách mà chưa khai trong 'habits' (đã có cảnh cắm chưa? 'Mẹ từng làm vậy trước mắt người xem chưa?')", unc)

# ---------- 16. Trần từ mỗi cảnh + đơn điệu khuôn mở cảnh ----------
print("\n== 16. Trần từ mỗi cảnh và đơn điệu khuôn mở cảnh ==")
MSW = cfg.get("max_scene_words", 250)
sw = [(sid, ws(" ".join(p))) for sid, _, p in scenes]
print("      từ mỗi cảnh:", " · ".join("%s %d" % x for x in sw))
over = [("%s %d" % x) for x in sw if x[1] > MSW]
check("không cảnh nào > %d từ (>= ~2 phút liền một cảnh là khối; cắt hoặc tách cảnh)" % MSW, not over, ", ".join(over))
OPEN = re.compile(r"^\W*(?:(?:On|At|By) )?(?:(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b|\d{1,2}:\d{2}|Midnight\b|Noon\b)")
ops = []
for sid, head, paras in scenes:
    first = re.split(r"(?<=[.!?])\s+", paras[0])[0] if paras else ""
    ops.append((sid, bool(OPEN.match(first)), first[:50]))
nt = sum(1 for o in ops if o[1])
check("số cảnh mở bằng mốc 'thứ/giờ' <= %d trên %d cảnh (đơn điệu khuôn: Vy v6 đếm 11/11)" % (cfg.get("max_time_openers", 5), len(ops)), nt <= cfg.get("max_time_openers", 5), "%d: %s" % (nt, [o[0] for o in ops if o[1]]))
shp = {}
for sid, isn, first in ops:
    k = " ".join(re.sub(r"\d", "#", w) for w in first.split()[:2]); shp.setdefault(k, []).append(sid)
warn("cùng khuôn hai từ đầu ở >= 3 cảnh", ["'%s': %s" % (k, v) for k, v in shp.items() if len(v) >= 3])

# ---------- 17. Biến thể mẫu AI mới (rút từ Vy v6) ----------
print("\n== 17. Biến thể mẫu AI mới: 'It doesn't mean anything. It will.', 'Nobody is X. Nobody is Y.', chữ người lớn/kinh doanh trong lời kể ==")
nflat = re.sub(r"\s+", " ", narr_all)
kick = re.findall(r"\b(?:It|That|This) (?:doesn't|does not|isn't|won't|didn't|can't|wasn't)\b[^.!?]{0,50}[.!?]\s+(?:It|That|This) (?:will|does|is|did|would|can|was)[.!?]", flat)
check("17a. không có 'phủ định ngắn rồi It will.' (kicker điềm báo)", not kick, "; ".join(kick))
sents_all = []
for sid, head, paras in scenes:
    for para in paras:
        n_, _ = narr_dial(para)
        ss = [x.strip() for x in re.split(r"(?<=[.!?])\s+", n_) if len(x.split()) >= 2]
        sents_all += [(sid, x) for x in ss]
ana_abs, ana_soft = [], []
ABS = {"nobody", "no one", "nothing", "everyone", "everybody", "never", "always", "everything"}
for (s1, a1), (s2, a2) in zip(sents_all, sents_all[1:]):
    w1, w2 = a1.lower().split()[:2], a2.lower().split()[:2]
    if s1 == s2 and w1 == w2:
        (ana_abs if w1[0] in ABS else ana_soft).append("%s: %s | %s" % (s1, a1, a2))
check("17b. không có hai câu liền nhau của người kể bắt đầu bằng 'Nobody/Nothing/Everyone/Never/Always ...' giống nhau (đảo ngữ aphorism)", not ana_abs, "; ".join(ana_abs))
warn("17b'. hai câu liền nhau của người kể cùng hai từ đầu (đảo ngữ; ổn nếu là hành động, kiểm bằng mắt)", ana_soft)
pend = [x for sid, head, paras in scenes for x in [(sid, re.split(r"(?<=[.!?])\s+", narr_dial(p)[0].strip())[-1].strip()) for p in paras] if re.match(r"^(?:It|That|This|She|He|They) (?:will|does|did|is|would)\.$", x[1])]
warn("17c. câu cuối đoạn là kicker 2-3 chữ ('It will.', 'She does.')", ["%s: %s" % x for x in pend])
ADULT = cfg.get("adult_words", ["hostage", "leverage", "ransom", "collateral", "bargaining chip", "negotiat\\w*", "transaction", "liabilit\\w*", "optics", "paper trail", "plausible deniability", "dynamics?", "closure", "boundaries", "gaslight\\w*", "toxic", "trauma\\w*", "stakeholder", "narrative", "asset", "audit\\w*", "currency", "ledger", "arbitrage", "mutual\\w*"])
ADX = re.compile(r"\b(?:" + "|".join(ADULT) + r")\b", re.I)
an = sorted({m.group(0).lower() for m in ADX.finditer(narr_all)})
ad = sorted({m.group(0).lower() for m in ADX.finditer(dial_all)})
check("17d. lời NGƯỜI KỂ không có chữ người lớn/kinh doanh (hostage, leverage, ...)", not an, str(an))
warn("17d'. chữ người lớn/kinh doanh trong LỜI NHÂN VẬT (kiểm: một đứa 14 tuổi có nói vậy không?)", ad)
extra_ai = cfg.get("extra_ai_patterns", [])
for p_ in extra_ai: check("17e. không có /%s/ (%s)" % (p_["regex"], p_["why"]), re.search(p_["regex"], flat) is None)

# ---------- 18. Ladder đo leo thang THẬT ----------
print("\n== 18. Ladder đo leo thang thật: nấc sau có hệ quả LỚN HƠN nấc trước; nấc 'chọn' không phải lời kể lại; hệ quả khai riêng ==")
LAD = cfg.get("ladder", [])
lv_prev, cp_prev, dom_seen, lad_ok = 0, -1, set(), True
for rg in LAD:
    kind = rg.get("kind", "choice")
    gp = gpos(rg["scene"], rg["regex"])
    mt = re.search(rg["regex"], scene_vo(rg["scene"]))
    if kind == "choice":
        sent = ""
        if mt:
            for s_ in re.split(r"(?<=[.!?\"])\s+", scene_vo(rg["scene"])):
                if mt.group(0)[:25] in s_: sent = s_; break
        recap = re.search(r"\byou (?:picked|handed|gave|chose|let|decided|agreed|had)\b", mt.group(0) if mt else "", re.I) and '"' not in (mt.group(0) if mt else "")
        check("18a. nấc %s là lựa chọn ĐANG xảy ra của 'you' (không phải lời kể lại quá khứ)" % rg["rung"], mt is not None and not recap, mt.group(0)[:80] if mt else "không khớp")
        if "stake" not in rg: print("CẢNH BÁO: nấc %s chưa khai stake/cost_regex (leo thang chưa được đo)" % rg["rung"]); continue
        st = rg["stake"]
        check("18b. nấc %s stake %d > stake nấc trước (%d)" % (rg["rung"], st, lv_prev), st > lv_prev); lv_prev = max(lv_prev, st)
        cp = gpos(rg["cost_scene"], rg["cost_regex"])
        check("18c. nấc %s: hệ quả /%s/ có trong %s và nằm SAU dòng giao" % (rg["rung"], rg["cost_regex"][:40], rg["cost_scene"]), cp is not None and gp is not None and cp > gp)
        if cp is not None:
            check("18d. nấc %s: hệ quả nằm SAU hệ quả nấc trước" % rg["rung"], cp > cp_prev); cp_prev = max(cp_prev, cp)
        dm_ = rg.get("domain")
        check("18e. nấc %s: mảng đời '%s' chưa bị nấc nào khác dùng (mỗi nấc mất một mảng MỚI)" % (rg["rung"], dm_), dm_ is not None and dm_ not in dom_seen); dom_seen.add(dm_)
    else:
        cb = next((x for x in LAD if x["rung"] == rg.get("caused_by")), None)
        cpos = gpos(cb["scene"], cb["regex"]) if cb else None
        check("18f. hệ quả '%s' (%s) do nấc %s gây ra, nằm SAU dòng giao đó" % (rg.get("gives", "?"), rg["scene"], rg.get("caused_by")), gp is not None and cpos is not None and gp > cpos)
if not LAD: print("      (không khai ladder)")

# ---------- 20. D15: mỗi lời DOẠ / ĐỀ NGHỊ phải nói HỆ QUẢ ngay trong VO (Vy v7 mục 2c) ----------
print("\n== 20. Lời doạ/đề nghị phải nói hệ quả trong VO (v7 bỏ 'Mom has to pick' nên lời doạ mất răng) ==")
CQ = cfg.get("consequences", [])
for c_ in CQ:
    sv = " ".join(scene_vo(c_["scene"]).split())
    mt, mc = re.search(c_["threat_regex"], sv), re.search(c_["consequence_regex"], sv)
    check("20. [%s] %s có lời doạ/đề nghị VÀ câu hệ quả trong cùng cảnh" % (c_["id"], c_["scene"]), bool(mt and mc), "doạ: %s | hệ quả: %s" % (bool(mt), bool(mc)))
undeclared = []
for sid, head, paras in scenes:
    for para in paras:
        for q in re.findall(r'"([^"]*)"', para):
            if kw.search(q) and not any(re.search(c_["threat_regex"], q) for c_ in CQ):
                undeclared.append("%s: \"%s\"" % (sid, q[:120]))
warn("20. lời trong ngoặc có từ doạ/đề nghị mà CHƯA khai trong 'consequences' (nó nói mất gì? vì sao người nghe tin?)", undeclared)

# ---------- 21. Luật làm cơ sở lập luận phải trích NGUYÊN VĂN, và có mặt trong script ----------
print("\n== 21. Lập luận phải trích nguyên văn luật (D12 v7 gán 'Mẹ chỉ nhận một người' cho T3 mà T3 không nói vậy) ==")
for a in ARGS:
    qs_ = a.get("rule_quotes", [])
    check("21. [%s] có trích nguyên văn luật (rule_quotes)" % a["id"], bool(qs_))
    for q in qs_:
        check("   trích có trong script.md: \"%s\"" % q[:70], q in txt)

# ---------- 22. Khoảng cắm -> dùng > 3 phút phải có lần nhắc lại ----------
print("\n== 22. Khoảng cách cắm -> dùng thói quen/luật (> 180 giây thì phải nhắc lại ở giữa) ==")
full_ = " ".join(" ".join(v_.split()) for v_ in vo_scene)
for h in cfg.get("habits", []):
    pc, cl = gpos(h["plant_scene"], h["plant_regex"]), gpos(h["claim_scene"], h["claim_regex"])
    if pc is None or cl is None or cl < pc: continue
    gap = sec(len(full_[pc:cl].split()))
    rem = h.get("reminder_regex")
    rp = None
    if rem:
        for m_ in re.finditer(rem, full_):
            if pc < m_.start() < cl: rp = m_.start()
    ok22 = gap <= 180 or rp is not None or bool(h.get("restated_in_claim"))
    if gap > 180 and h.get("restated_in_claim") and rp is None: print("      (miễn: %s)" % h.get("restated_note", "câu dùng tự nhắc lại đủ nội dung"))
    check("22. [%s] cắm %s -> dùng %s: %ds%s" % (h["id"], h["plant_scene"], h["claim_scene"], gap, ("" if gap <= 180 else (", có nhắc lại giữa chừng" if rp else ", THIẾU 'reminder_regex' giữa chừng"))), ok22)

# ---------- 23. >= 3 cảnh LIÊN TIẾP cùng khuôn mở cảnh ----------
print("\n== 23. Cấm >= 3 cảnh liên tiếp cùng khuôn mở cảnh (Vy v7: S04-S05-S06 cùng 'Thứ, giờ.') ==")
def _shape(first):
    if OPEN.match(first): return "TIME"
    return " ".join(first.lower().split()[:2])
shapes = [(sid, _shape(re.split(r"(?<=[.!?])\s+", paras[0])[0] if paras else "")) for sid, _h, paras in scenes]
runs = []; i_ = 0
while i_ < len(shapes):
    j_ = i_
    while j_ + 1 < len(shapes) and shapes[j_ + 1][1] == shapes[i_][1]: j_ += 1
    if j_ - i_ + 1 >= 3: runs.append("%s..%s ('%s')" % (shapes[i_][0], shapes[j_][0], shapes[i_][1]))
    i_ = j_ + 1
check("23. không có chuỗi >= 3 cảnh liền cùng khuôn mở", not runs, "; ".join(runs))

# ---------- 24. Đồng bộ hạ nguồn (CHỈ CẢNH BÁO): storyboard.md / shots.json còn dùng số cảnh cũ? ----------
print("\n== 24. Đồng bộ storyboard.md / shots.json với số cảnh của script (chỉ cảnh báo) ==")
_d = os.path.dirname(os.path.abspath(SCRIPT)); _ids = [s_[0] for s_ in scenes]
_sb, _sj = os.path.join(_d, "storyboard.md"), os.path.join(_d, "shots.json")
_issues = []
if os.path.exists(_sb):
    sb_ids = re.findall(r"^### (S\d+)\b", open(_sb, encoding="utf-8").read(), re.M)
    if sorted(set(sb_ids)) != sorted(set(_ids)): _issues.append("storyboard.md: %d mã cảnh, script %d (lệch: %s)" % (len(set(sb_ids)), len(set(_ids)), sorted(set(sb_ids) ^ set(_ids))[:8]))
if os.path.exists(_sj):
    try:
        sj_ids = {s_.get("scene") for s_ in json.load(open(_sj, encoding="utf-8")).get("shots", [])}
        sj_ids = {re.match(r"S\d+", x_).group(0) for x_ in sj_ids if x_ and re.match(r"S\d+", x_)}
        if sj_ids != set(_ids): _issues.append("shots.json: %d cảnh, script %d (lệch: %s)" % (len(sj_ids), len(set(_ids)), sorted(sj_ids ^ set(_ids))[:8]))
    except Exception as e_: _issues.append("shots.json không đọc được: %s" % e_)
for _f in (_sb, _sj):
    if os.path.exists(_f) and os.path.getmtime(_f) < os.path.getmtime(SCRIPT): _issues.append("%s CŨ HƠN script.md (sửa script xong phải làm lại phần hạ nguồn)" % os.path.basename(_f))
_names = [n_ for n_ in cfg.get("known_tokens", []) if n_[:1].isupper() and n_.lower() not in ("start", "works", "ms", "mom")]
for _f in (_sb, _sj):
    if os.path.exists(_f) and _names:
        _tx = open(_f, encoding="utf-8").read()
        _miss = [n_ for n_ in _names if n_ in txt and n_ not in _tx]
        if _miss: _issues.append("%s không chứa tên nhân vật có trong script: %s (nội dung hạ nguồn có thể của bản khác)" % (os.path.basename(_f), _miss))
warn("24. storyboard/shots lệch script (Quân phải làm lại trước khi dựng)", _issues)

# ---------- 11. Bản đồ chấm lạnh theo 5 trục của Vy ----------
print("\n== 11. Chấm lạnh theo ĐÚNG 5 trục của Vy: công cụ chỉ đưa ứng viên dòng yếu; người viết điền tu-qa (KHÔNG có điểm headline) ==")
print("      HOOK: đọc hook ở mục 1 rồi tự hỏi: (a) có phải TÌNH HUỐNG đang xảy ra, không phải lời đề nghị/giảng? (b) cái giá trong 15 giây? (c) câu nào đọc to bị vấp?")
print("      GIỌNG: các ứng viên ở mục 2 + 3 (aphorism, so sánh, khái quát). Mỗi trục ghi ĐÚNG MỘT dòng yếu nhất kèm câu sửa.")
print("      CẤU TRÚC: các khoảng đồng hồ ở mục 4; cảnh dài nhất:", max(((sid, ws(' '.join(p))) for sid, _, p in scenes), key=lambda x: x[1]))
print("      NHÂN QUẢ & LUẬT: mục 5, 6, 7, 9 (và chạy lại các câu tấn công luật bằng tay: xem PRE-SUBMIT.md mục D).")
print("      DƯ VỊ: cảnh cuối trả các vòng hở nào? ->", "; ".join(cfg.get("closing_payoffs", [])))

print("\n== 19. GIỚI HẠN CỦA BỘ MÁY (điểm mù chung với người viết; đọc trước khi tin dòng 'LỖI = KHÔNG CÓ') ==")
for ln in [
    "Mục 12-18 chỉ kiểm cái người viết KHAI trong config (definitions, arguments, habits, stake) hoặc suy ra từ chữ. Một lập luận mâu thuẫn luật mà không ai khai thì máy không thấy.",
    "Máy không đo 'nghe có lọt không', 'có hay không', 'lý do có đủ nặng không'. Nó chỉ đo cùng khung, đã định nghĩa chưa, đã cắm chưa, quá dài chưa, khuôn trùng chưa, mẫu AI đã biết, nấc có số.",
    "Danh sách mẫu AI là danh sách đã gặp; biến thể kế tiếp vẫn lọt. stake/domain do người viết tự gán.",
    "BẮT BUỘC sau khi máy sạch: một lượt cố vấn đọc lạnh (không đọc ghi chú) theo PRE-SUBMIT mục E và H, rồi mới giao Vy.",
]: print("      -", ln)

print("\n== Kết quả ==")
print("LỖI:", FAILS if FAILS else "KHÔNG CÓ")
print("CẢNH BÁO còn phải duyệt bằng mắt:", WARNS if WARNS else "không")
sys.exit(1 if FAILS else 0)
