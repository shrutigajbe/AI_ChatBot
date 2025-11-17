import streamlit as st
from supabase import create_client
import os
from dotenv import load_dotenv
from streamlit_cookies_manager import EncryptedCookieManager
import requests


# --------------- Cookie sync block (MANDATORY) -----------------
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


cookies = EncryptedCookieManager(
    prefix="ai_chatbot_auth",
    password="shruti?()28"
)

if not cookies.ready():
    st.stop()

# Initialize session state
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = cookies.get("authenticated") == "true"
    st.session_state["user"] = cookies.get("user")

# Check for logout query parameter
if "logout" in st.query_params and st.query_params["logout"] == "true":
    # Clear Supabase auth session
    try:
        supabase.auth.sign_out()
    except:
        pass
    
    # Clear session state
    st.session_state.clear()
    
    # Clear cookies
    cookies["authenticated"] = "false"
    cookies["user"] = ""
    cookies.save()
    
    # Remove query parameter and redirect to auth page
    del st.query_params["logout"]
    try:
        st.switch_page("auth_ui.py")
    except:
        # Fallback to JavaScript
        st.markdown("""
        <script>
            window.location.href = "auth_ui.py";
        </script>
        """, unsafe_allow_html=True)
    st.stop()

# Check if user is authenticated
if not st.session_state.get("authenticated", False):
    # Try to redirect using multiple methods
    try:
        st.switch_page("auth_ui.py")
    except:
        # Fallback to JavaScript
        st.markdown("""
        <script>
            window.location.href = "auth_ui.py";
        </script>
        """, unsafe_allow_html=True)
    st.stop()

# ------------ Page setup -----------------
st.set_page_config(page_title="LangGraph Agent UI", layout="centered")

