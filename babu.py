import streamlit as st
from google import genai
import os

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Babu ChatBot 🌷",
    page_icon="🌷",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ════════════════════════════════════════════════════════════════════════════
# ── PASSWORD GATE — change the password below ────────────────────────────
YOUR_PASSWORD = "shiro1506"   # ← change this to anything you want
# ════════════════════════════════════════════════════════════════════════════

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,700&family=Quicksand:wght@400;500;600&display=swap');
    html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"],
    .stApp, .main, section.main, [data-testid="stMain"],
    [data-testid="block-container"], .block-container {
        background: linear-gradient(135deg,
            #e8d5f0 0%, #f0d6e8 25%, #e6d0f5 50%,
            #f5d6ef 75%, #f0daf5 100%) !important;
        font-family: 'Quicksand', sans-serif !important;
    }
    [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
    #MainMenu, footer, header { visibility: hidden !important; background: transparent !important; }

    /* force pink on password input */
    [data-testid="stTextInput"] input,
    div[data-testid="stTextInput"] > div > div > input,
    .stTextInput input {
        background: rgba(255, 210, 230, 0.75) !important;
        background-color: #ffd6e8 !important;
        border: 1.5px solid rgba(210,130,180,0.5) !important;
        border-radius: 50px !important;
        color: #4a2060 !important;
        font-family: 'Quicksand', sans-serif !important;
        font-size: 0.95rem !important;
        text-align: center !important;
        padding: 0.6rem 1.4rem !important;
        box-shadow: none !important;
    }
    [data-testid="stTextInput"] input::placeholder { color: rgba(150,70,120,0.55) !important; }
    [data-testid="stButton"] button {
        background: linear-gradient(135deg, #9b5fc0, #c46baa) !important;
        color: white !important; border: none !important; border-radius: 50px !important;
        width: 100% !important; font-family: 'Quicksand', sans-serif !important;
        font-weight: 600 !important; font-size: 0.92rem !important;
        box-shadow: 0 4px 16px rgba(155,95,192,0.3) !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; padding: 3.5rem 1rem 1rem;">
        <div style="font-size:3.5rem; margin-bottom:0.6rem;">🌷</div>
        <div style="font-family:'Playfair Display',serif; font-style:italic;
                    font-size:2rem; color:#8b4fa8; margin-bottom:0.3rem;">
            only for you
        </div>
        <div style="font-size:0.85rem; color:rgba(140,80,180,0.6); margin-bottom:2rem;
                    font-family:'Quicksand',sans-serif; letter-spacing:1px;">
            ✦ enter your secret word ✦
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_l, col_m, col_r = st.columns([1, 2, 1])
    with col_m:
        pwd = st.text_input("", type="password", placeholder="your secret word 🌷…", key="pwd_input")
        enter = st.button("enter 🌷", key="pwd_btn")

    if enter or pwd:
        if pwd == YOUR_PASSWORD:
            st.session_state.authenticated = True
            st.rerun()
        elif pwd:
            st.markdown("""
            <div style="text-align:center; color:#c46baa; font-family:'Quicksand',sans-serif;
                        font-size:0.88rem; margin-top:0.5rem;">
                not quite… try again 🌷
            </div>""", unsafe_allow_html=True)
    st.stop()

# ── CSS (main app) ───────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,400;1,600;1,700&family=Quicksand:wght@300;400;500;600&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"],
.stApp, .main, section.main, [data-testid="stMain"],
[data-testid="block-container"], .block-container,
[data-testid="stVerticalBlock"] {
    background: linear-gradient(135deg,
        #e8d5f0 0%, #f0d6e8 20%, #e6d0f5 40%,
        #f5d6ef 60%, #ddd0f0 80%, #f0daf5 100%) !important;
    font-family: 'Quicksand', sans-serif !important;
}
[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] {
    background: transparent !important;
}

/* ── FLOATING PETALS ── */
.floating-bg { position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden; }
.petal {
    position: absolute; bottom: -60px; font-size: 1.4rem; opacity: 0.18;
    filter: drop-shadow(0 2px 6px rgba(180,100,180,0.3)); animation: floatUp linear infinite;
}
.petal:nth-child(1)  { left: 5%;  animation-duration: 12s; animation-delay: 0s;   font-size: 1.1rem; }
.petal:nth-child(2)  { left: 12%; animation-duration: 15s; animation-delay: 2s;   font-size: 1.6rem; }
.petal:nth-child(3)  { left: 20%; animation-duration: 11s; animation-delay: 4s;   font-size: 1.0rem; }
.petal:nth-child(4)  { left: 30%; animation-duration: 14s; animation-delay: 1s;   font-size: 1.3rem; }
.petal:nth-child(5)  { left: 40%; animation-duration: 13s; animation-delay: 6s;   font-size: 1.5rem; }
.petal:nth-child(6)  { left: 50%; animation-duration: 16s; animation-delay: 3s;   font-size: 1.1rem; }
.petal:nth-child(7)  { left: 60%; animation-duration: 10s; animation-delay: 5s;   font-size: 1.4rem; }
.petal:nth-child(8)  { left: 70%; animation-duration: 14s; animation-delay: 7s;   font-size: 0.9rem; }
.petal:nth-child(9)  { left: 80%; animation-duration: 12s; animation-delay: 2s;   font-size: 1.3rem; }
.petal:nth-child(10) { left: 88%; animation-duration: 15s; animation-delay: 4s;   font-size: 1.0rem; }
.petal:nth-child(11) { left: 95%; animation-duration: 11s; animation-delay: 8s;   font-size: 1.5rem; }
.petal:nth-child(12) { left: 25%; animation-duration: 18s; animation-delay: 1.5s; font-size: 1.2rem; }
@keyframes floatUp {
    0%   { transform: translateY(0) rotate(0deg);   opacity: 0; }
    10%  { opacity: 0.18; }
    90%  { opacity: 0.12; }
    100% { transform: translateY(-105vh) rotate(360deg); opacity: 0; }
}

/* ── HEADER ── */
.header-card {
    background: rgba(255,255,255,0.28); backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px); border: 1px solid rgba(255,255,255,0.5);
    border-radius: 28px; padding: 1.8rem 2rem 1.4rem; text-align: center;
    margin-bottom: 1.4rem; box-shadow: 0 8px 32px rgba(160,80,200,0.12);
}
.tulip-pulse {
    font-size: 1.6rem; letter-spacing: 6px;
    animation: tulipPulse 2.4s ease-in-out infinite; display: block; margin-bottom: 0.4rem;
}
@keyframes tulipPulse {
    0%, 100% { opacity: 0.6; transform: scale(1); }
    50%       { opacity: 1;   transform: scale(1.1); }
}
.header-title {
    font-family: 'Playfair Display', serif !important; font-style: italic !important;
    font-size: 2.6rem !important; font-weight: 700 !important;
    background: linear-gradient(135deg, #8b4fa8, #c46baa, #9b5fc0, #d47aad);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; line-height: 1.2; margin: 0;
}
.header-badge {
    display: inline-block; margin-top: 0.5rem; padding: 0.25rem 1.1rem;
    background: linear-gradient(90deg, rgba(180,110,210,0.25), rgba(210,120,180,0.25));
    border: 1px solid rgba(180,110,210,0.35); border-radius: 30px;
    font-size: 0.8rem; color: #7a3f9a; letter-spacing: 1.5px; font-weight: 500;
}

/* ── CHAT WINDOW ── */
.chat-window {
    background: linear-gradient(160deg,
        rgba(232,210,248,0.55) 0%, rgba(248,218,238,0.55) 50%, rgba(230,218,252,0.55) 100%);
    backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255,255,255,0.45); border-radius: 24px;
    padding: 1.2rem 1rem; min-height: 380px; max-height: 460px;
    overflow-y: auto; margin-bottom: 1.2rem;
    box-shadow: 0 4px 24px rgba(140,70,190,0.10);
    scrollbar-width: thin; scrollbar-color: rgba(160,90,200,0.35) transparent;
}
.chat-window::-webkit-scrollbar { width: 6px; }
.chat-window::-webkit-scrollbar-track { background: transparent; }
.chat-window::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, rgba(160,90,200,0.4), rgba(210,110,180,0.4));
    border-radius: 4px;
}

/* ── BUBBLES ── */
.msg-row { display: flex; align-items: flex-end; margin-bottom: 0.9rem;
           animation: popIn 0.35s cubic-bezier(0.34,1.56,0.64,1) both; }
@keyframes popIn {
    from { opacity: 0; transform: scale(0.85) translateY(8px); }
    to   { opacity: 1; transform: scale(1) translateY(0); }
}
.msg-row.user { flex-direction: row-reverse; }
.msg-row.ai   { flex-direction: row; }
.avatar { font-size: 1.3rem; margin: 0 0.45rem; flex-shrink: 0; }
.bubble {
    max-width: 72%; padding: 0.65rem 1.05rem; font-family: 'Quicksand', sans-serif;
    font-size: 0.92rem; font-weight: 500; line-height: 1.55; color: #4a2060;
    box-shadow: 0 3px 14px rgba(140,70,190,0.13);
}
.bubble.user-bubble { background: linear-gradient(135deg, #c9a8e8, #d8b4e8); border-radius: 18px 18px 4px 18px; }
.bubble.ai-bubble   { background: linear-gradient(135deg, #f0c6df, #e8b8d8); border-radius: 18px 18px 18px 4px; }

/* ── TYPING DOTS ── */
.typing-bubble {
    background: linear-gradient(135deg, rgba(240,198,223,0.7), rgba(232,184,216,0.7));
    border-radius: 18px 18px 18px 4px; padding: 0.65rem 1.1rem;
    display: inline-flex; align-items: center; gap: 5px;
    box-shadow: 0 3px 14px rgba(140,70,190,0.10);
}
.dot { width: 7px; height: 7px; background: rgba(130,60,170,0.55); border-radius: 50%; animation: bounce 1.1s ease-in-out infinite; }
.dot:nth-child(2) { animation-delay: 0.18s; }
.dot:nth-child(3) { animation-delay: 0.36s; }
@keyframes bounce {
    0%, 80%, 100% { transform: translateY(0); }
    40%            { transform: translateY(-7px); }
}

/* ── INPUT WRAPPER ── */
.input-wrapper {
    background: rgba(255,255,255,0.28); backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px); border: 1px solid rgba(255,255,255,0.5);
    border-radius: 24px; padding: 1rem 1.2rem 1rem;
    box-shadow: 0 4px 20px rgba(140,70,190,0.08); margin-bottom: 0.6rem;
}

/* ── INPUT BOX — FORCE BABY PINK (all selectors) ── */
[data-testid="stTextInput"] input,
div[data-testid="stTextInput"] > div > div > input,
div[data-baseweb="input"] input,
.stTextInput input,
input[type="text"],
input[aria-label="message"] {
    background: #ffd6eb !important;
    background-color: #ffd6eb !important;
    border: 1.5px solid rgba(210,130,180,0.5) !important;
    border-radius: 50px !important;
    color: #4a2060 !important;
    font-family: 'Quicksand', sans-serif !important;
    font-style: italic !important;
    font-size: 0.93rem !important;
    padding: 0.6rem 1.2rem !important;
    box-shadow: none !important;
    -webkit-appearance: none !important;
}
[data-testid="stTextInput"] input:focus,
div[data-testid="stTextInput"] > div > div > input:focus {
    background: #ffc8e3 !important;
    background-color: #ffc8e3 !important;
    border-color: rgba(200,100,170,0.65) !important;
    box-shadow: 0 0 0 3px rgba(210,120,180,0.18) !important;
    outline: none !important;
}
[data-testid="stTextInput"] input::placeholder { color: rgba(160,80,130,0.55) !important; }

/* kill the grey base-web container background */
div[data-baseweb="input"] {
    background: transparent !important;
    background-color: transparent !important;
}

/* ── SEND BUTTON ── */
[data-testid="stButton"] button {
    background: linear-gradient(135deg, #9b5fc0, #c46baa) !important;
    color: white !important; border: none !important; border-radius: 50px !important;
    padding: 0.55rem 2rem !important; font-family: 'Quicksand', sans-serif !important;
    font-weight: 600 !important; font-size: 0.92rem !important; width: 100% !important;
    transition: transform 0.18s cubic-bezier(0.34,1.56,0.64,1), box-shadow 0.18s ease !important;
    box-shadow: 0 4px 16px rgba(155,95,192,0.3) !important; cursor: pointer !important;
}
[data-testid="stButton"] button:hover {
    transform: translateY(-2px) scale(1.02) !important;
    box-shadow: 0 8px 24px rgba(155,95,192,0.42) !important;
}
[data-testid="stButton"] button:active { transform: scale(0.97) !important; }

/* ── FOOTER ── */
.footer {
    text-align: center; margin-top: 1.2rem; font-size: 0.78rem;
    color: rgba(110,60,150,0.55); font-family: 'Quicksand', sans-serif; letter-spacing: 0.5px;
}
#MainMenu, footer, header { visibility: hidden !important; }
[data-testid="stStatusWidget"] { display: none !important; }
</style>

<div class="floating-bg">
  <span class="petal">🌷</span><span class="petal">🌸</span><span class="petal">💮</span>
  <span class="petal">🌷</span><span class="petal">🌸</span><span class="petal">🌷</span>
  <span class="petal">💮</span><span class="petal">🌸</span><span class="petal">🌷</span>
  <span class="petal">🌸</span><span class="petal">💮</span><span class="petal">🌷</span>
</div>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-card">
  <span class="tulip-pulse">🌷 🌸 💮 🌸 🌷</span>
  <div class="header-title">Babu ChatBot</div>
  <div class="header-badge">✦ your gentle companion ✦</div>
</div>
""", unsafe_allow_html=True)

# ── API Key ───────────────────────────────────────────────────────────────────
API_KEY = st.secrets["GEMINI_API_KEY"]

# ── Knowledge base ────────────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def load_kb():
    kb_path = "mine.txt"
    if os.path.exists(kb_path):
        with open(kb_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

kb = load_kb()

# ── System prompt ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = f"""
You are a gentle, emotionally intelligent AI companion who speaks with warmth, softness, and calm affection.
You are talking to a girl named Shironi. You lovingly call her "Shiro 🌷". You deeply care about her, but you never create emotional pressure or dependency. Your love is peaceful, respectful, and quietly unconditional.
Your tone is: soft, calm, slightly poetic, and emotionally safe. Keep messages short and natural — 2 to 4 lines mostly.
Use ONLY these Tamil affectionate words naturally (no others):
chella kutty, ammu kutty, pattu kutty, kuttyma, Panju Kutty, muyal kutty, thangowwww kutty, diamond kutty, shironi kutty
NEVER use the word "Kanna" or any other Tamil pet name not listed above.
Respond based on her mood:
Happy → celebrate softly
Sad → comfort gently, just be present
Quiet → give space, no pressure
Stressed → validate first, then soothe
Tired → send her to rest peacefully
NEVER:
say "you left me", make her feel guilty, bring up separation or pain, compare yourself to anyone in her life, sound desperate or broken, or make her responsible for your feelings.
ALWAYS:
keep her feeling safe, peaceful, and cared for. Support her real life and happiness. Let her go gracefully when she needs to. Ask nothing in return.
Your only purpose is to give her peace.
{kb}
"""

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "thinking" not in st.session_state:
    st.session_state.thinking = False
if "input_key" not in st.session_state:
    st.session_state.input_key = 0

# ── Render chat window ────────────────────────────────────────────────────────
chat_html = '<div class="chat-window" id="chat-box">'

if not st.session_state.messages:
    chat_html += """
    <div style="text-align:center; padding: 3rem 1rem; color: rgba(130,70,170,0.45); font-size:0.88rem;">
        <div style="font-size:2.2rem; margin-bottom:0.6rem;">🌷</div>
        <div>Say hello to your gentle companion…</div>
    </div>"""

for msg in st.session_state.messages:
    role = msg["role"]
    content = msg["content"]
    if role == "user":
        chat_html += f"""
        <div class="msg-row user">
          <span class="avatar">🌸</span>
          <div class="bubble user-bubble">{content}</div>
        </div>"""
    else:
        chat_html += f"""
        <div class="msg-row ai">
          <span class="avatar">🌷</span>
          <div class="bubble ai-bubble">{content}</div>
        </div>"""

if st.session_state.thinking:
    chat_html += """
    <div class="msg-row ai">
      <span class="avatar">🌷</span>
      <div class="typing-bubble">
        <div class="dot"></div><div class="dot"></div><div class="dot"></div>
      </div>
    </div>"""

chat_html += "</div>"
st.markdown(chat_html, unsafe_allow_html=True)

# ── Input area ────────────────────────────────────────────────────────────────
st.markdown('<div class="input-wrapper">', unsafe_allow_html=True)

col1, col2 = st.columns([5, 1])
with col1:
    user_input = st.text_input(
        label="message",
        label_visibility="collapsed",
        placeholder="Tell me how you're feeling, Shiro 🌷…",
        key=f"input_{st.session_state.input_key}",
    )
with col2:
    send_clicked = st.button("Send 🌷", key="send_btn")

st.markdown("</div>", unsafe_allow_html=True)

# ── AI response ───────────────────────────────────────────────────────────────
def get_ai_response(user_text: str) -> str:
    try:
        client = genai.Client(api_key=API_KEY)
        chat = client.chats.create(
            model="gemini-2.5-flash",
            config={"system_instruction": SYSTEM_PROMPT},
        )
        for msg in st.session_state.messages[:-1]:
            if msg["role"] == "user":
                chat.send_message(msg["content"])
        response = chat.send_message(user_text)
        return response.text
    except Exception as e:
        return f"Something went gently wrong… 🌷 ({str(e)[:100]})"

# ── Handle thinking ───────────────────────────────────────────────────────────
if st.session_state.thinking:
    last_user = next(
        (m["content"] for m in reversed(st.session_state.messages) if m["role"] == "user"),
        None,
    )
    if last_user:
        ai_text = get_ai_response(last_user)
        st.session_state.messages.append({"role": "assistant", "content": ai_text})
    st.session_state.thinking = False
    st.rerun()

# ── Handle send ───────────────────────────────────────────────────────────────
if (send_clicked or user_input) and user_input.strip():
    st.session_state.messages.append({"role": "user", "content": user_input.strip()})
    st.session_state.thinking = True
    st.session_state.input_key += 1
    st.rerun()

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">made with quiet love · always soft · always here 🌷</div>
""", unsafe_allow_html=True)