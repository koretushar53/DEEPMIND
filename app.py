import streamlit as st
from supabase import create_client, Client
from datetime import datetime
import uuid
import time

SUPABASE_URL = "https://kgznuapextosldyhrldh.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imtnem51YXBleHRvc2xkeWhybGRoIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjA4MDc0NDIsImV4cCI6MjA3NjM4MzQ0Mn0.wFYM1WZb5mZjFPxLDkysfqLUCZmUCDTgU8EkyBqzamU"
BUCKET_NAME = "DEEPMIND"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

st.set_page_config(page_title="DEEP MIND", layout="wide")

# Initialize loading state
if 'app_loaded' not in st.session_state:
    st.session_state.app_loaded = False

# Beautiful Loading Screen
if not st.session_state.app_loaded:
    loading_css = """
    <style>
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        overflow: hidden;
    }
    
    .loader-container {
        text-align: center;
        position: relative;
        z-index: 1000;
    }
    
    .dm-logo {
        font-size: 120px;
        font-weight: 900;
        background: linear-gradient(135deg, #fff, #ff69b4, #fff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: shimmer 3s infinite, float 3s ease-in-out infinite;
        text-shadow: 0 0 40px rgba(255, 255, 255, 0.5);
        letter-spacing: 10px;
        filter: drop-shadow(0 0 30px rgba(255, 105, 180, 0.8));
    }
    
    @keyframes shimmer {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px) scale(1); }
        50% { transform: translateY(-20px) scale(1.05); }
    }
    
    .loader-text {
        color: white;
        font-size: 28px;
        font-weight: 600;
        margin-top: 30px;
        animation: fadeInOut 2s ease-in-out infinite;
        text-shadow: 0 0 20px rgba(255, 255, 255, 0.5);
    }
    
    @keyframes fadeInOut {
        0%, 100% { opacity: 0.4; }
        50% { opacity: 1; }
    }
    
    .particles {
        position: absolute;
        width: 100%;
        height: 100%;
        overflow: hidden;
        top: 0;
        left: 0;
        z-index: 1;
    }
    
    .particle {
        position: absolute;
        background: rgba(255, 255, 255, 0.6);
        border-radius: 50%;
        animation: rise 8s infinite ease-in;
    }
    
    @keyframes rise {
        0% {
            bottom: -100px;
            opacity: 0;
        }
        50% {
            opacity: 1;
        }
        100% {
            bottom: 100vh;
            opacity: 0;
        }
    }
    
    .spinner {
        width: 80px;
        height: 80px;
        margin: 40px auto;
        border: 8px solid rgba(255, 255, 255, 0.2);
        border-top: 8px solid #ff69b4;
        border-radius: 50%;
        animation: spin 1.5s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .progress-bar {
        width: 300px;
        height: 6px;
        background: rgba(255, 255, 255, 0.2);
        border-radius: 10px;
        margin: 30px auto;
        overflow: hidden;
        box-shadow: 0 0 20px rgba(255, 105, 180, 0.3);
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #ff69b4, #fff, #ff69b4);
        animation: progress 2.5s ease-in-out;
        border-radius: 10px;
        box-shadow: 0 0 15px rgba(255, 105, 180, 0.8);
    }
    
    @keyframes progress {
        0% { width: 0%; }
        100% { width: 100%; }
    }
    </style>
    
    <div class="particles">
        <div class="particle" style="left: 10%; width: 4px; height: 4px; animation-delay: 0s;"></div>
        <div class="particle" style="left: 20%; width: 6px; height: 6px; animation-delay: 1s;"></div>
        <div class="particle" style="left: 30%; width: 3px; height: 3px; animation-delay: 2s;"></div>
        <div class="particle" style="left: 40%; width: 5px; height: 5px; animation-delay: 0.5s;"></div>
        <div class="particle" style="left: 50%; width: 4px; height: 4px; animation-delay: 1.5s;"></div>
        <div class="particle" style="left: 60%; width: 6px; height: 6px; animation-delay: 2.5s;"></div>
        <div class="particle" style="left: 70%; width: 3px; height: 3px; animation-delay: 0.8s;"></div>
        <div class="particle" style="left: 80%; width: 5px; height: 5px; animation-delay: 1.8s;"></div>
        <div class="particle" style="left: 90%; width: 4px; height: 4px; animation-delay: 2.2s;"></div>
    </div>
    
    <div class="loader-container">
        <div class="dm-logo">DM</div>
        <div class="spinner"></div>
        <div class="progress-bar">
            <div class="progress-fill"></div>
        </div>
        <div class="loader-text">Initializing DEEP MIND Hub...</div>
    </div>
    """
    st.markdown(loading_css, unsafe_allow_html=True)
    time.sleep(2.5)  # Show loading for 2.5 seconds
    st.session_state.app_loaded = True
    st.rerun()