# <CHANGE> Enhanced modern styling with professional dark theme, better spacing, polished cards, and visual hierarchy
st.markdown("""
<style>
    * { margin: 0; padding: 0; }
    
    /* Root color scheme */
    :root {
        --primary: #3b82f6;
        --primary-dark: #1e40af;
        --accent: #06b6d4;
        --bg-primary: #0f172a;
        --bg-secondary: #1e293b;
        --bg-tertiary: #334155;
        --text-primary: #f1f5f9;
        --text-secondary: #cbd5e1;
        --border: #475569;
        --success: #10b981;
        --error: #ef4444;
    }
    
    /* Main container - narrower chat section */
    .main {
        max-width: 800px !important;
        margin: 0 auto;
        background: var(--bg-primary);
    }
    
    /* Header styling */
    .header-container {
        background: linear-gradient(135deg, var(--bg-secondary) 0%, var(--bg-tertiary) 100%);
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 40px;
        margin-bottom: 30px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .header-container h1 {
        font-size: 2.8em;
        color: var(--text-primary);
        margin-bottom: 8px;
        font-weight: 700;
        letter-spacing: -1px;
        background: linear-gradient(135deg, #3b82f6 0%, #06b6d4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .header-container p {
        color: var(--text-secondary);
        font-size: 1.05em;
        font-weight: 500;
        letter-spacing: 0.5px;
    }
    
    /* Section dividers */
    .section-title {
        font-size: 1.6em;
        color: var(--text-primary);
        margin-top: 35px;
        margin-bottom: 20px;
        font-weight: 700;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    /* Card styling - narrower response container */
    .response-container {
        background: var(--bg-secondary);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 28px;
        margin-top: 24px;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
        backdrop-filter: blur(10px);
        max-width: 100%;
    }
    
    .response-container h3 {
        color: var(--text-primary);
        margin-bottom: 16px;
        font-size: 1.1em;
        font-weight: 600;
    }
    
    .response-container p {
        color: var(--text-secondary);
        line-height: 1.6;
        font-size: 0.95em;
    }
    
    /* Input styling - narrower text area */
    .stTextArea > div > div {
        background: var(--bg-secondary) !important;
        border: 1.5px solid var(--border) !important;
        border-radius: 12px !important;
        padding: 14px !important;
        color: var(--text-primary) !important;
    }
    
    .stTextArea > div > div:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 3px rgba(6, 182, 212, 0.1) !important;
    }
    
    /* Button styling - smaller send button */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
        color: white !important;
        border: none !important;
        padding: 8px 16px !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
        font-size: 0.9em !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3) !important;
        cursor: pointer !important;
        text-transform: none !important;
        letter-spacing: 0 !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4) !important;
    }
    
    .stButton > button:active {
        transform: translateY(0) !important;
    }
    
    /* Sidebar styling */
    .stSidebar {
        background-color: var(--bg-secondary) !important;
        border-right: 1px solid var(--border);
        position: relative !important;
    }
    
    .stSidebar .stMarkdown {
        color: var(--text-primary) !important;
    }
    
    .stSidebar [data-testid="stSidebarUserContent"] {
        background: var(--bg-secondary);
        display: flex;
        flex-direction: column;
        height: calc(100vh - 2rem);
        padding-bottom: 0 !important;
    }
    
    .stSidebar .stTitle {
        color: var(--text-primary) !important;
        font-size: 1.4em !important;
        font-weight: 700 !important;
    }
    
    /* Chat history scrollable area */
    .chat-history-container {
        flex: 1;
        overflow-y: auto;
        padding-right: 8px;
        margin-bottom: 20px;
    }
    
    /* Chat history items */
    .stExpander {
        background: var(--bg-secondary) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        margin-bottom: 10px !important;
    }
    
    .stExpander > div {
        padding: 12px !important;
        color: var(--text-secondary) !important;
    }
    
    .stInfo {
        background: var(--bg-tertiary) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        padding: 16px !important;
        color: var(--text-secondary) !important;
    }
    
    /* Configuration section */
    .stRadio > div {
        background: var(--bg-secondary);
        padding: 12px;
        border-radius: 8px;
        border: 1px solid var(--border);
    }
    
    .stCheckbox > label {
        color: var(--text-secondary) !important;
        font-size: 0.95em !important;
    }
    
    .stSelectbox > div > div {
        background: var(--bg-secondary) !important;
        border: 1px solid var(--border) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
    }
    
    /* Logout button fixed at bottom */
    .logout-container {
        position: sticky;
        bottom: 0;
        background: var(--bg-secondary);
        padding: 20px 0;
        border-top: 1px solid var(--border);
        margin-top: auto;
    }
    
    .logout-btn > button {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%) !important;
        width: 100% !important;
        padding: 12px 16px !important;
        font-weight: 600 !important;
        font-size: 0.95em !important;
    }
    
    .logout-btn > button:hover {
        box-shadow: 0 6px 20px rgba(239, 68, 68, 0.4) !important;
    }
    
    /* Spinner and feedback */
    .stSpinner {
        color: var(--accent) !important;
    }
    
    .stWarning {
        background: rgba(234, 179, 8, 0.1) !important;
        border: 1px solid #eab308 !important;
        color: #fef08a !important;
        border-radius: 12px !important;
        padding: 16px !important;
    }
    
    .stError {
        background: rgba(239, 68, 68, 0.1) !important;
        border: 1px solid #ef4444 !important;
        color: #fca5a5 !important;
        border-radius: 12px !important;
        padding: 16px !important;
    }
    
    .stSuccess {
        background: rgba(16, 185, 129, 0.1) !important;
        border: 1px solid #10b981 !important;
        color: #a7f3d0 !important;
        border-radius: 12px !important;
        padding: 16px !important;
    }
    
    /* Expander styling */
    .stExpander {
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1) !important;
    }
    
    /* Typography */
    .stMarkdown p {
        color: var(--text-primary) !important;
        font-size: 0.95em !important;
        line-height: 1.6 !important;
    }
    
    /* Chat container - center and narrow */
    .chat-container {
        display: flex;
        justify-content: center;
        width: 100%;
    }
    
    .chat-content {
        max-width: 700px;
        width: 100%;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .header-container {
            padding: 24px;
        }
        
        .header-container h1 {
            font-size: 2em;
        }
        
        .main {
            margin: 0 10px;
            max-width: 100% !important;
        }
        
        .chat-content {
            max-width: 100%;
        }
    }
</style>
""", unsafe_allow_html=True)

# <CHANGE> Improved header with gradient and better typography
st.markdown("""
<div class="header-container">
    <h1>🤖 AI Agent Studio</h1>
    <p>✨ Powered by LangGraph • Groq • OpenAI</p>
</div>
""", unsafe_allow_html=True)


# ------------ Chat history functions -----------------
def save_chat_to_history(user_email, prompt, response):
    try:
        data = {"user_email": user_email, "prompt": prompt, "response": response}
        supabase.table("chat_history").insert(data).execute()
    except Exception as e:
        st.error(f"❌ Error saving chat: {e}")


def fetch_chat_history(user_email):
    try:
        result = supabase.table("chat_history").select("*").eq("user_email", user_email).order("id", desc=True).limit(10).execute()
        return result.data
    except Exception as e:
        st.error(f"⚠️ Could not fetch chat history: {e}")
        return []


