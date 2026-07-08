import streamlit as st

# Set page configuration with a modern title, dark theme support, and a fitting icon
st.set_page_config(
    page_title="Echo Chamber 9000",
    page_icon="🌌",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Premium custom styling to improve aesthetics (rich dark mode theme with neon details)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;600;700&family=Outfit:wght@300;400;600;700&display=swap');
    
    /* Main App Background & Typography */
    .stApp {
        background: linear-gradient(135deg, #0f0c1b 0%, #15102a 50%, #06020f 100%);
        color: #e2e8f0;
        font-family: 'Outfit', sans-serif;
    }
    
    /* Accent Titles & Headers */
    h1, h2, h3 {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700 !important;
        background: linear-gradient(90deg, #818cf8 0%, #c084fc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 30px rgba(129, 140, 248, 0.2);
    }
    
    /* Text Input Fields Customization */
    div[data-testid="stTextInput"] label {
        font-family: 'Space Grotesk', sans-serif;
        color: #a78bfa !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        margin-bottom: 0.5rem !important;
    }
    
    div[data-testid="stTextInput"] input {
        background-color: rgba(25, 20, 50, 0.6) !important;
        color: #f8fafc !important;
        border: 1px solid rgba(139, 92, 246, 0.3) !important;
        border-radius: 12px !important;
        padding: 0.75rem 1rem !important;
        font-size: 1rem !important;
        transition: all 0.3s ease-in-out !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    }
    
    div[data-testid="stTextInput"] input:focus {
        border-color: #a78bfa !important;
        box-shadow: 0 0 15px rgba(167, 139, 250, 0.4) !important;
        outline: none !important;
    }
    
    /* Elegant Button Customization */
    div.stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.8rem 2.5rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.05em !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4) !important;
        width: 100% !important;
        margin-top: 1rem !important;
    }
    
    div.stButton > button:hover {
        background: linear-gradient(135deg, #818cf8 0%, #a78bfa 100%) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(129, 140, 248, 0.6) !important;
    }
    
    div.stButton > button:active {
        transform: translateY(1px) !important;
    }
    
    /* Glassmorphic Container for UI Grouping */
    .glass-container {
        background: rgba(30, 27, 75, 0.4);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.5);
    }
    
    /* Alert Card Adjustments */
    div[data-testid="stNotification"] {
        border-radius: 12px !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
    }
    
</style>
""", unsafe_allow_html=True)

# ----------------- Task 1: The UI Shell -----------------
# App Title designation
st.title("Echo Chamber 9000: The Identity Echo Interface")

# Instructional message below the title
st.write("Welcome to the transmission gateway. Input your identifier and the message you wish to relay to the digital expanse. Press 'Transmit' when ready.")


# HTML styling helper container start
st.markdown('<div class="glass-container">', unsafe_allow_html=True)

# ----------------- Task 2: Multi-Data Collection -----------------
# Collect user credentials
user_name = st.text_input("Name", placeholder="Enter your identity or callsign...")
user_message = st.text_input("Message", placeholder="Write your message here...")

st.markdown('</div>', unsafe_allow_html=True)


# ----------------- Task 3: The Action Gate -----------------
# Single execution trigger
transmit_clicked = st.button("Transmit")

# Execute logic block only if the button is clicked
if transmit_clicked:
    # ----------------- Task 4: Conditional Routing (Edge Cases) -----------------
    if not user_name:
        st.error("Please provide your name.")
    elif not user_message:
        st.warning("Please type a message to transmit.")
    else:
        # ----------------- Task 5: The Formatted Output -----------------
        st.success(f"Transmission successful! Greetings, {user_name}. We received your message: {user_message}")
        
        # ----------------- Advanced Challenge: Token Cost Estimator -----------------
        # 1. Calculate the total character length
        char_count = len(user_message)
        # 2. Calculate the estimated token count (Total characters divided by 4)
        token_count = char_count / 4
        # 3. Display system metric utilizing st.info()
        st.info(f"System Check: Your message will consume approximately {token_count} tokens from our context window.")
