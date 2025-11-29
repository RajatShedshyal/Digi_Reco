import streamlit as st
import requests
import base64
import os
import io
import numpy as np
from PIL import Image
import google.generativeai as genai
from streamlit_drawable_canvas import st_canvas
from firebase_utils import verify_token

# Helper to get secrets (works with both st.secrets and os.environ)
def get_secret(key, default=None):
    try:
        return st.secrets[key]
    except:
        print("Cant Import st.secrets")
        exit(0)

# -------------------------------------------
# PAGE CONFIG
# -------------------------------------------
st.set_page_config(page_title="Digi-Reco", page_icon="🔢", layout="centered")

# -------------------------------------------
# GLOBAL CSS (CLEAN UI, NO WHITESPACE)
# -------------------------------------------
st.markdown("""
<style>

body {
    background: #f3f5f7 !important;
}

/* Simple container with no box */
.center-box {
    max-width: 420px;
    margin: auto;
    padding-top: 20px;
}

/* Remove white backgrounds everywhere */
.card, .sidebar-box {
    background: transparent !important;
    box-shadow: none !important;
    padding: 0.5rem 0 !important;
    border: none !important;
}

/* Title */
.title {
    font-size: 2.3rem;
    text-align: center;
    font-weight: 800;
    margin-bottom: 1rem;
    background: -webkit-linear-gradient(45deg, #5b5bff, #7a2cff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Sidebar section titles */
.sidebar-title {
    font-weight: 700;
    font-size: 1rem;
    margin-top: 20px;
    margin-bottom: 3px;
}

/* Buttons */
.stButton>button {
    width: 100%;
    border-radius: 8px;
    padding: 0.55rem;
    font-size: 1rem;
}

/* Canvas toolbar buttons (undo, redo, download) - make them white */
button[kind="secondary"] {
    color: white !important;
    background-color: #4a4a4a !important;
    border: 1px solid #666 !important;
}
button[kind="secondary"]:hover {
    background-color: #5a5a5a !important;
}

/* Style canvas control buttons */
.stElementToolbar button,
div[data-testid="stElementToolbarButton"] button {
    color: white !important;
    background-color: #4a4a4a !important;
}

/* Make tabs bigger and more prominent */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background-color: #1a1a2e;
    padding: 10px;
    border-radius: 12px;
    margin-bottom: 20px;
}

.stTabs [data-baseweb="tab"] {
    height: 60px;
    font-size: 1.1rem;
    font-weight: 600;
    padding: 10px 30px;
    border-radius: 10px;
    background-color: #2d2d44;
    color: #aaa;
    flex: 1;
    justify-content: center;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #5b5bff 0%, #7a2cff 100%) !important;
    color: white !important;
}

.stTabs [data-baseweb="tab"]:hover {
    background-color: #3d3d54;
    color: white;
}

/* Tab panel styling */
.stTabs [data-baseweb="tab-panel"] {
    padding-top: 20px;
}

</style>
""", unsafe_allow_html=True)



