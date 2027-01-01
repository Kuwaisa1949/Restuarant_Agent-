
import asyncio
import streamlit as st
import tools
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

.stButton button {
    border-radius: 9px;
    border: 1px solid #C5A46D;
}

.stButton button:hover {
    border-color: var(--teal);
    color: var(--teal);
}

.menu-card-title {
    font-family: 'Playfair Display', serif;
    color: var(--teal);
    font-size: 18px;
    font-weight: 600;
}

.menu-price {
    color: #9B7844;
    font-weight: 700;
    font-size: 16px;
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

if "agent_history" not in st.session_state:
    st.session_state.agent_history = []

if "cart" not in st.session_state:
    st.session_state.cart = {}


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown(
        '<div class="brand-small">PREMIUM DINING</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-brand">Turquoise Ranch</div>',
        unsafe_allow_html=True
    )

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
        st.session_state.agent_history = []
        st.rerun()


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

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Inline chat form keeps the chatbot above the menu
with st.form("chat_form", clear_on_submit=True):
    chat_col, send_col = st.columns([6, 1])

    with chat_col:
        user_input = st.text_input(
            "Chat with our AI concierge",
            placeholder="Explore our menu, place an order or reserve a table...",
            label_visibility="collapsed"
        )

    with send_col:
        send_message = st.form_submit_button(
            "Send",
            use_container_width=True
        )

if send_message and user_input.strip():
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.spinner("Preparing your experience..."):
        try:
            response, updated_history = asyncio.run(
                chat_with_agent(
                    user_input,
                    history=st.session_state.agent_history
                )
            )

            st.session_state.agent_history = updated_history

        except Exception as error:
            response = f"Something went wrong: {error}"

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()


# ---------- MENU SECTION ----------
st.markdown("---")

st.markdown(
    '<div class="section-title">Explore Our Menu</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Discover something delicious from our collection of cuisines.</div>',
    unsafe_allow_html=True
)

menu_images = {
    "Pakistani": "menu_images/pakistani.jpg",
    "Continental": "menu_images/continental.jpg",
    "Chinese": "menu_images/chinese.jpg",
    "Japanese": "menu_images/japanese.jpg",
    "Pan_Asian": "menu_images/pan_asian.jpg",
    "Korean": "menu_images/korean.jpg",
    "BBQ": "menu_images/bbq.jpg",
    "Beverages": "menu_images/drinks.jpg",
    "Desserts": "menu_images/desserts.jpg"
}

category_labels = {
    "Pan_Asian": "Pan-Asian",
    "Beverages": "Drinks"
}

try:
    menu = tools.get_menu()

    if not menu:
        st.warning("The menu is currently unavailable.")

    else:
        categories = list(menu.keys())

        filter_col, search_col = st.columns([1, 2])

        with filter_col:
            selected_category = st.selectbox(
                "Choose a category",
                ["All Categories"] + categories,
                format_func=lambda x: category_labels.get(x, x)
                if x != "All Categories" else x
            )

        with search_col:
            search_query = st.text_input(
                "Search dishes",
                placeholder="Search by dish name..."
            )

        displayed_items = []

        for category, items in menu.items():
            if (
                selected_category != "All Categories"
                and category != selected_category
            ):
                continue

            for item in items:
                if search_query.strip().lower() in item["name"].lower():
                    displayed_items.append((category, item))

        st.caption(f"{len(displayed_items)} menu items found")

        if not displayed_items:
            st.info("No dishes match your search.")

        # Four menu cards per row
        for start in range(0, len(displayed_items), 4):
            row_items = displayed_items[start:start + 4]
            columns = st.columns(4)

            for column, (category, item) in zip(columns, row_items):
                with column:
                    with st.container(border=True):

                        image_path = menu_images.get(category)

                        if image_path:
                            st.image(
                                image_path,
                                use_container_width=True
                            )

                        st.markdown(
                            f'<div class="menu-card-title">{item["name"]}</div>',
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f'<div class="menu-price">PKR {item["price"]:,}</div>',
                            unsafe_allow_html=True
                        )

                        allergens = item.get("allergens", [])

                        if allergens:
                            st.caption(
                                "Allergens: " + ", ".join(allergens)
                            )
                        else:
                            st.caption("Allergen information not listed")

                        quantity = st.number_input(
                            "Quantity",
                            min_value=1,
                            max_value=20,
                            value=1,
                            step=1,
                            key=f"quantity_{item['code']}"
                        )

                        if st.button(
                            "Add to Cart",
                            key=f"add_{item['code']}",
                            use_container_width=True
                        ):
                            item_name = item["name"]

                            if item_name in st.session_state.cart:
                                st.session_state.cart[item_name]["quantity"] += quantity
                            else:
                                st.session_state.cart[item_name] = {
                                    "name": item_name,
                                    "quantity": quantity
                                }

                            st.toast(f"{item_name} added to cart!")
                            st.rerun()

except Exception as error:
    st.error(f"Could not load the menu: {error}")


# ---------- SHOPPING CART ----------
st.markdown("---")

st.markdown(
    '<div class="section-title">Your Shopping Cart</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Review your selections before checkout.</div>',
    unsafe_allow_html=True
)

if not st.session_state.cart:
    st.info("Your cart is empty. Explore the menu and add your favourite dishes.")

else:
    cart_total = 0
    total_quantity = 0

    for item_name, cart_item in list(st.session_state.cart.items()):
        item_details = tools.find_menu_item(item_name)

        if not item_details:
            continue

        price = item_details["price"]
        quantity = cart_item["quantity"]
        subtotal = price * quantity

        cart_total += subtotal
        total_quantity += quantity

        cart_col1, cart_col2, cart_col3, cart_col4 = st.columns(
            [3, 1, 1, 1]
        )

        with cart_col1:
            st.write(f"**{item_name}**")

        with cart_col2:
            st.write(f"Qty: {quantity}")

        with cart_col3:
            st.write(f"PKR {subtotal:,}")

        with cart_col4:
            if st.button(
                "Remove",
                key=f"remove_{item_name}"
            ):
                del st.session_state.cart[item_name]
                st.rerun()

    st.markdown("---")
    st.markdown(f"**Total items:** {total_quantity}")
    st.markdown(f"### Cart Total: PKR {cart_total:,}")

    st.markdown("### Checkout")

    with st.form("checkout_form"):
        customer_name = st.text_input("Full Name")
        customer_email = st.text_input("Email Address")
        delivery_address = st.text_area("Delivery Address")

        checkout = st.form_submit_button(
            "Confirm Order",
            use_container_width=True
        )

        if checkout:
            order_items = [
                {
                    "name": item["name"],
                    "quantity": item["quantity"]
                }
                for item in st.session_state.cart.values()
            ]

            try:
                result = tools.create_order(
                    name=customer_name,
                    email=customer_email,
                    address=delivery_address,
                    items=order_items
                )

                st.success("Your order has been placed successfully!")

                st.write(f"**Order ID:** {result['order_id']}")
                st.write(f"**Total:** PKR {result['total']:,}")
                st.write(f"**Status:** {result['status']}")

                st.session_state.cart = {}
                st.rerun()

            except Exception as error:
                st.error(str(error))


# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
    TURQUOISE RANCH &nbsp; • &nbsp; CLIFTON, KARACHI
    <br><br>
    A WORLD OF FLAVOURS, UNDER ONE ROOF.
</div>
""", unsafe_allow_html=True)
