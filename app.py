import streamlit as st
from chatbot import get_answer
from datetime import datetime
import time

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="College Admission AI Assistant",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------------

st.markdown("""
<style>

/* App background */
.stApp{
    background: radial-gradient(circle at top, #1a1c2c 0%, #0e0f16 55%);
}

/* Main Page */

.block-container{
    max-width:900px;
    padding-top:2.5rem;
    padding-bottom:6rem;
}

/* Hide Streamlit Menu */

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

/* Title */

.chat-title{
    text-align:center;
    font-size:44px;
    font-weight:800;
    margin-bottom:5px;
    background: linear-gradient(90deg, #FF8A65, #FFC371, #E85D4C);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.chat-sub{
    text-align:center;
    color:#9aa0a6;
    font-size:16px;
    margin-bottom:8px;
}

.chat-divider{
    height:1px;
    background:linear-gradient(90deg, transparent, rgba(255,255,255,0.15), transparent);
    margin:18px 0 30px 0;
}

/* Chat Rows */

.user-row{
    display:flex;
    justify-content:flex-end;
    align-items:flex-end;
    margin:16px 0;
    gap:10px;
}

.bot-row{
    display:flex;
    justify-content:flex-start;
    align-items:flex-end;
    margin:16px 0;
    gap:10px;
}

/* User Bubble */

.user-bubble{
    background:linear-gradient(135deg, #E85D4C, #d94841);
    color:white;
    padding:14px 18px;
    border-radius:18px 18px 5px 18px;
    max-width:70%;
    font-size:15.5px;
    line-height:1.65;
    box-shadow:0px 4px 14px rgba(217,72,65,0.25);
}

/* Bot Bubble */

.bot-bubble{
    background:#20222e;
    border:1px solid rgba(255,255,255,0.06);
    color:#e8e8ec;
    padding:14px 18px;
    border-radius:18px 18px 18px 5px;
    max-width:70%;
    font-size:15.5px;
    line-height:1.65;
    box-shadow:0px 4px 14px rgba(0,0,0,0.25);
}

.bot-bubble p, .user-bubble p{
    margin:0 0 6px 0;
}
.bot-bubble p:last-of-type, .user-bubble p:last-of-type{
    margin-bottom:0;
}

/* Avatar */

.avatar{
    font-size:22px;
    width:38px;
    height:38px;
    min-width:38px;
    display:flex;
    align-items:center;
    justify-content:center;
    border-radius:50%;
    background:rgba(255,255,255,0.06);
    border:1px solid rgba(255,255,255,0.1);
}

/* Time */

.time{
    font-size:10.5px;
    color:rgba(255,255,255,0.55);
    margin-top:8px;
    text-align:right;
}

/* Sidebar */

section[data-testid="stSidebar"]{
    background:#161822;
    border-right:1px solid rgba(255,255,255,0.06);
}

.sidebar-title{
    font-size:1.3rem;
    font-weight:800;
    display:flex;
    align-items:center;
    gap:8px;
}

.category-pill{
    display:inline-block;
    background:rgba(232,93,76,0.12);
    border:1px solid rgba(232,93,76,0.35);
    color:#FFB199;
    padding:5px 12px;
    border-radius:999px;
    font-size:13px;
    margin:4px 6px 4px 0;
}

/* Chat input */
div[data-testid="stChatInput"] textarea{
    background:#181a24 !important;
    border-radius:14px !important;
}

/* Sidebar button */
section[data-testid="stSidebar"] button{
    border-radius:10px !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div class="sidebar-title">🎓 College AI</div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("**📚 Categories**")

    categories = [
        "Admissions",
        "Fees",
        "Hostel",
        "Documents",
        "Eligibility",
        "Scholarships",
        "Placements"
    ]

    pills_html = "".join([f'<span class="category-pill">{c}</span>' for c in categories])
    st.markdown(pills_html, unsafe_allow_html=True)

    st.markdown("---")

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# -------------------------------------------------------
# SESSION
# -------------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [

        {
            "role": "assistant",
            "content": [
                "👋 Hello! Welcome to the <b>College Admission AI Assistant</b>.",
                "I can answer questions related to: Admissions, Fees, Hostel, Documents, Eligibility, Scholarships, Placements.",
                "Try asking:",
                "• What is the admission process?",
                "• Can I apply online?",
                "• Is hostel available?",
                "• What documents are required?"
            ],
            "time": datetime.now().strftime("%I:%M %p")
        }

    ]

# -------------------------------------------------------
# TITLE
# -------------------------------------------------------

st.markdown(
    """
<div class='chat-title'>
🎓 College Admission AI Assistant
</div>
""",
    unsafe_allow_html=True
)

st.markdown(
    """
<div class='chat-sub'>
AI Chat for College Admission Queries
</div>
""",
    unsafe_allow_html=True
)

st.markdown('<div class="chat-divider"></div>', unsafe_allow_html=True)

# -------------------------------------------------------
# CHAT HISTORY
# -------------------------------------------------------


def render_content(content):
    """Turn a string or list of lines into properly-broken HTML paragraphs."""
    if isinstance(content, list):
        lines = content
    else:
        lines = content.split("\n")

    return "".join(f"<p>{line}</p>" for line in lines if line.strip() != "")


for msg in st.session_state.messages:

    content_html = render_content(msg["content"])

    if msg["role"] == "user":

        st.markdown(f"""
<div class="user-row">
<div class="user-bubble">
{content_html}
<div class="time">{msg["time"]}</div>
</div>
<div class="avatar">👤</div>
</div>
""", unsafe_allow_html=True)

    else:

        st.markdown(f"""
<div class="bot-row">
<div class="avatar">🤖</div>
<div class="bot-bubble">
{content_html}
<div class="time">{msg["time"]}</div>
</div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# INPUT
# -------------------------------------------------------

prompt = st.chat_input("Type your message and press Enter...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
            "time": datetime.now().strftime("%I:%M %p")
        }
    )

    with st.spinner("🤖 Thinking..."):
        time.sleep(0.4)
        answer = get_answer(prompt)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "time": datetime.now().strftime("%I:%M %p")
        }
    )

    st.rerun()