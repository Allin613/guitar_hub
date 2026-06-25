import streamlit as st
import base64

def img_to_base64(path):
    try:
        with open(path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except:
        return None

st.set_page_config(page_title="Guitar Hub", layout="wide")

# ── 전역 CSS ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&display=swap');

* { font-family: 'Inter', sans-serif; }

.stApp { background-color: #FDFBF7; color: #3E2723; }

.stButton>button {
    background-color: #4A3319 !important;
    color: white !important;
    border-radius: 4px !important;
}


@keyframes float {
    0%   { transform: translateY(100vh) rotate(0deg); opacity: 1; }
    100% { transform: translateY(-100px) rotate(360deg); opacity: 0; }
}

.note {
    position: fixed;
    font-size: 48px;
    animation: float linear infinite;
    pointer-events: none;
    z-index: 999;
}



/* 사이드바 */
section[data-testid="stSidebar"] { background-color: #F5EFE6; }

/* 추천 곡 카드 */
.song-card {
    background-color: #FFFFFF;
    padding: 14px;
    border-radius: 16px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.03);
    border: 1px solid #F2EFE9;
    margin-bottom: 10px;
}
.song-card img { border-radius: 12px !important; }
.song-title  { font-size: 18px; font-weight: 700; color: #212121; margin-top: 12px; margin-bottom: 2px; }
.song-artist { font-size: 14px; color: #8E8E93; margin: 0; }

/* ── 코드 다이어그램 카드 ── */
.chord-card {
    background: #FFFFFF;
    border: 1px solid #EDE8DF;
    border-radius: 16px;
    padding: 20px 16px 16px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.04);
    text-align: center;
    transition: box-shadow .2s;
}
.chord-card:hover { box-shadow: 0 6px 20px rgba(74,51,25,0.10); }
.chord-name {
    font-size: 22px;
    font-weight: 800;
    color: #4A3319;
    margin-bottom: 4px;
}
.chord-full-name {
    font-size: 12px;
    color: #A1887F;
    margin-bottom: 14px;
    font-weight: 600;
    letter-spacing: .5px;
    text-transform: uppercase;
}
.finger-hint {
    font-size: 11px;
    color: #BCAAA4;
    margin-top: 10px;
    line-height: 1.6;
}

/* 검색 입력 */
input[type="text"] {
    border: 2px solid #E6CCB2 !important;
    border-radius: 8px !important;
    background: #FDFBF7 !important;
}

/* 태그 배지 */
.tag {
    display: inline-block;
    background: #F5EFE6;
    color: #6D4C41;
    border-radius: 20px;
    padding: 3px 10px;
    font-size: 11px;
    font-weight: 600;
    margin: 2px;
    cursor: pointer;
    border: 1px solid #E6D5C0;
}
.tag:hover { background: #4A3319; color: #FFF; }

/* 빈 결과 */
.empty-msg {
    text-align: center;
    padding: 60px 20px;
    color: #BCAAA4;
    font-size: 15px;
}
</style>

<div class="note" style="left:5%;  animation-duration:8s;  animation-delay:0s;">🎵</div>
<div class="note" style="left:20%; animation-duration:10s; animation-delay:2s;">🎶</div>
<div class="note" style="left:40%; animation-duration:7s;  animation-delay:1s;">🎵</div>
<div class="note" style="left:60%; animation-duration:9s;  animation-delay:3s;">🎶</div>
<div class="note" style="left:80%; animation-duration:11s; animation-delay:0.5s;">🎵</div>
<div class="note" style="left:90%; animation-duration:6s;  animation-delay:4s;">🎶</div>
""", unsafe_allow_html=True)


# ── 헤더 로고 ─────────────────────────────────────────────────────────────────
header_col1, _ = st.columns([1, 2])
with header_col1:
    st.markdown("""
    <h1 style="margin-top:0;font-weight:900;color:#4A3319;letter-spacing:-2px;">
        G<span style="font-size:70%;color:#D6C3A5;position:relative;top:2px;">u</span>it<span style="font-size:70%;color:#D6C3A5;position:relative;top:2px;">ar</span> Hub
    </h1>
    """, unsafe_allow_html=True)

# ── 사이드바 ──────────────────────────────────────────────────────────────────
st.sidebar.title("Guitar Hub 🎸")
menu = st.sidebar.radio("Menu", ["홈 🏠", "악보 검색 🎵", "코드 설명 ⭐", "코드 퀴즈 🎯"])

st.markdown("""<hr style="margin:4px 0 0 0;border:none;border-top:1px solid #E6CCB2;">""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
# 코드 데이터 (프렛보드 SVG 자동 생성)
# ════════════════════════════════════════════════════════════════════════════════

CHORDS = {
    # name : { full_name, frets(6현, 0=open, -1=mute, 1~=fret번호), fingers, barre }
    "C":  {"full": "C Major",      "frets": [-1,3,2,0,1,0], "fingers": ["×","3","2","○","1","○"], "barre": None},
    "D":  {"full": "D Major",      "frets": [-1,-1,0,2,3,2], "fingers": ["×","×","○","1","3","2"], "barre": None},
    "E":  {"full": "E Major",      "frets": [0,2,2,1,0,0],  "fingers": ["○","3","2","1","○","○"], "barre": None},
    "F":  {"full": "F Major",      "frets": [1,1,2,3,3,1],  "fingers": ["1","1","2","3","4","1"], "barre": 1},
    "G":  {"full": "G Major",      "frets": [3,2,0,0,0,3],  "fingers": ["2","1","○","○","○","3"], "barre": None},
    "A":  {"full": "A Major",      "frets": [-1,0,2,2,2,0], "fingers": ["×","○","1","2","3","○"], "barre": None},
    "B":  {"full": "B Major",      "frets": [-1,2,4,4,4,2], "fingers": ["×","1","2","3","4","1"], "barre": 2},
    "Am": {"full": "A minor",      "frets": [-1,0,2,2,1,0], "fingers": ["×","○","3","2","1","○"], "barre": None},
    "Em": {"full": "E minor",      "frets": [0,2,2,0,0,0],  "fingers": ["○","2","1","○","○","○"], "barre": None},
    "Dm": {"full": "D minor",      "frets": [-1,-1,0,2,3,1], "fingers": ["×","×","○","2","3","1"], "barre": None},
    "Bm": {"full": "B minor",      "frets": [-1,2,4,4,3,2], "fingers": ["×","1","3","4","2","1"], "barre": 2},
    "Fm": {"full": "F minor",      "frets": [1,1,3,3,2,1],  "fingers": ["1","1","3","4","2","1"], "barre": 1},
    "A7": {"full": "A Dominant 7", "frets": [-1,0,2,0,2,0], "fingers": ["×","○","2","○","3","○"], "barre": None},
    "D7": {"full": "D Dominant 7", "frets": [-1,-1,0,2,1,2], "fingers": ["×","×","○","2","1","3"], "barre": None},
    "E7": {"full": "E Dominant 7", "frets": [0,2,0,1,0,0],  "fingers": ["○","2","○","1","○","○"], "barre": None},
    "G7": {"full": "G Dominant 7", "frets": [3,2,0,0,0,1],  "fingers": ["3","2","○","○","○","1"], "barre": None},
    "C7": {"full": "C Dominant 7", "frets": [-1,3,2,3,1,0], "fingers": ["×","3","2","4","1","○"], "barre": None},
    "Cadd9": {"full": "C add9",    "frets": [-1,3,2,0,3,0], "fingers": ["×","3","2","○","4","○"], "barre": None},
    "Dsus2": {"full": "D sus2",    "frets": [-1,-1,0,2,3,0], "fingers": ["×","×","○","1","2","○"], "barre": None},
    "Esus4": {"full": "E sus4",    "frets": [0,2,2,2,0,0],  "fingers": ["○","2","3","1","○","○"], "barre": None},
}

# 현 번호 → 위치 (SVG 내 x 좌표, 6현=저음E / 1현=고음e)
STRING_X = [30, 66, 102, 138, 174, 210]   # 6→1 현
FRET_Y   = [40, 80, 120, 160, 200]         # 1~5 프렛 y

def chord_svg(chord_name: str) -> str:
    """프렛보드 SVG 생성 (240×250 px)"""
    data   = CHORDS[chord_name]
    frets  = data["frets"]          # 6현 → 1현
    barre  = data.get("barre")

    W, H   = 240, 250
    TOP    = 35     # 프렛보드 상단 여백 (open/mute 표시 공간)
    LEFT   = 30
    COL    = 36     # 현 간격
    ROW    = 40     # 프렛 간격

    # 최소 프렛(0, -1 제외) → 1번 프렛 위치 결정
    active = [f for f in frets if f > 0]
    min_fret = min(active) if active else 1
    # 1~5프렛 범위로 표시
    start_fret = max(1, min_fret - (0 if min_fret <= 3 else min_fret - 3))

    lines = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']

    # 배경
    lines.append(f'<rect width="{W}" height="{H}" fill="#FDFBF7" rx="12"/>')

    # 프렛 번호 라벨 (start_fret > 1 이면 표시)
    if start_fret > 1:
        lines.append(f'<text x="8" y="{TOP + ROW // 2 + 4}" font-size="11" fill="#A1887F" font-weight="600">{start_fret}fr</text>')

    # 너트 (start_fret == 1 이면 굵은 선)
    nut_stroke = "#3E2723" if start_fret == 1 else "#C4B49A"
    nut_w      = 4         if start_fret == 1 else 2
    lines.append(f'<line x1="{LEFT}" y1="{TOP}" x2="{LEFT + COL*5}" y2="{TOP}" stroke="{nut_stroke}" stroke-width="{nut_w}"/>')

    # 세로선 (6현)
    for i in range(6):
        x = LEFT + COL * i
        lines.append(f'<line x1="{x}" y1="{TOP}" x2="{x}" y2="{TOP + ROW*5}" stroke="#C4B49A" stroke-width="1.5"/>')

    # 가로선 (5프렛)
    for f in range(1, 6):
        y = TOP + ROW * f
        lines.append(f'<line x1="{LEFT}" y1="{y}" x2="{LEFT + COL*5}" y2="{y}" stroke="#C4B49A" stroke-width="1"/>')

    # 바레 코드 (해당 시)
    if barre is not None:
        fy = TOP + ROW * (barre - start_fret) + ROW // 2
        lines.append(f'<rect x="{LEFT - 10}" y="{fy - 10}" width="{COL*5 + 20}" height="20" rx="10" fill="#4A3319" opacity="0.85"/>')

    # 오픈/뮤트 + 점 표시
    for i, fret in enumerate(frets):
        x = LEFT + COL * i
        if fret == -1:   # 뮤트
            lines.append(f'<text x="{x}" y="{TOP - 10}" text-anchor="middle" font-size="14" fill="#D32F2F" font-weight="700">×</text>')
        elif fret == 0:  # 오픈
            lines.append(f'<circle cx="{x}" cy="{TOP - 14}" r="7" fill="none" stroke="#4A3319" stroke-width="2"/>')
        else:            # 누르는 프렛
            fy = TOP + ROW * (fret - start_fret) + ROW // 2
            # 바레 위에 이미 그려졌으면 작은 흰 점
            if barre is not None and fret == barre:
                lines.append(f'<circle cx="{x}" cy="{fy}" r="9" fill="#FFFFFF" opacity="0.25"/>')
            else:
                lines.append(f'<circle cx="{x}" cy="{fy}" r="10" fill="#4A3319"/>')

    lines.append('</svg>')
    return "\n".join(lines)

st.markdown("<br>", unsafe_allow_html=True)
# ════════════════════════════════════════════════════════════════════════════════
# 페이지: 홈
# ════════════════════════════════════════════════════════════════════════════════
if menu == "홈 🏠":
    st.markdown("""
<div style="
    background-image: url('https://images.unsplash.com/photo-1510915361894-db8b60106cb1?q=80&w=600');
    background-size: cover;
    background-position: center right;
    border-radius: 16px;
    padding: 80px 60px;
    margin-bottom: 30px;
">
    <h1 style="font-size:36px;font-weight:bold;color:#F5EFE6;line-height:1.3;">
        기타로 연결되는 모든 것,<br>Guitar Hub
    </h1>
    <p style="font-size:16px;color:#F5EFE6;line-height:1.6;margin-top:15px;">
        코드, 악보, 연주 영상을 한 곳에서 확인하고<br>
        매일 한 곡씩 즐거운 기타 라이프를 시작해 보세요.
    </p>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("#### 🎵 오늘의 추천 곡")

    songs = [
        {"title": "Drowning",  "artist": "WOODZ",  "img": "images/woodz.webp"},
        {"title": "Blackhole", "artist": "IVE",    "img": "images/ive.webp"},
        {"title": "RED RED",   "artist": "CORTIS", "img": "images/cor.webp"},
        {"title": "LEMONADE",  "artist": "aespa",  "img": "images/aespa.webp"},
        {"title": "LOVE ATTACK", "artist": "RESCENE",    "img": "images/love.webp"},
        {"title": "It's Me",   "artist": "ILLIT", "img": "images/it.webp"},
    ]
    cols = st.columns(6)
    for i, song in enumerate(songs):
        with cols[i]:
            b64 = img_to_base64(song["img"])
            if b64:
                st.markdown(f"""
                <div class="song-card">
                    <img src="data:image/webp;base64,{b64}"
                         style="width:100%;border-radius:12px;aspect-ratio:1/1;object-fit:cover;">
                    <p class="song-title">{song['title']}</p>
                    <p class="song-artist">{song['artist']}</p>
                </div>""", unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="song-card">
                    <div style="width:100%;aspect-ratio:1/1;background:#F5EFE6;border-radius:12px;
                                display:flex;align-items:center;justify-content:center;font-size:40px;">🎵</div>
                    <p class="song-title">{song['title']}</p>
                    <p class="song-artist">{song['artist']}</p>
                </div>""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════════
# 페이지: 악보 검색
# ════════════════════════════════════════════════════════════════════════════════
elif menu == "악보 검색 🎵":
    st.markdown("### 🎵 악보 검색")
    st.info("악보 검색 기능은 준비 중입니다. 곧 만나보세요! 🎸")


# ════════════════════════════════════════════════════════════════════════════════
# 페이지: 코드 설명
# ════════════════════════════════════════════════════════════════════════════════
elif menu == "코드 설명 ⭐":

    st.markdown("""
    <h2 style="color:#4A3319;font-weight:800;margin-bottom:2px;">🎸 기타 코드 사전</h2>
    <p style="color:#A1887F;font-size:14px;margin-top:0;">코드 이름을 검색하거나 아래 태그를 눌러 바로 확인하세요.</p>
    """, unsafe_allow_html=True)
    
    st.markdown(":red[✨ 클로드가 코드 이미지도 만들어줬어요^^]")

    # ── 검색창 ──
    query = st.text_input(
        label="코드 검색",
        placeholder="예: Am, G, C7, Bm ...",
        label_visibility="collapsed"
    ).strip()

    # ── 빠른 태그 ──
    QUICK_TAGS = ["C","D","E","F","G","A","B","Am","Em","Dm","Bm","A7","G7","C7"]
    tag_html = "".join(f'<span class="tag">{t}</span>' for t in QUICK_TAGS)
    st.markdown(f'<div style="margin:8px 0 18px;">{tag_html}</div>', unsafe_allow_html=True)
    # st.caption("💡 태그는 참고용 목록입니다. 위 검색창에 코드 이름을 직접 입력하세요.")

    # ── 필터링 ──
    if query:
        q_upper = query.upper()
        matched = {k: v for k, v in CHORDS.items()
                   if q_upper in k.upper() or q_upper in v["full"].upper()}
    else:
        matched = CHORDS   # 검색어 없으면 전체

    # ── 결과 표시 ──
    if not matched:
        st.markdown(f"""
        <div class="empty-msg">
            <div style="font-size:48px;margin-bottom:12px;">🔍</div>
            <b>"{query}"</b> 에 해당하는 코드를 찾지 못했어요.<br>
            <span style="font-size:13px;">다른 이름으로 검색해 보세요 (예: Am, G7, Cadd9)</span>
        </div>""", unsafe_allow_html=True)
    else:
        # 한 행에 4개씩 출력
        keys = list(matched.keys())
        for row_start in range(0, len(keys), 4):
            cols = st.columns(4)
            for col_idx, chord_name in enumerate(keys[row_start:row_start+4]):
                info = CHORDS[chord_name]
                with cols[col_idx]:
                    svg = chord_svg(chord_name)
                    svg_b64 = base64.b64encode(svg.encode()).decode()
                    finger_text = "  ".join(info["fingers"])
                    st.markdown(f"""
                    <div class="chord-card">
                        <div class="chord-name">{chord_name}</div>
                        <div class="chord-full-name">{info['full']}</div>
                        <img src="data:image/svg+xml;base64,{svg_b64}"
                             style="width:100%;max-width:200px;display:block;margin:0 auto;">
                        <div class="finger-hint">
                            {'바레 코드 · ' if info.get('barre') else ''}{finger_text}
                        </div>
                    </div>
                    <br>
                    """, unsafe_allow_html=True)

elif menu == "코드 퀴즈 🎯":
    import random

    st.markdown("""
    <h2 style="color:#4A3319;font-weight:800;margin-bottom:2px;">🎯 코드 퀴즈</h2>
    <p style="color:#A1887F;font-size:14px;margin-top:0;">코드 이름을 보고 올바른 프렛보드를 골라보세요!</p>
    """, unsafe_allow_html=True)

    if "quiz_answer"   not in st.session_state: st.session_state.quiz_answer   = None
    if "quiz_choices"  not in st.session_state: st.session_state.quiz_choices  = []
    if "quiz_selected" not in st.session_state: st.session_state.quiz_selected = None
    if "quiz_score"    not in st.session_state: st.session_state.quiz_score    = 0
    if "quiz_total"    not in st.session_state: st.session_state.quiz_total    = 0

    chord_keys = list(CHORDS.keys())

    def new_quiz():
        answer = random.choice(chord_keys)
        wrongs = random.sample([k for k in chord_keys if k != answer], 3)
        choices = wrongs + [answer]
        random.shuffle(choices)
        st.session_state.quiz_answer   = answer
        st.session_state.quiz_choices  = choices
        st.session_state.quiz_selected = None

    if not st.session_state.quiz_answer:
        new_quiz()

    score_col, _, btn_col = st.columns([1, 3, 1])
    with score_col:
        st.markdown(f"""
        <div style="background:#F5EFE6;border-radius:12px;padding:10px 20px;text-align:center;">
            <div style="font-size:12px;color:#A1887F;font-weight:600;">점수</div>
            <div style="font-size:24px;font-weight:800;color:#4A3319;">
                {st.session_state.quiz_score} / {st.session_state.quiz_total}
            </div>
        </div>
        """, unsafe_allow_html=True)
    with btn_col:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔀 새 문제"):
            new_quiz()
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    answer = st.session_state.quiz_answer
    st.markdown(f"""
    <div style="text-align:center;margin-bottom:24px;">
        <div style="font-size:14px;color:#A1887F;font-weight:600;margin-bottom:6px;">이 코드의 프렛보드는?</div>
        <div style="font-size:52px;font-weight:900;color:#4A3319;">{answer}</div>
        <div style="font-size:14px;color:#BCAAA4;">{CHORDS[answer]['full']}</div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(4)
    for i, chord in enumerate(st.session_state.quiz_choices):
        with cols[i]:
            svg = chord_svg(chord)
            svg_b64 = base64.b64encode(svg.encode()).decode()

            selected = st.session_state.quiz_selected
            if selected is None:
                border, bg = "2px solid #EDE8DF", "#FFFFFF"
            elif chord == answer:
                border, bg = "2px solid #4CAF50", "#F1F8E9"
            elif chord == selected:
                border, bg = "2px solid #E53935", "#FFF3F3"
            else:
                border, bg = "2px solid #EDE8DF", "#FFFFFF"

            st.markdown(f"""
            <div style="background:{bg};border:{border};border-radius:16px;
                        padding:16px;text-align:center;">
                <img src="data:image/svg+xml;base64,{svg_b64}"
                     style="width:100%;max-width:180px;display:block;margin:0 auto;">
            </div>
            """, unsafe_allow_html=True)

            if selected is None:
                if st.button("선택", key=f"choice_{i}"):
                    st.session_state.quiz_selected = chord
                    st.session_state.quiz_total   += 1
                    if chord == answer:
                        st.session_state.quiz_score += 1
                    st.rerun()

    if st.session_state.quiz_selected is not None:
        if st.session_state.quiz_selected == answer:
            st.success(f"🎉 정답! {answer} ({CHORDS[answer]['full']}) 맞았어요!")
        else:
            st.error(f"❌ 오답! 정답은 {answer} ({CHORDS[answer]['full']}) 였어요.")

        col1, col2, col3 = st.columns([1,1,1])
        with col2:
            if st.button("➡️ 다음 문제", use_container_width=True):
                new_quiz()
                st.rerun()