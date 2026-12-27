
import asyncio
import streamlit as st
from agent import chat_with_agent

st.set_page_config(
    page_title="Turquoise Ranch | Dining Concierge",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- PREMIUM DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --teal: #123F3B;
    --deep: #0B2927;
    --gold: #C5A46D;
    --cream: #F7F4EC;
    --muted: #77786F;
}

.stApp {
    background: var(--cream);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

section[data-testid="stSidebar"] {
    background: var(--deep);
}

section[data-testid="stSidebar"] * {
    color: #F7F4EC !important;
}

section[data-testid="stSidebar"] hr {
    border-color: #49615B;
}

.brand-small {
    color: var(--gold);
    letter-spacing: 4px;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
}

.sidebar-brand {
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    color: white;
    margin-top: 8px;
}

.hero {
    background: linear-gradient(120deg, #0B2927, #174B45);
    border: 1px solid #315B53;
    border-radius: 18px;
    padding: 42px 38px;
    color: white;
    margin-bottom: 28px;
    position: relative;
}

.hero-kicker {
    color: #D6BC8A;
    font-size: 11px;
    letter-spacing: 4px;
    font-weight: 700;
    text-transform: uppercase;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    color: #FFFDF6;
    font-size: clamp(34px, 5vw, 52px);
    margin: 12px 0 8px;
    font-weight: 600;
}

.hero p {
    color: #D9E2DC;
    font-size: 15px;
    margin-bottom: 0;
}

.gold-line {
    width: 65px;
    height: 3px;
    background: var(--gold);
    margin: 20px 0;
    border-radius: 5px;
}

.section-title {
    font-family: 'Playfair Display', serif;
    color: var(--teal);
    font-size: 25px;
    font-weight: 600;
    margin-bottom: 4px;
}

.section-subtitle {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 18px;
}

.feature-card {
    background: #FFFEFA;
    border: 1px solid #E7E1D4;
    border-radius: 13px;
    padding: 20px 17px;
    min-height: 125px;
    height: 100%;
}

.feature-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

.feature-title {
    color: var(--teal);
    font-weight: 700;
    font-size: 15px;
    margin-bottom: 5px;
}

.feature-desc {
    color: #77786F;
    font-size: 12px;
    line-height: 1.6;
}

.chat-heading {
    font-family: 'Playfair Display', serif;
    color: var(--teal);
    font-size: 27px;
    margin-top: 25px;
}

div[data-testid="stChatMessage"] {
    border: 1px solid #E9E3D7;
    border-radius: 13px;
    background: #FFFEFA;
    padding: 13px;
}

[data-testid="stChatInput"] {
    border-color: #B6A47F !important;
    border-radius: 13px !important;
}

.stButton button {
    border-radius: 9px;
    border: 1px solid #C5A46D;
}

.stButton button:hover {
    border-color: var(--teal);
    color: var(--teal);
}

.footer {
    text-align: center;
    color: #89877E;
    font-size: 11px;
    letter-spacing: 1px;
    padding: 30px 0 10px;
}
</style>
""", unsafe_allow_html=True)


# ---------- SESSION STATE ----------
if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown('<div class="brand-small">PREMIUM DINING</div>',
                unsafe_allow_html=True)

    st.markdown('<div class="sidebar-brand">Turquoise Ranch</div>',
                unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Your Dining Concierge")
    st.write("Your personal assistant for an exceptional dining experience.")

    st.markdown("---")

    st.markdown("### Explore Our Services")
    st.markdown("🍽️  Dine-in Experience")
    st.markdown("🛵  Home Delivery")
    st.markdown("🥂  Table Reservations")
    st.markdown("💬  Customer Support")

    st.markdown("---")

    st.markdown("### Restaurant Details")
    st.write("📍 Clifton, Karachi")
    st.write("✨ Premium Restaurant")
    st.write("🌍 Seven Cuisine Styles")

    st.markdown("---")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
        st.session_state.agent_history = []


# ---------- HERO SECTION ----------
st.markdown("""
<div class="hero">
    <div class="hero-kicker">WELCOME TO AN EXTRAORDINARY EXPERIENCE</div>
    <h1>Turquoise Ranch</h1>
    <div class="gold-line"></div>
    <p>A world of flavours, under one roof.</p>
    <p>Discover exceptional dining, crafted for every craving.</p>
</div>
""", unsafe_allow_html=True)


# ---------- SERVICES ----------
st.markdown(
    '<div class="section-title">Your Experience, Our Pleasure</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="section-subtitle">Everything you need, just one conversation away.</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

features = [
    ("🍽️", "Explore Menu", "Discover dishes from seven different cuisines."),
    ("🛵", "Order Online", "Place your favourite food order with ease."),
    ("🥂", "Reserve a Table", "Plan your next memorable dining experience."),
    ("💬", "Guest Support", "Check orders and share your feedback.")
]

for column, feature in zip([col1, col2, col3, col4], features):
    with column:
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-icon">{feature[0]}</div>
            <div class="feature-title">{feature[1]}</div>
            <div class="feature-desc">{feature[2]}</div>
        </div>
        """, unsafe_allow_html=True)


# ---------- CHAT SECTION ----------
st.markdown(
    '<div class="chat-heading">Your Personal Dining Concierge</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="section-subtitle">Ask us anything about Turquoise Ranch.</div>',
    unsafe_allow_html=True
)

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input(
    "Explore our menu, place an order or reserve a table..."
)

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Preparing your experience..."):
            try:
                response, updated_history = asyncio.run(
                    chat_with_agent(
                        user_input,
                        history=st.session_state.get("agent_history", [])
                    )
                )

                st.session_state.agent_history = updated_history
            except Exception as error:
                response = f"Something went wrong: {error}"

            st.markdown(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })


# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
    TURQUOISE RANCH &nbsp; • &nbsp; CLIFTON, KARACHI
    <br><br>
    A WORLD OF FLAVOURS, UNDER ONE ROOF.
</div>
""", unsafe_allow_html=True)
