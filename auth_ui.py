import streamlit as st
from supabase import create_client
from dotenv import load_dotenv
import os
from streamlit_cookies_manager import EncryptedCookieManager
import time

# Load environment variables
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Setup encrypted cookies
cookies = EncryptedCookieManager(
    prefix="ai_chatbot_auth",
    password="shruti?()28"  # use a strong, secret password
)

if not cookies.ready():
    st.stop()

# Sync cookies to session state — always at the top!
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = cookies.get("authenticated") == "true"
    st.session_state["user"] = cookies.get("user")

# EARLY REDIRECT if already logged in
if st.session_state["authenticated"]:
    st.switch_page("pages/1_frontend.py")

# Page Configuration
st.set_page_config(page_title="🔐 Login | AI Chatbot", layout="centered")
st.title("🤖 Welcome to the AI Chatbot Portal")

# Tabs for Login / Signup
tab1, tab2 = st.tabs(["Login", "Sign Up"])

# LOGIN TAB
with tab1:
    st.subheader("Login to your account")
    email = st.text_input("Email", key="login_email")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Login"):
        try:
            response = supabase.auth.sign_in_with_password({"email": email, "password": password})
            if response.user:
                # Set cookie + session state
                st.session_state["user"] = response.user.email
                st.session_state["authenticated"] = True
                cookies["authenticated"] = "true"
                cookies["user"] = response.user.email
                cookies.save()
                st.success(f"✅ Welcome back, {response.user.email}!")
                with st.spinner("Redirecting to Chatbot..."):
                    time.sleep(1.2)
                st.switch_page("pages/1_frontend.py")
            else:
                st.error("❌ Invalid email or password.")
        except Exception as e:
            st.error(f"❌ Login failed: {e}")

# SIGNUP TAB
with tab2:
    st.subheader("Create a new account")
    new_email = st.text_input("Email", key="signup_email")
    new_password = st.text_input("Password", type="password", key="signup_pass")

    if st.button("Sign Up"):
        try:
            response = supabase.auth.sign_up({"email": new_email, "password": new_password})
            if response.user:
                st.success("🎉 Account created successfully! Please check your email for verification.")
            else:
                st.warning("⚠️ Unable to create account. Try again later.")
        except Exception as e:
            st.error(f"❌ Error creating account: {e}")

if st.session_state.get("authenticated"):
    if st.button("Logout"):
        supabase.auth.sign_out()
        st.session_state.clear()
        cookies["authenticated"] = "false"
        cookies.delete("user")
        cookies.save()
        st.success("👋 You have been logged out.")
        st.experimental_rerun()  # <-- This forces the app to reload with fresh session/cookies