# ------------- Sidebar -------------------------
# <CHANGE> Improved sidebar with better visual hierarchy and chat history display
st.sidebar.markdown("""
<div style="padding: 12px 0; margin-bottom: 20px;">
    <h2 style="color: #f1f5f9; font-size: 1.4em; margin: 0; font-weight: 700;">📚 Chat History</h2>
    <p style="color: #94a3b8; font-size: 0.85em; margin: 8px 0 0 0;">Your recent conversations</p>
</div>
""", unsafe_allow_html=True)

# <CHANGE> Wrap chat history in a scrollable container
st.sidebar.markdown('<div class="chat-history-container">', unsafe_allow_html=True)

user_email = st.session_state["user"]
history = fetch_chat_history(user_email)

if history:
    for idx, item in enumerate(history):
        prompt_preview = item["prompt"][:50] + "..." if len(item["prompt"]) > 50 else item["prompt"]
        with st.sidebar.expander(f"💬 {prompt_preview}", expanded=False):
            st.markdown(f"**You:** {item['prompt']}")
            st.markdown(f"---")
            st.markdown(f"**🤖 Agent:** {item['response']}")
else:
    st.sidebar.info("📭 No previous chats yet. Start a conversation!")

st.sidebar.markdown('</div>', unsafe_allow_html=True)

st.sidebar.markdown('<div class="logout-container">', unsafe_allow_html=True)
if st.sidebar.button("🚪 Logout", key="logout", use_container_width=True, help="Click to logout from your account"):
    # Set logout query parameter to trigger logout on next run
    st.query_params["logout"] = "true"
    st.rerun()
st.sidebar.markdown('</div>', unsafe_allow_html=True)


# ------------ Agent Config UI ---------------------
# <CHANGE> Improved configuration section with better layout and visual separation
with st.expander("⚙️ Agent Configuration", expanded=False):
    st.markdown("### Configure Your AI Agent")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**🌐 Model Provider**")
        provider = st.radio("Select Provider:", ("Groq", "OpenAI"), horizontal=False, label_visibility="collapsed")
    
    with col2:
        st.markdown("**🔍 Advanced Features**")
        allow_web_search = st.checkbox("Enable Web Search", value=False)

    st.markdown("---")
    st.markdown("**🧠 System Prompt**")
    system_prompt = st.text_area("", height=100, placeholder="Define your AI Agent behavior here. Be specific about tone, expertise, and response style...", label_visibility="collapsed")

    st.markdown("---")
    st.markdown("**🤖 Model Selection**")
    
    MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile", "mixtral-8x7b-32768", "gemma2-9b-it"]
    MODEL_NAMES_OPENAI = ["gpt-4o-mini", "gpt-4-turbo", "gpt-3.5-turbo"]

    if provider == "Groq":
        selected_model = st.selectbox("Choose Groq Model:", MODEL_NAMES_GROQ, label_visibility="collapsed")
    else:
        selected_model = st.selectbox("Choose OpenAI Model:", MODEL_NAMES_OPENAI, label_visibility="collapsed")


# <CHANGE> Chat section with container to make it narrower and centered
st.markdown('<div class="chat-container"><div class="chat-content">', unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
    💬 Your Question
</div>
""", unsafe_allow_html=True)

user_query = st.text_area("", height=140, placeholder="Ask anything... Your AI Agent is ready to help!", label_visibility="collapsed")

API_URL = "http://127.0.0.1:9999/chat"

# <CHANGE> Smaller submit button with compact layout
col1, col2, col3 = st.columns([1, 4, 1])
with col1:
    submit_button = st.button("Send ", use_container_width=True)
with col2:
    st.markdown("")
with col3:
    st.markdown("")

if submit_button:
    if user_query.strip():
        with st.spinner("🧠 Agent is thinking..."):
            payload = {
                "model_name": selected_model,
                "model_provider": provider,
                "system_prompt": system_prompt,
                "messages": [user_query],
                "allow_search": allow_web_search
            }
            try:
                response = requests.post(API_URL, json=payload)
                if response.status_code == 200:
                    data = response.json()
                    if "error" in data:
                        st.error(f"❌ {data['error']}")
                    else:
                        answer = data.get("response", "No response from AI.")
                        
                        # <CHANGE> Enhanced response display with better styling
                        st.markdown("""
<div class="response-container">
    <h3>✨ Agent Response</h3>
</div>
""", unsafe_allow_html=True)
                        
                        st.markdown(f"{answer}")
                        
                        # Save chat
                        save_chat_to_history(user_email, user_query, answer)
                        st.success("✅ Response saved to history!")
                else:
                    st.error(f"❌ Request failed: {response.status_code}")
            except Exception as e:
                st.error(f"⚠️ Unable to connect to backend: {e}")
    else:
        st.warning("⚠️ Please enter a question before sending.")

# Close the chat container div
st.markdown('</div></div>', unsafe_allow_html=True)