# -------------------------------------------
# GEMINI SETUP
# -------------------------------------------
GENIE_KEY = get_secret("GEMINI_API_KEY")
if GENIE_KEY:
    genai.configure(api_key=GENIE_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")
else:
    model = None
    st.warning("GEMINI_API_KEY missing")

firebase_api_key = get_secret("FIREBASE_WEB_API_KEY")


def firebase_signup(email, password):
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={firebase_api_key}"
    return requests.post(url, json={"email": email, "password": password, "returnSecureToken": True}).json()


def firebase_login(email, password):
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={firebase_api_key}"
    return requests.post(url, json={"email": email, "password": password, "returnSecureToken": True}).json()


def goto(page: str):
    st.session_state.page = page
    st.rerun()


# Initial page
if "page" not in st.session_state:
    st.session_state.page = "signup"


# -------------------------------------------
# SIGNUP PAGE
# -------------------------------------------
if st.session_state.page == "signup":

    st.markdown("<div class='center-box card'>", unsafe_allow_html=True)

    st.markdown("<div class='title'>Digi-Reco</div>", unsafe_allow_html=True)
    st.subheader("Create Account")

    email = st.text_input("Email", key="signup_email")
    password = st.text_input("Password", type="password", key="signup_pass")

    if st.button("Create Account"):
        result = firebase_signup(email, password)
        if "idToken" in result:
            st.success("Account created! Please login.")
            goto("login")
        else:
            st.error(result.get("error", {}).get("message", "Signup failed."))

    st.write("---")

    if st.button("Already have an account? Login →"):
        goto("login")

    st.markdown("</div>", unsafe_allow_html=True)


# -------------------------------------------
# LOGIN PAGE
# -------------------------------------------
elif st.session_state.page == "login":

    st.markdown("<div class='center-box card'>", unsafe_allow_html=True)

    st.markdown("<div class='title'>Digi-Reco</div>", unsafe_allow_html=True)
    st.subheader("Login")

    email = st.text_input("Email", key="login_email")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Login"):
        result = firebase_login(email, password)
        if "idToken" in result:
            token = result["idToken"]
            user = verify_token(token)
            if user:
                st.session_state.user = user
                st.session_state.id_token = token
                goto("app")
            else:
                st.error("Token invalid")
        else:
            st.error(result.get("error", {}).get("message", "Login failed"))

    st.write("---")

    if st.button("← Back to Signup"):
        goto("signup")

    st.markdown("</div>", unsafe_allow_html=True)


# -------------------------------------------
# MAIN APP PAGE
# -------------------------------------------
elif st.session_state.page == "app":

    user = st.session_state.get("user")
    if not user:
        goto("login")


    # ------------------------ SIDEBAR -------------------------
    
    # User Profile Section
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"### 👤 Welcome!")
    st.sidebar.markdown(f"**{user.get('email')}**")
    
    if st.sidebar.button("🚪 Logout", key="logout_btn", use_container_width=True):
        del st.session_state["user"]
        del st.session_state["id_token"]
        goto("login")
    
    st.sidebar.markdown("---")
    
    # How to Use Section
    st.sidebar.markdown("### 📖 How to Use")
    st.sidebar.markdown("""
    1. **Draw** a number on the canvas OR **upload** an image
    2. Click **Recognize** to identify
    3. AI will detect handwritten numbers instantly!
    """)
    
    st.sidebar.markdown("---")
    
    # Features Section
    st.sidebar.markdown("### ✨ Features")
    st.sidebar.markdown("""
    - ✅ **Multi-digit Recognition**
    - ✅ **Drawing Canvas** with adjustable brush
    - ✅ **Image Upload** (PNG, JPG, JPEG)
    - ✅ **Instant AI Analysis**
    - ✅ **Secure Authentication**
    """)
    
    st.sidebar.markdown("---")
    
    # Tech Stack Section
    st.sidebar.markdown("### 🛠️ Powered By")
    st.sidebar.markdown("""
    - 🧠 **Google Gemini 2.5 Flash**
    - 🔥 **Firebase Auth**
    - 🎈 **Streamlit**
    - 🖼️ **PIL & NumPy**
    """)
    
    st.sidebar.markdown("---")
    
    # Coming Soon Section
    st.sidebar.markdown("### 🚀 Coming Soon")
    st.sidebar.markdown("""
    - ☁️ AWS S3 Cloud Storage
    - 📊 Recognition History
    - 📝 Full Text Recognition
    - 🦊 Multiple AI Models
    """)
    
    st.sidebar.markdown("---")
    st.sidebar.caption("© 2025 Digi-Reco | Built with ❤️")


    # ------------------------ MAIN CONTENT -------------------------
    st.markdown("<div class='title'>Digi-Reco</div>", unsafe_allow_html=True)
    
    st.markdown("### Choose how you want to input your number:", unsafe_allow_html=True)

    # Tabs for Draw vs Upload
    tab1, tab2 = st.tabs(["✏️ DRAW A NUMBER", "📤 UPLOAD AN IMAGE"])

    # ----- TAB 1: DRAWING CANVAS -----
    with tab1:
        st.markdown("#### 🎨 Draw any number below:")
        
        col1, col2 = st.columns([3, 1])
        with col2:
            stroke_width = st.slider("Brush Size", 10, 40, 25)
            stroke_color = st.color_picker("Brush Color", "#FFFFFF")
            st.markdown("---")
            if st.button("🗑️ Clear Canvas"):
                st.session_state["canvas_key"] = st.session_state.get("canvas_key", 0) + 1
                st.rerun()
        
        # Use dynamic key to allow clearing
        canvas_key = f"canvas_{st.session_state.get('canvas_key', 0)}"
        
        with col1:
            canvas_result = st_canvas(
                fill_color="#000000",
                stroke_width=stroke_width,
                stroke_color=stroke_color,
                background_color="#000000",
                height=280,
                width=280,
                drawing_mode="freedraw",
                display_toolbar=False,
                key=canvas_key,
            )

        if st.button("🔍 Recognize Number", key="recognize_canvas"):
            if canvas_result.image_data is not None:
                # Check if canvas has any drawing (not all black)
                img_array = canvas_result.image_data.astype('uint8')
                if np.any(img_array[:, :, :3] > 10):  # Check if there's any non-black pixels
                    # Convert to PIL Image
                    img = Image.fromarray(img_array, 'RGBA').convert('RGB')
                    
                    # Convert to base64
                    buffer = io.BytesIO()
                    img.save(buffer, format="PNG")
                    base64_img = base64.b64encode(buffer.getvalue()).decode()

                    with st.spinner("Analyzing drawing..."):
                        try:
                            response = model.generate_content([
                                "Identify the handwritten number in this image. It can be a single digit or multiple digits. Respond only with the number, nothing else.",
                                {"mime_type": "image/png", "data": base64_img},
                            ])
                            number = response.text.strip()
                            st.success(f"### Recognized Number: **{number}**")
                        except Exception as e:
                            st.error(f"Recognition failed: {e}")
                else:
                    st.warning("Please draw something on the canvas first!")
            else:
                st.warning("Please draw something on the canvas first!")

    # ----- TAB 2: FILE UPLOAD -----
    with tab2:
        st.markdown("#### 📁 Upload a handwritten number image:")
        uploaded_file = st.file_uploader("Choose an image file", type=["png", "jpg", "jpeg"])

        if uploaded_file:
            img = Image.open(uploaded_file).convert("RGB")
            st.image(img, caption="Uploaded Image", use_container_width=True)

            # RECOGNIZE BUTTON
            if st.button("🔍 Recognize Number", key="recognize_upload"):
                base64_img = base64.b64encode(uploaded_file.getvalue()).decode()

                with st.spinner("Analyzing image..."):
                    try:
                        response = model.generate_content([
                            "Identify the handwritten number in this image. It can be a single digit or multiple digits. Respond only with the number, nothing else.",
                            {"mime_type": "image/png", "data": base64_img},
                        ])
                        number = response.text.strip()
                        st.success(f"### Recognized Number: **{number}**")
                    except Exception as e:
                        st.error(f"Recognition failed: {e}")