# Main App CSS (Dark Theme)
custom_css = """
<style>
.main, .st-emotion-cache-1cypcdb, .stApp {
    background: #1a1d29 !important;
    color: #e0e0e0 !important;
}

.st-emotion-cache-z5fcl4 { 
    padding-top: 2rem;
}

/* Hide default Streamlit elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.main-title {
    font-size: 3.5rem;
    font-weight: 800;
    color: #ff69b4;
    margin-bottom: 2rem;
    letter-spacing: -0.5px;
    display: flex;
    align-items: center;
}

@keyframes dm_start_animation {
    0% { opacity: 0; transform: translateY(20px); filter: blur(5px); }
    100% { opacity: 1; transform: translateY(0); filter: blur(0px); }
}

.dm-animate {
    color: #ff69b4;
    text-shadow: 0 0 15px rgba(255, 105, 180, 0.7);
    animation: dm_start_animation 1.5s ease-out 0.5s forwards;
    opacity: 0;
    margin-right: 10px;
}

.message-card {
    background-color: #2a2d3a !important;
    padding: 15px 20px;
    border-radius: 12px;
    margin-bottom: 15px;
    border-left: 6px solid #ff69b4;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.message-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(255, 105, 180, 0.3);
}

.message-card strong {
    color: #ff69b4;
}

.stButton>button {
    background-color: #ff69b4 !important;
    color: white !important;
    font-weight: bold;
    border-radius: 8px;
    border: none;
    transition: background-color 0.3s, transform 0.1s;
}

.stButton>button:hover {
    background-color: #fa57a4 !important;
    transform: translateY(-1px);
}

.post-section-container {
    padding: 30px;
    border-radius: 16px;
    background-color: #2a2d3a !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    margin-bottom: 2rem;
    border: 1px solid #3a3d4a;
}

/* Style inputs and text areas */
.stTextInput>div>div>input,
.stTextArea>div>div>textarea {
    background-color: #2a2d3a !important;
    color: #e0e0e0 !important;
    border: 1px solid #3a3d4a !important;
    border-radius: 8px;
}

.stSelectbox>div>div>div {
    background-color: #2a2d3a !important;
    color: #e0e0e0 !important;
}

/* File uploader styling */
.stFileUploader {
    background-color: #2a2d3a !important;
    border-radius: 12px;
    padding: 20px;
}

/* Info box styling */
.stAlert {
    background-color: #2a2d3a !important;
    color: #e0e0e0 !important;
    border-radius: 8px;
}

/* Expander styling */
.streamlit-expanderHeader {
    background-color: #2a2d3a !important;
    color: #e0e0e0 !important;
}

/* Remove white backgrounds */
section[data-testid="stSidebar"] {
    background-color: #1a1d29 !important;
}

div[data-testid="stMarkdownContainer"] p,
div[data-testid="stMarkdownContainer"] {
    color: #e0e0e0 !important;
}

/* Headers */
h1, h2, h3, h4, h5, h6 {
    color: #ff69b4 !important;
}

</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

def trigger_rerun():
    try:
        st.rerun()
    except Exception:
        pass

st.markdown(
    """
    <div class="main-title">
        <span class="dm-animate">🧠 DEEP MIND</span>
    </div>
    """, 
    unsafe_allow_html=True
)

st.session_state.setdefault("logged_in", False)
st.session_state.setdefault("email", "")
st.session_state.setdefault("role", "student")
st.session_state.setdefault("name", "")

st.sidebar.header("User Authentication")
mode = st.sidebar.selectbox("Mode", ["Login", "Sign Up"])

if mode == "Login":
    email = st.sidebar.text_input("Email", key="login_email")
    password = st.sidebar.text_input("Password", type="password", key="login_pass")
    role_choice = st.sidebar.selectbox("Role", ["Student", "Teacher"], key="login_role")
    if st.sidebar.button("Access Hub"):
        resp = supabase.table("users").select("*").eq("email", email).eq("password", password).limit(1).execute()
        if resp.data and len(resp.data) > 0:
            st.session_state.logged_in = True
            st.session_state.email = email
            st.session_state.role = role_choice.lower()
            st.session_state.name = resp.data[0].get("name") or email.split("@")[0]
            st.success("Access Granted.")
            trigger_rerun()
        else:
            st.error("Authentication Failed: Invalid Credentials.")
else:
    s_name = st.sidebar.text_input("Full name", key="signup_name")
    s_email = st.sidebar.text_input("Email", key="signup_email")
    s_pass = st.sidebar.text_input("Password", type="password", key="signup_pass")
    s_role = st.sidebar.selectbox("Role", ["Student", "Teacher"], key="signup_role")
    if st.sidebar.button("Create Account"):
        existing = supabase.table("users").select("email").eq("email", s_email).execute()
        if existing.data and len(existing.data) > 0:
            st.warning("User already exists. Please use the Login tab.")
        else:
            supabase.table("users").insert({
                "name": s_name, "email": s_email, "password": s_pass, "role": s_role.lower()
            }).execute()
            st.success("Account created. Proceed to Login.")

if not st.session_state.logged_in:
    st.info("Please authenticate to view content.")
    st.stop()

if st.session_state.role == "teacher":
    with st.container():
        st.markdown('<div class="post-section-container">', unsafe_allow_html=True)
        st.subheader("📤 Secure Content Distribution")
        title = st.text_input("Topic / Assignment Title")
        desc = st.text_area("Detailed Description")
        file = st.file_uploader("Attach PDF Asset (Optional)", type=["pdf"])
        if st.button("📨 POST TO HUB"):
            if not title or not desc:
                st.error("Title and Description fields are mandatory.")
            else:
                file_path = None
                file_name = None
                if file:
                    file_name = file.name
                    unique_name = f"{uuid.uuid4().hex}_{file_name}"
                    file_path = f"{unique_name}"
                    file_bytes = file.read()
                    res = supabase.storage.from_('DEEPMIND').upload(file_path, file_bytes, {"content-type": "application/pdf"})
                    if "File already exists" in str(res):
                        supabase.storage.from_('DEEPMIND').remove([file_path])
                        res = supabase.storage.from_('DEEPMIND').upload(file_path, file_bytes, {"content-type": "application/pdf"})
                    
                    if isinstance(res, dict) and res.get("error"):
                        st.error(f"Upload Failed: {res['error']}")
                        st.stop()
                    
                    public_url = supabase.storage.from_(BUCKET_NAME).get_public_url(file_path)

                    if public_url:
                        st.success("Secure Asset Uploaded.")
                    else:
                        st.warning("Upload success, but public URL retrieval failed.")

                supabase.table("messages").insert({
                    "sender": st.session_state.email,
                    "role": "teacher",
                    "title": title,
                    "description": desc,
                    "file_path": file_path,
                    "file_name": file_name,
                    "created_at": datetime.utcnow().isoformat()
                }).execute()
                st.success("Content Posted to DEEP MIND Hub.")
                trigger_rerun()
        st.markdown('</div>', unsafe_allow_html=True)

st.markdown("### 💬 Real-time Information Feed")
resp = supabase.table("messages").select("*").order("created_at", desc=True).execute()
rows = resp.data or []

if not rows:
    st.info("The hub is currently quiet. No content posted yet.")
else:
    for msg in rows:
        st.markdown('<div class="message-card">', unsafe_allow_html=True)
        st.markdown(f"**👨‍🏫 {msg.get('sender','Faculty')}** — **{msg.get('title')}**")
        st.write(msg.get("description"))
        
        if msg.get("file_path"):
            pu = supabase.storage.from_(BUCKET_NAME).get_public_url(msg["file_path"])
            
            public_url = pu
            if isinstance(pu, dict):
                public_url = pu.get("publicURL") or pu.get("public_url") or pu.get("publicUrl")

            if public_url:
                st.markdown(f"[📄 Download/Open Asset: {msg.get('file_name', 'PDF Document')}]({public_url})")
                with st.expander(f"📘 Live Preview: {msg.get('file_name', 'PDF Document')}"):
                    st.markdown(
                        f'<iframe src="{public_url}" width="100%" height="600" style="border:none;"></iframe>',
                        unsafe_allow_html=True
                    )
            else:
                st.warning(f"File asset missing or private for '{msg.get('title')}'.")
        st.markdown('</div>', unsafe_allow_html=True)