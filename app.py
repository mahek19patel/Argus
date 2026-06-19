"""
Argus — AI Video Intelligence
Clean, white, editorial-grade Streamlit UI.
"""

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Argus · Video Intelligence",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# CSS — Premium white editorial design
# ---------------------------------------------------------------------------
st.markdown("""
<style>
/* ── Fonts ──────────────────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --white:         #FFFFFF;
    --bg:            #FFFFFF;
    --bg-soft:       #F7F8FA;
    --bg-muted:      #F0F1F4;
    --ink:           #1A1A2E;
    --ink-secondary: #4A4A68;
    --ink-muted:     #8E8EA0;
    --ink-faint:     #B8B8CC;
    --border:        #E8E8F0;
    --border-strong: #D0D0DE;
    --accent-warm:   #E8834A;
    --accent-warm-bg:rgba(232,131,74,0.08);
    --success:       #16A34A;
    --radius:        10px;
    --radius-lg:     14px;
    --radius-xl:     18px;
    --shadow-sm:     0 1px 3px rgba(0,0,0,0.04), 0 1px 2px rgba(0,0,0,0.03);
    --shadow:        0 4px 16px rgba(0,0,0,0.06), 0 1px 3px rgba(0,0,0,0.04);
    --shadow-lg:     0 12px 40px rgba(0,0,0,0.08), 0 2px 8px rgba(0,0,0,0.04);
    --transition:    all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    font-family: 'DM Sans', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, system-ui, sans-serif !important;
    background: var(--bg) !important;
    color: var(--ink) !important;
    overflow-x: hidden;
}

.block-container {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    max-width: 1080px !important;
}

/* Hide all widget labels */
.stSelectbox > label,
.stTextInput > label,
.stFileUploader > label {
    display: none !important;
}

#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
[data-testid="stDecoration"] { display: none; }

/* ── Top nav ────────────────────────────────────────────────────────────── */
.topnav {
    padding: 0.9rem 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.topnav-logo {
    font-family: 'Plus Jakarta Sans', 'DM Sans', sans-serif;
    font-size: 1.55rem;
    font-weight: 800;
    color: var(--ink);
    letter-spacing: -0.02em;
}
.topnav-dot {
    width: 7px; height: 7px;
    background: var(--accent-warm);
    border-radius: 50%;
    display: inline-block;
    margin-left: 2px;
}
.topnav-tag {
    font-size: 0.65rem;
    font-weight: 600;
    color: var(--ink-muted);
    text-transform: uppercase;
    letter-spacing: 0.14em;
}

/* ── Buttons ────────────────────────────────────────────────────────────── */
.stButton > button,
.stFormSubmitButton > button {
    background: var(--ink) !important;
    color: var(--white) !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    padding: 0.7rem 1.5rem !important;
    letter-spacing: 0.01em;
    transition: var(--transition);
    box-shadow: var(--shadow-sm) !important;
}
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #2D2D4A !important;
    box-shadow: var(--shadow) !important;
    transform: translateY(-1px);
}
.stButton > button:active,
.stFormSubmitButton > button:active {
    transform: translateY(0);
}
.stButton > button:disabled,
.stFormSubmitButton > button:disabled {
    background: var(--border-strong) !important;
    color: var(--ink-muted) !important;
    box-shadow: none !important;
    transform: none !important;
    cursor: not-allowed;
}

/* ── Inputs ─────────────────────────────────────────────────────────────── */
.stTextInput > div > div > input,
.stTextArea textarea {
    background: var(--white) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--ink) !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
    padding: 0.65rem 0.9rem !important;
    transition: var(--transition);
}
.stTextInput > div > div > input:focus,
.stTextArea textarea:focus {
    border-color: var(--ink) !important;
    box-shadow: 0 0 0 3px rgba(26,26,46,0.08) !important;
}

/* ── Select box ─────────────────────────────────────────────────────────── */
.stSelectbox > div > div {
    border-radius: 8px !important;
    cursor: pointer !important;
}
.stSelectbox > div > div * {
    cursor: pointer !important;
}

/* ── Tabs ───────────────────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    background: transparent !important;
    border-bottom: 1.5px solid var(--border) !important;
    border-radius: 0 !important;
    padding: 0 !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 0 !important;
    color: var(--ink-muted) !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    padding: 10px 20px !important;
    border-bottom: 2px solid transparent !important;
    background: transparent !important;
    transition: var(--transition);
}
.stTabs [data-baseweb="tab"]:hover {
    color: var(--ink) !important;
}
.stTabs [aria-selected="true"] {
    color: var(--ink) !important;
    font-weight: 600 !important;
    border-bottom: 2px solid var(--ink) !important;
    background: transparent !important;
}
.stTabs [data-baseweb="tab-highlight"] { display: none !important; }
.stTabs [data-baseweb="tab-border"] { display: none !important; }
/* ── Chat bubbles ───────────────────────────────────────────────────────── */
.chat-wrap { display: flex; flex-direction: column; gap: 0.6rem; padding: 0.5rem 0 1rem; }

.chat-bubble-user {
    align-self: flex-end;
    max-width: 75%;
    background: var(--ink);
    color: #fff;
    border-radius: 18px 18px 4px 18px;
    padding: 0.75rem 1.1rem;
    font-size: 0.88rem;
    line-height: 1.55;
    box-shadow: 0 2px 8px rgba(26,26,46,0.18);
}
.chat-bubble-ai {
    align-self: flex-start;
    max-width: 80%;
    background: var(--white);
    color: var(--ink-secondary);
    border-radius: 4px 18px 18px 18px;
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent-warm);
    padding: 0.85rem 1.1rem;
    font-size: 0.88rem;
    line-height: 1.65;
    box-shadow: var(--shadow-sm);
}
.chat-bubble-ai strong { color: var(--ink); }
.chat-bubble-ai ol, .chat-bubble-ai ul { padding-left: 1.2rem; margin: 0.4rem 0; }
.chat-bubble-ai li { margin-bottom: 0.25rem; }
.chat-label {
    font-size: 0.62rem; font-weight: 600;
    letter-spacing: 0.1em; text-transform: uppercase;
    color: var(--ink-faint); margin-bottom: 3px;
}
.chat-label-user { text-align: right; }
.chat-label-ai   { text-align: left; }
.chat-row { display: flex; flex-direction: column; }
.chat-row-user { align-items: flex-end; }
.chat-row-ai   { align-items: flex-start; }

[data-testid="stChatInput"] > div {
    border: 1.5px solid var(--border) !important;
    border-radius: 12px !important;
    background: var(--white) !important;
    box-shadow: var(--shadow-sm) !important;
}
[data-testid="stChatInput"] > div:focus-within {
    border-color: var(--ink) !important;
    box-shadow: 0 0 0 3px rgba(26,26,46,0.07) !important;
}
[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: var(--ink) !important;
    font-size: 0.88rem !important;
}

/* ── Download button ────────────────────────────────────────────────────── */
.stDownloadButton > button {
    background: var(--white) !important;
    color: var(--ink) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
}
.stDownloadButton > button:hover {
    border-color: var(--ink) !important;
    background: var(--bg-soft) !important;
}

/* ── File uploader ──────────────────────────────────────────────────────── */
[data-testid="stFileUploader"] {
    border: 2px dashed var(--border) !important;
    border-radius: var(--radius-lg) !important;
    background: var(--bg-soft) !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: var(--ink-muted) !important;
}

/* ── Scrollbar ──────────────────────────────────────────────────────────── */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--border-strong); border-radius: 100px; }

/* ═══════════════════════════════════════════════════════════════════════════ */

/* Single viewport landing */
.landing-wrapper {
    min-height: calc(100vh - 60px);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 0 1rem;
}

.hero {
    text-align: center;
    padding: 0 0 1.2rem;
    margin-top: -4rem;
}
.hero-brand {
    font-family: 'Plus Jakarta Sans', 'DM Sans', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    color: var(--ink);
    letter-spacing: -0.03em;
    line-height: 1;
    margin-bottom: 0.5rem;
}
.hero-brand-dot { color: var(--accent-warm); }
.hero-sub {
    font-size: 1rem;
    font-weight: 400;
    color: var(--ink-muted);
    letter-spacing: 0.01em;
}

.input-section-title {
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--ink-muted);
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-bottom: 0.8rem;
}



.stat-bar {
    display: flex; gap: 1px;
    background: var(--border);
    border-radius: var(--radius-lg);
    overflow: hidden;
    margin-bottom: 1.5rem;
    box-shadow: var(--shadow-sm);
}
.stat-item {
    flex: 1; background: var(--white);
    padding: 1.2rem 1rem; text-align: center;
}
.stat-item:first-child { border-radius: var(--radius-lg) 0 0 var(--radius-lg); }
.stat-item:last-child { border-radius: 0 var(--radius-lg) var(--radius-lg) 0; }
.stat-number { font-size: 1.6rem; font-weight: 700; color: var(--ink); line-height: 1.2; }
.stat-desc {
    font-size: 0.68rem; font-weight: 500; color: var(--ink-muted);
    text-transform: uppercase; letter-spacing: 0.08em; margin-top: 4px;
}

.result-header {
    padding: 2rem 0 1rem;
    border-bottom: 1.5px solid var(--border);
    margin-bottom: 1.5rem;
}
.result-label {
    font-size: 0.68rem; font-weight: 600; color: var(--success);
    text-transform: uppercase; letter-spacing: 0.12em;
    margin-bottom: 0.5rem;
    display: flex; align-items: center; gap: 6px;
}
.result-label-dot {
    width: 6px; height: 6px;
    background: var(--success); border-radius: 50%;
}
.result-title {
    font-family: 'Newsreader', Georgia, serif;
    font-size: 1.9rem; font-weight: 700;
    color: var(--ink); letter-spacing: -0.02em;
    line-height: 1.25; margin: 0;
}

.sec-header {
    display: flex; align-items: center; gap: 12px;
    margin-bottom: 1rem; padding-bottom: 0.8rem;
    border-bottom: 1px solid var(--border);
}
.sec-icon {
    width: 34px; height: 34px;
    background: var(--bg-soft); border: 1px solid var(--border);
    border-radius: 9px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem; flex-shrink: 0;
}
.sec-title { font-size: 1rem; font-weight: 600; color: var(--ink); margin: 0; }
.sec-sub { font-size: 0.75rem; color: var(--ink-muted); margin: 0; }

.content-block {
    background: var(--bg-soft);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 1.5rem 1.75rem;
    font-size: 0.9rem; line-height: 1.75;
    color: var(--ink-secondary);
}

.transcript-block {
    background: var(--bg-soft);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 1.5rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem; line-height: 1.8;
    color: var(--ink-secondary);
    max-height: 450px; overflow-y: auto;
    white-space: pre-wrap; word-break: break-word;
}

.empty-chat { text-align: center; padding: 2.5rem 1rem; }
.empty-chat-icon { font-size: 2.5rem; margin-bottom: 0.8rem; opacity: 0.25; }
.empty-chat-title { font-size: 1rem; font-weight: 600; color: var(--ink); margin-bottom: 0.3rem; }
.empty-chat-text {
    font-size: 0.82rem; color: var(--ink-muted);
    max-width: 340px; margin: 0 auto; line-height: 1.5;
}

.pipe-step {
    display: flex; align-items: center; gap: 12px;
    padding: 0.7rem 1rem; border-radius: 8px; margin-bottom: 4px;
}
.pipe-step.active { background: var(--accent-warm-bg); }
.pipe-step.done { opacity: 0.55; }
.pipe-num {
    width: 26px; height: 26px; border-radius: 50%;
    background: var(--bg-muted);
    display: flex; align-items: center; justify-content: center;
    font-weight: 600; font-size: 0.72rem; color: var(--ink-muted); flex-shrink: 0;
}
.pipe-step.active .pipe-num { background: var(--accent-warm); color: white; }
.pipe-step.done .pipe-num { background: var(--success); color: white; }
.pipe-label { font-size: 0.82rem; font-weight: 500; color: var(--ink-secondary); }
.pipe-step.active .pipe-label { color: var(--ink); font-weight: 600; }


@keyframes fadeIn {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}
.fade-in { animation: fadeIn 0.4s ease-out forwards; }

/* ── Splash entrance animation ─────────────────────────────────────────── */
@keyframes splashIn {
    0%   { opacity: 0; transform: scale(0.7); filter: blur(6px); }
    50%  { opacity: 1; transform: scale(1.04); filter: blur(0); }
    100% { opacity: 1; transform: scale(1); filter: blur(0); }
}
@keyframes subtitleSlide {
    0%   { opacity: 0; transform: translateY(14px); }
    100% { opacity: 1; transform: translateY(0); }
}
.splash-brand {
    animation: splashIn 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}
.splash-sub {
    opacity: 0;
    animation: subtitleSlide 0.5s ease-out 0.6s forwards;
}

/* ── Mobile responsive ─────────────────────────────────────────────────── */
@media (max-width: 768px) {
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }
    .hero-brand {
        font-size: 2.2rem;
    }
    .hero-sub {
        font-size: 0.9rem;
    }
    .stat-bar {
        flex-direction: column;
        gap: 0;
    }
    .stat-item {
        border-radius: 0 !important;
    }
    .stat-item:first-child { border-radius: var(--radius-lg) var(--radius-lg) 0 0 !important; }
    .stat-item:last-child { border-radius: 0 0 var(--radius-lg) var(--radius-lg) !important; }
    .result-title {
        font-size: 1.4rem;
    }
    .topnav {
        padding: 0.7rem 0.5rem;
    }
    .topnav-logo {
        font-size: 1.3rem;
    }
    .content-block, .transcript-block {
        padding: 1rem 1.2rem;
    }
    .sec-header {
        gap: 8px;
    }
    .hero {
        margin-top: -2rem;
    }
}

@media (max-width: 480px) {
    .hero-brand {
        font-size: 1.8rem;
    }
    .hero-sub {
        font-size: 0.82rem;
    }
    .stat-number {
        font-size: 1.3rem;
    }
    .result-title {
        font-size: 1.2rem;
    }
    .hero {
        margin-top: -1rem;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------
defaults = {
    "pipeline_result": None,
    "processing": False,
    "chat_history": [],
    "current_step": 0,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def section_header(icon, title, subtitle=""):
    sub = f'<p class="sec-sub">{subtitle}</p>' if subtitle else ""
    st.markdown(f"""
    <div class="sec-header">
        <div class="sec-icon">{icon}</div>
        <div><p class="sec-title">{title}</p>{sub}</div>
    </div>""", unsafe_allow_html=True)


def render_pipeline(current, steps):
    for i, label in enumerate(steps):
        cls = "done" if i < current else ("active" if i == current else "")
        icon = "✓" if i < current else str(i + 1)
        st.markdown(f"""
        <div class="pipe-step {cls}">
            <div class="pipe-num">{icon}</div>
            <div class="pipe-label">{label}</div>
        </div>""", unsafe_allow_html=True)


def run_pipeline(source: str, language: str):
    """Run the full analysis pipeline with progress indicators."""
    from utils.audio_processor import process_input
    from core.transciber import transcribe_all
    from core.summarizer import summarize, generate_title
    from core.extractor import extract_action_items, extract_key_decisions, extract_questions
    from core.rag_engine import build_rag_chain

    progress = st.progress(0, text="Downloading and processing audio…")

    chunks = process_input(source)
    progress.progress(15, text="Transcribing audio…")

    transcript = transcribe_all(chunks, language)
    progress.progress(40, text="Generating title…")

    title_text = generate_title(transcript)
    progress.progress(55, text="Summarizing content…")

    summary_text = summarize(transcript)
    progress.progress(70, text="Extracting action items & decisions…")

    action_items = extract_action_items(transcript)
    decisions = extract_key_decisions(transcript)
    questions = extract_questions(transcript)
    progress.progress(85, text="Building knowledge base…")

    rag_chain = build_rag_chain(transcript)
    progress.progress(100, text="Done!")

    return {
        "title": title_text,
        "transcript": transcript,
        "summary": summary_text,
        "action_items": action_items,
        "key_decisions": decisions,
        "open_questions": questions,
        "rag_chain": rag_chain,
    }


def clean_llm_text(text: str) -> str:
    """Strip trailing LLM meta-commentary like 'Would you like any refinements...'"""
    if not text:
        return text
    filler_phrases = [
        "would you like", "let me know if", "feel free to", "i hope this",
        "please note", "if you need", "do you want", "shall i", "should i",
        "is there anything", "anything else", "i can also", "you may also",
        "note:", "disclaimer:",
    ]
    lines = text.strip().split("\n")
    while lines:
        last = lines[-1].strip().lower()
        if any(last.startswith(p) for p in filler_phrases) or last == "":
            lines.pop()
        else:
            break
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# MAIN CONTENT
# ---------------------------------------------------------------------------
result = st.session_state.pipeline_result

if result is None:
    st.markdown("<div style='height:10vh'></div>", unsafe_allow_html=True)

    _, col_center, _ = st.columns([1, 2, 1])
    with col_center:
        # Hero
        st.markdown("""
        <div style="text-align:center; padding-bottom:2rem;">
            <div class="hero-brand splash-brand">Argus<span class="hero-brand-dot">.</span></div>
            <div class="hero-sub splash-sub">Watch less. Know more.</div>
        </div>
        """, unsafe_allow_html=True)

        # Form
        with st.form("analysis_form"):
            st.markdown('<div class="input-section-title">Start Analysis</div>',
                        unsafe_allow_html=True)

            input_mode = st.selectbox(
                "Source type",
                ["YouTube URL", "Upload File"],
                label_visibility="collapsed",
            )

            youtube_url = ""
            uploaded_file = None

            if input_mode == "YouTube URL":
                youtube_url = st.text_input(
                    "URL",
                    placeholder="Paste a YouTube URL here…",
                    label_visibility="collapsed",
                )
            else:
                uploaded_file = st.file_uploader(
                    "Upload audio or video",
                    type=["mp3", "wav", "mp4", "m4a", "webm", "ogg", "flac"],
                    label_visibility="collapsed",
                )

            language = st.selectbox(
                "Language",
                ["english", "hinglish"],
                format_func=lambda x: "English" if x == "english" else "Hinglish",
            )

            submitted = st.form_submit_button("Analyze Video", use_container_width=True)

    # ── Process on submit ──────────────────────────────────────────────
    if submitted:
        can_go = bool(youtube_url.strip()) if input_mode == "YouTube URL" else uploaded_file is not None
        if not can_go:
            st.warning("Please provide a YouTube URL or upload a file.")
        else:
            source = ""
            if input_mode == "YouTube URL":
                source = youtube_url.strip()
            else:
                temp_dir = os.path.join(os.path.dirname(__file__), "downloades")
                os.makedirs(temp_dir, exist_ok=True)
                temp_path = os.path.join(temp_dir, uploaded_file.name)
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                source = temp_path

            st.info("⏳ **Pipeline started!** Processing your video. This may take a few minutes...")
            try:
                st.session_state.pipeline_result = run_pipeline(source, language)
                st.session_state.chat_history = []
                st.rerun()
            except Exception as e:
                err_msg = str(e)
                if "403" in err_msg or "Forbidden" in err_msg:
                    st.error(
                        "**Download blocked by YouTube (403 Forbidden)**\n\n"
                        "YouTube is blocking the download request. Try these fixes:\n"
                        "1. Make sure **Google Chrome** is installed and you're **logged in to YouTube**\n"
                        "2. Run `pip install --upgrade yt-dlp` to get the latest version\n"
                        "3. Try a different video URL\n"
                        "4. If the issue persists, try uploading the audio file directly instead"
                    )
                else:
                    st.error(f"**Pipeline error:** {e}")


else:
    # ═══════════════════════════════════════════════════════════════════════
    # RESULTS DASHBOARD — show topnav only here
    # ═══════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div class="topnav">
        <div>
            <span class="topnav-logo">Argus<span class="topnav-dot"></span></span>
        </div>
        <span class="topnav-tag">Video Intelligence</span>
    </div>
    """, unsafe_allow_html=True)


    st.markdown(f"""
    <div class="result-header fade-in">
        <div class="result-label">
            <span class="result-label-dot"></span> Analysis Complete
        </div>
        <h1 class="result-title">{result['title']}</h1>
    </div>
    """, unsafe_allow_html=True)

    # Stats
    def count_items(text):
        """Count real items, returning 0 for empty/none responses."""
        if not text:
            return 0
        t = text.strip()
        if not t:
            return 0
        low = t.lower()
        # LLM said nothing was found
        none_phrases = [
            "no action items", "no decisions", "no questions", "no items",
            "none identified", "none found", "not identified", "not found",
            "no specific", "could not identify", "were not identified",
            "were not found", "no open questions", "no key decisions",
        ]
        if any(phrase in low for phrase in none_phrases):
            return 0
        if low.startswith("no ") and len(t.split("\n")) == 1:
            return 0
        # Count numbered list items (1. 2. 3. etc)
        import re
        numbered = re.findall(r'^\s*\d+\.\s+.+', t, re.MULTILINE)
        if numbered:
            return len(numbered)
        # Count bullet items
        bullets = re.findall(r'^\s*[-•*]\s+.+', t, re.MULTILINE)
        if bullets:
            return len(bullets)
        # Fallback: count non-empty lines
        lines = [l for l in t.split("\n") if l.strip() and len(l.strip()) > 5]
        return len(lines)

    words = len(result["transcript"].split())
    a_count = count_items(result["action_items"])
    d_count = count_items(result["key_decisions"])
    q_count = count_items(result["open_questions"])

    st.markdown(f"""
    <div class="stat-bar fade-in">
        <div class="stat-item">
            <div class="stat-number">{words:,}</div>
            <div class="stat-desc">Words</div>
        </div>
        <div class="stat-item">
            <div class="stat-number">{a_count}</div>
            <div class="stat-desc">Action Items</div>
        </div>
        <div class="stat-item">
            <div class="stat-number">{d_count}</div>
            <div class="stat-desc">Decisions</div>
        </div>
        <div class="stat-item">
            <div class="stat-number">{q_count}</div>
            <div class="stat-desc">Open Questions</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab_summary, tab_transcript, tab_chat, tab_actions, tab_decisions, tab_questions = st.tabs([
        "Summary", "Transcript", "Chat", "Action Items", "Decisions", "Questions",
    ])

    with tab_summary:
        section_header("📋", "Summary", "AI-generated overview of key points")
        st.markdown(f'<div class="content-block">{clean_llm_text(result["summary"])}</div>', unsafe_allow_html=True)

    with tab_actions:
        section_header("✅", "Action Items", "Tasks and responsibilities identified")
        st.markdown(f'<div class="content-block">{clean_llm_text(result["action_items"])}</div>', unsafe_allow_html=True)

    with tab_decisions:
        section_header("🔑", "Key Decisions", "Important decisions agreed upon")
        st.markdown(f'<div class="content-block">{result["key_decisions"]}</div>', unsafe_allow_html=True)

    with tab_questions:
        section_header("❓", "Open Questions", "Unresolved topics needing follow-up")
        st.markdown(f'<div class="content-block">{result["open_questions"]}</div>', unsafe_allow_html=True)

    with tab_transcript:
        section_header("📝", "Full Transcript", f"{words:,} words")
        st.markdown(f'<div class="transcript-block">{result["transcript"]}</div>', unsafe_allow_html=True)
        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        st.download_button("↓  Download as .txt", data=result["transcript"],
                           file_name="transcript.txt", mime="text/plain")

    with tab_chat:
        section_header("💬", "Ask about the Video", "Powered by RAG — ask anything")


        # Render chat history as custom bubbles
        def render_bubble(role, content):
            import re
            # Convert markdown bold/lists roughly to HTML for display
            html = content.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            # bold
            html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
            # numbered list
            lines = html.split("\n")
            out, in_ol = [], False
            for line in lines:
                m = re.match(r'^\s*(\d+)\.\s+(.*)', line)
                if m:
                    if not in_ol:
                        out.append("<ol>"); in_ol = True
                    out.append(f"<li>{m.group(2)}</li>")
                else:
                    if in_ol:
                        out.append("</ol>"); in_ol = False
                    out.append(line if line.strip() else "<br>")
            if in_ol:
                out.append("</ol>")
            html = "\n".join(out)

            if role == "user":
                return f"""
                <div class="chat-row chat-row-user">
                    <div class="chat-label chat-label-user">You</div>
                    <div class="chat-bubble-user">{html}</div>
                </div>"""
            else:
                return f"""
                <div class="chat-row chat-row-ai">
                    <div class="chat-label chat-label-ai">Argus</div>
                    <div class="chat-bubble-ai">{html}</div>
                </div>"""

        if st.session_state.chat_history:
            bubbles_html = '<div class="chat-wrap">' + \
                "".join(render_bubble(m["role"], m["content"]) for m in st.session_state.chat_history) + \
                "</div>"
            st.markdown(bubbles_html, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="empty-chat">
                <div class="empty-chat-icon">💬</div>
                <div class="empty-chat-title">Ask anything about this video</div>
                <div class="empty-chat-text">
                    Topics, quotes, decisions, explanations — just ask.
                </div>
            </div>
            """, unsafe_allow_html=True)

            suggestions = [
                "What were the main topics?",
                "Summarize in 3 bullet points",
                "Any disagreements or debates?",
                "What are the key takeaways?",
            ]
            cols = st.columns(2, gap="small")
            for i, s in enumerate(suggestions):
                with cols[i % 2]:
                    if st.button(s, key=f"sug_{i}", use_container_width=True):
                        st.session_state.chat_history.append({"role": "user", "content": s})
                        with st.spinner("Thinking…"):
                            from core.rag_engine import ask_question
                            answer = ask_question(result["rag_chain"], s)
                        st.session_state.chat_history.append({"role": "assistant", "content": answer})
                        st.rerun()

        if prompt := st.chat_input("Ask about the video…"):
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            with st.spinner("🧠 Thinking…"):
                from core.rag_engine import ask_question
                answer = ask_question(result["rag_chain"], prompt)
            st.session_state.chat_history.append({"role": "assistant", "content": answer})
            st.rerun()

    # Back button — centered
    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    _, btn_col, _ = st.columns([1, 1, 1])
    with btn_col:
        if st.button("← Analyze Another Video", use_container_width=True):
            st.session_state.pipeline_result = None
            st.session_state.chat_history = []
            st.rerun()

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown("""
<div style="text-align:center; padding:2rem 0 1.5rem; border-top:1px solid #E8E8F0; margin-top:2rem;">
    <span style="font-size:0.75rem; color:#8E8EA0; letter-spacing:0.04em;">
        © 2026 Mahek. All rights reserved.
    </span>
</div>
""", unsafe_allow_html=True)

