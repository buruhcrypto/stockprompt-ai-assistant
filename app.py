import streamlit as st
from datetime import datetime

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="StockPrompt AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# ==============================
# CUSTOM STYLE
# ==============================
st.markdown("""
<style>
    .main {
        background-color: #0f172a;
    }

    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #111827 100%);
        color: #f8fafc;
    }

    h1, h2, h3 {
        color: #f8fafc;
    }

    .chat-box {
        padding: 16px;
        border-radius: 14px;
        background-color: #1e293b;
        margin-bottom: 12px;
        border: 1px solid #334155;
    }

    .user-box {
        padding: 14px;
        border-radius: 14px;
        background-color: #2563eb;
        color: white;
        margin-bottom: 10px;
    }

    .bot-box {
        padding: 14px;
        border-radius: 14px;
        background-color: #111827;
        color: #e5e7eb;
        margin-bottom: 10px;
        border: 1px solid #374151;
    }

    .small-text {
        color: #94a3b8;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# ==============================
# CHATBOT LOGIC
# ==============================
def generate_response(user_input):
    text = user_input.lower()

    if "prompt" in text or "gambar" in text or "image" in text:
        return """
Berikut contoh prompt stock-safe:

**Prompt:**
Clean professional AI-generated commercial stock image of a futuristic digital workspace, generic non-branded interface, soft cinematic lighting, modern corporate aesthetic, high detail, realistic composition, no text, no logo, no trademark, no watermark.

**Catatan keamanan:**
Hindari brand, logo, wajah tokoh terkenal, karakter populer, teks terbaca, dan trademark.
"""

    elif "keyword" in text or "seo" in text:
        return """
Contoh keyword microstock yang aman:

**AI technology, digital workspace, automation, cloud computing, cybersecurity, data protection, futuristic interface, business innovation, machine learning, virtual assistant**

Gunakan keyword yang relevan, tidak menyesatkan, dan hindari nama brand atau event berlisensi.
"""

    elif "microstock" in text or "adobe" in text or "stock" in text:
        return """
Untuk microstock, pastikan aset kamu:

1. Tidak memiliki logo atau brand
2. Tidak mengandung teks terbaca
3. Tidak memakai karakter terkenal
4. Tidak memakai wajah orang tanpa model release
5. Punya konsep yang jelas dan komersial
6. Tajam, bersih, dan terlihat profesional
"""

    elif "video" in text or "footage" in text:
        return """
Untuk footage microstock, pastikan video:

1. Stabil dan tidak blur
2. Tidak ada watermark
3. Tidak ada logo atau brand
4. Durasi cukup, idealnya 5–20 detik
5. Gerakan kamera halus
6. Cocok untuk kebutuhan iklan, website, atau presentasi
"""

    elif "halo" in text or "hai" in text or "hello" in text:
        return """
Halo, saya **StockPrompt AI Assistant**.

Saya bisa membantu membuat prompt AI image/video, keyword microstock, dan mengecek keamanan konsep visual sebelum di-upload ke marketplace.
"""

    else:
        return """
Saya bisa membantu kamu dalam 3 hal utama:

1. Membuat prompt AI image/video untuk microstock
2. Memberikan keyword yang relevan
3. Mengecek risiko seperti logo, brand, trademark, teks, dan elemen tidak aman

Coba ketik:
**"Buatkan prompt gambar cybersecurity untuk microstock"**
"""

# ==============================
# SESSION STATE
# ==============================
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Halo, saya StockPrompt AI Assistant. Saya siap membantu membuat prompt dan keyword microstock yang lebih aman."
        }
    ]

# ==============================
# HEADER
# ==============================
st.title("🤖 StockPrompt AI Assistant")
st.markdown(
    "<p class='small-text'>Chatbot sederhana untuk membantu kreator membuat prompt AI image/video dan keyword microstock yang lebih aman.</p>",
    unsafe_allow_html=True
)

st.divider()

# ==============================
# DISPLAY CHAT HISTORY
# ==============================
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(
            f"<div class='user-box'><strong>Anda:</strong><br>{message['content']}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div class='bot-box'><strong>Assistant:</strong><br>{message['content']}</div>",
            unsafe_allow_html=True
        )

# ==============================
# USER INPUT
# ==============================
user_input = st.chat_input("Tulis pertanyaan Anda di sini...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    bot_response = generate_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_response
    })

    st.rerun()

# ==============================
# SIDEBAR
# ==============================
with st.sidebar:
    st.header("Tentang Project")
    st.write("**Nama Project:** StockPrompt AI Assistant")
    st.write("**Fungsi:** Membantu kreator membuat prompt dan keyword microstock.")
    st.write("**Teknologi:** Python + Streamlit")
    st.write("**Status:** Final Project")

    st.divider()

    if st.button("Reset Chat"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat sudah di-reset. Silakan mulai pertanyaan baru."
            }
        ]
        st.rerun()

    st.caption(f"Last updated: {datetime.now().strftime('%d-%m-%Y %H:%M')}")