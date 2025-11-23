# app.py
import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np
import io
import cv2
import os

st.set_page_config(
    page_title="Détection Intelligente de Poubelles",
    page_icon="🗑️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 🎨 CSS custom - Design ultra-moderne Bleu et Blanc
custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800;900&display=swap');
    
    /* Reset et fond principal avec dégradé bleu sophistiqué animé */
    * {
        font-family: 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif;
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    .main {
        background: linear-gradient(
            -45deg, 
            #ffffff,  /* Blanc pur */
            #f0f9ff,  /* Bleu ciel très clair */
            #e0f2fe,  /* Bleu glacier */
            #dbeafe,  /* Bleu pastel */
            #bfdbfe,  /* Bleu clair */
            #93c5fd   /* Bleu doux */
        );
        background-size: 400% 400%;
        animation: gradientShift 20s ease infinite;
        min-height: 100vh;
        position: relative;
        overflow-x: hidden;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        25% { background-position: 50% 75%; }
        50% { background-position: 100% 50%; }
        75% { background-position: 50% 25%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Particules flottantes en arrière-plan avec effets lumineux */
    .main::before {
        content: "";
        position: fixed;
        width: 100%;
        height: 100%;
        top: 0;
        left: 0;
        background-image: 
            radial-gradient(circle at 15% 20%, rgba(59, 130, 246, 0.15) 0%, transparent 40%),
            radial-gradient(circle at 85% 25%, rgba(96, 165, 250, 0.12) 0%, transparent 45%),
            radial-gradient(circle at 70% 80%, rgba(147, 197, 253, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 30% 70%, rgba(191, 219, 254, 0.08) 0%, transparent 45%),
            radial-gradient(circle at 50% 50%, rgba(37, 99, 235, 0.1) 0%, transparent 60%);
        animation: floatParticles 25s ease-in-out infinite;
        pointer-events: none;
        z-index: 0;
    }
    
    @keyframes floatParticles {
        0%, 100% {
            transform: translate(0, 0) scale(1);
            opacity: 1;
        }
        33% {
            transform: translate(30px, -30px) scale(1.1);
            opacity: 0.8;
        }
        66% {
            transform: translate(-30px, 30px) scale(0.9);
            opacity: 0.9;
        }
    }
    
    /* Bulles lumineuses */
    .main::after {
        content: "";
        position: fixed;
        width: 100%;
        height: 100%;
        top: 0;
        left: 0;
        background-image: 
            radial-gradient(circle, rgba(59, 130, 246, 0.3) 1px, transparent 1px),
            radial-gradient(circle, rgba(96, 165, 250, 0.25) 1px, transparent 1px),
            radial-gradient(circle, rgba(147, 197, 253, 0.2) 2px, transparent 2px);
        background-size: 200px 200px, 300px 300px, 400px 400px;
        background-position: 0 0, 40px 60px, 130px 270px;
        animation: twinkle 30s linear infinite;
        pointer-events: none;
        z-index: 0;
        opacity: 0.4;
    }
    
    @keyframes twinkle {
        0%, 100% { opacity: 0.4; }
        50% { opacity: 0.6; }
    }
    
    /* Container principal moderne */
    .main .block-container {
        background: transparent;
        padding: 1.5rem;
        max-width: 1600px;
        margin: 0 auto;
        position: relative;
        z-index: 1;
    }
    
    /* Header principal ultra-moderne avec glassmorphism */
    .main-header {
        background: linear-gradient(135deg, 
            rgba(59, 130, 246, 0.95) 0%, 
            rgba(37, 99, 235, 0.98) 50%,
            rgba(29, 78, 216, 0.95) 100%);
        backdrop-filter: blur(30px) saturate(180%);
        -webkit-backdrop-filter: blur(30px) saturate(180%);
        color: white;
        padding: clamp(2rem, 5vw, 4rem) clamp(1.5rem, 3vw, 3rem);
        border-radius: 32px;
        text-align: center;
        margin-bottom: 2.5rem;
        position: relative;
        overflow: hidden;
        border: 2px solid rgba(255, 255, 255, 0.18);
        box-shadow: 
            0 8px 32px rgba(59, 130, 246, 0.4),
            0 20px 60px rgba(0, 0, 0, 0.3),
            inset 0 0 0 1px rgba(255, 255, 255, 0.1),
            0 0 80px rgba(59, 130, 246, 0.15);
        transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .main-header:hover {
        transform: translateY(-5px);
        box-shadow: 
            0 12px 48px rgba(59, 130, 246, 0.5),
            0 30px 80px rgba(0, 0, 0, 0.4),
            inset 0 0 0 1px rgba(255, 255, 255, 0.2),
            0 0 120px rgba(59, 130, 246, 0.25);
    }
    
    .main-header::before {
        content: "";
        position: absolute;
        top: -100%;
        left: -100%;
        width: 300%;
        height: 300%;
        background: 
            radial-gradient(circle at 30% 40%, rgba(255,255,255,0.12) 0%, transparent 50%),
            radial-gradient(circle at 70% 60%, rgba(96,165,250,0.15) 0%, transparent 50%),
            radial-gradient(circle, rgba(255,255,255,0.05) 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 40px 40px;
        animation: float 30s infinite linear;
    }
    
    .main-header::after {
        content: "";
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: conic-gradient(
            from 0deg at 50% 50%,
            transparent 0deg,
            rgba(59, 130, 246, 0.15) 90deg,
            transparent 180deg,
            rgba(96, 165, 250, 0.1) 270deg,
            transparent 360deg
        );
        animation: rotate 20s linear infinite;
    }
    
    @keyframes float {
        0% { transform: translate(0, 0) rotate(0deg); }
        100% { transform: translate(-40px, -40px) rotate(360deg); }
    }
    
    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    .main-title {
        font-size: clamp(2.5rem, 6vw, 5rem);
        font-weight: 900;
        margin-bottom: 1.5rem;
        text-shadow: 
            0 0 20px rgba(59, 130, 246, 0.5),
            0 4px 30px rgba(0,0,0,0.4),
            0 8px 40px rgba(59, 130, 246, 0.3);
        position: relative;
        z-index: 3;
        letter-spacing: -0.03em;
        background: linear-gradient(
            135deg,
            #ffffff 0%,
            #bfdbfe 25%,
            #ffffff 50%,
            #dbeafe 75%,
            #ffffff 100%
        );
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: shimmerText 3s linear infinite;
    }
    
    @keyframes shimmerText {
        to { background-position: 200% center; }
    }
    
    .main-subtitle {
        font-size: clamp(1rem, 2.5vw, 1.5rem);
        opacity: 0.95;
        font-weight: 500;
        position: relative;
        z-index: 3;
        color: rgba(255, 255, 255, 0.95);
        letter-spacing: 0.05em;
        text-shadow: 0 2px 10px rgba(0,0,0,0.2);
        line-height: 1.6;
    }
    
    /* Boutons modernes avec effet 3D */
    .stButton>button {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 50%, #1e40af 100%);
        color: white;
        border: none;
        border-radius: 20px;
        padding: 16px 40px;
        font-size: 1.1rem;
        font-weight: 700;
        transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
        box-shadow: 
            0 6px 24px rgba(59, 130, 246, 0.5),
            0 2px 8px rgba(0, 0, 0, 0.3),
            inset 0 -2px 8px rgba(0, 0, 0, 0.2),
            inset 0 2px 8px rgba(255, 255, 255, 0.2);
        position: relative;
        overflow: hidden;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        cursor: pointer;
    }
    
    .stButton>button::before {
        content: "";
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.3);
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }
    
    .stButton>button:hover::before {
        width: 300px;
        height: 300px;
    }
    
    .stButton>button:hover {
        transform: translateY(-4px) scale(1.02);
        box-shadow: 
            0 12px 40px rgba(59, 130, 246, 0.6),
            0 4px 12px rgba(0, 0, 0, 0.4),
            inset 0 -2px 8px rgba(0, 0, 0, 0.2),
            inset 0 2px 8px rgba(255, 255, 255, 0.3),
            0 0 60px rgba(59, 130, 246, 0.4);
    }
    
    .stButton>button:active {
        transform: translateY(-1px) scale(0.98);
        box-shadow: 
            0 4px 16px rgba(59, 130, 246, 0.4),
            0 2px 6px rgba(0, 0, 0, 0.3),
            inset 0 -1px 4px rgba(0, 0, 0, 0.3);
    }
    
    /* Cartes de contenu avec glassmorphism */
    .content-card {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(25px) saturate(150%);
        -webkit-backdrop-filter: blur(25px) saturate(150%);
        color: #1e293b;
        padding: clamp(1.5rem, 3vw, 2.5rem);
        border-radius: 28px;
        box-shadow: 
            0 8px 32px rgba(0, 0, 0, 0.3),
            inset 0 0 0 1px rgba(255, 255, 255, 0.1),
            0 4px 16px rgba(59, 130, 246, 0.1);
        border: 1.5px solid rgba(255, 255, 255, 0.12);
        margin-bottom: 2rem;
        transition: all 0.5s cubic-bezier(0.34, 1.56, 0.64, 1);
        position: relative;
        overflow: hidden;
    }
    
    .content-card::before {
        content: "";
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(
            circle,
            rgba(59, 130, 246, 0.05) 0%,
            transparent 70%
        );
        opacity: 0;
        transition: opacity 0.5s;
    }
    
    .content-card:hover::before {
        opacity: 1;
        animation: rotateBg 10s linear infinite;
    }
    
    @keyframes rotateBg {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    .content-card:hover {
        transform: translateY(-8px) scale(1.01);
        box-shadow: 
            0 16px 48px rgba(59, 130, 246, 0.4),
            0 8px 24px rgba(0, 0, 0, 0.4),
            inset 0 0 0 1px rgba(255, 255, 255, 0.2),
            0 0 60px rgba(59, 130, 246, 0.2);
        border-color: rgba(59, 130, 246, 0.4);
    }
    
    /* Badges de résultats modernes */
    .detection-badge {
        display: inline-block;
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 50%, #1e40af 100%);
        color: white;
        padding: 14px 32px;
        border-radius: 50px;
        margin: 10px;
        font-weight: 700;
        box-shadow: 
            0 6px 24px rgba(59, 130, 246, 0.5),
            0 2px 8px rgba(0, 0, 0, 0.3),
            inset 0 -2px 8px rgba(0, 0, 0, 0.2),
            inset 0 2px 8px rgba(255, 255, 255, 0.2);
        font-size: 1.1rem;
        border: 2px solid rgba(255, 255, 255, 0.15);
        letter-spacing: 0.05em;
        text-transform: uppercase;
        transition: all 0.3s ease;
        animation: fadeInScale 0.5s ease-out;
    }
    
    @keyframes fadeInScale {
        from {
            opacity: 0;
            transform: scale(0.8);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    .detection-badge:hover {
        transform: scale(1.05);
        box-shadow: 
            0 8px 32px rgba(59, 130, 246, 0.6),
            0 4px 12px rgba(0, 0, 0, 0.4),
            inset 0 -2px 8px rgba(0, 0, 0, 0.2),
            inset 0 2px 8px rgba(255, 255, 255, 0.3);
    }
    
    .confidence-bar-container {
        background: linear-gradient(
            135deg,
            rgba(255, 255, 255, 0.7) 0%,
            rgba(240, 249, 255, 0.8) 100%
        );
        backdrop-filter: blur(15px);
        border-radius: 24px;
        padding: 2rem;
        margin: 1.5rem 0;
        border: 2px solid rgba(59, 130, 246, 0.2);
        box-shadow: 
            0 6px 24px rgba(0, 0, 0, 0.3),
            inset 0 0 0 1px rgba(255, 255, 255, 0.05);
        transition: all 0.3s ease;
        animation: fadeIn 0.5s ease-out;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .confidence-bar-container:hover {
        transform: translateY(-2px);
        box-shadow: 
            0 8px 32px rgba(59, 130, 246, 0.3),
            inset 0 0 0 1px rgba(255, 255, 255, 0.1);
    }
    
    .confidence-bar {
        background: linear-gradient(
            90deg,
            #ef4444 0%,
            #f59e0b 25%,
            #fbbf24 40%,
            #10b981 60%,
            #3b82f6 85%,
            #2563eb 100%
        );
        height: 18px;
        border-radius: 16px;
        margin: 18px 0;
        box-shadow: 
            0 4px 16px rgba(59, 130, 246, 0.5),
            inset 0 2px 4px rgba(255, 255, 255, 0.3),
            inset 0 -2px 4px rgba(0, 0, 0, 0.2);
        position: relative;
        overflow: hidden;
        animation: growWidth 1s ease-out;
    }
    
    @keyframes growWidth {
        from { width: 0; }
    }
    
    .confidence-bar::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 50%;
        background: linear-gradient(
            to bottom,
            rgba(255, 255, 255, 0.4),
            transparent
        );
        border-radius: 16px 16px 0 0;
    }
    
    .confidence-bar::after {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(
            90deg,
            transparent,
            rgba(255,255,255,0.5),
            transparent
        );
        animation: slide 2s infinite;
    }
    
    @keyframes slide {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    /* Statistiques modernes */
    .stats-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 2rem;
        margin: 2.5rem 0;
    }
    
    .stat-item {
        background: linear-gradient(
            135deg,
            rgba(255, 255, 255, 0.85) 0%,
            rgba(240, 249, 255, 0.9) 100%
        );
        backdrop-filter: blur(25px);
        color: #1e293b;
        padding: 2.5rem 2rem;
        border-radius: 24px;
        box-shadow: 
            0 8px 32px rgba(0, 0, 0, 0.3),
            inset 0 0 0 1px rgba(255, 255, 255, 0.1),
            0 4px 16px rgba(59, 130, 246, 0.2);
        border: 2px solid rgba(59, 130, 246, 0.25);
        transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
        text-align: center;
        position: relative;
        overflow: hidden;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .stat-item::before {
        content: "";
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: conic-gradient(
            from 0deg,
            transparent,
            rgba(59, 130, 246, 0.15),
            transparent 30%
        );
        animation: rotate 6s linear infinite;
        opacity: 0;
    }
    
    .stat-item:hover::before {
        opacity: 1;
    }
    
    .stat-item:hover {
        transform: translateY(-10px) scale(1.05);
        border-color: rgba(59, 130, 246, 0.6);
        box-shadow: 
            0 16px 48px rgba(59, 130, 246, 0.5),
            0 8px 24px rgba(0, 0, 0, 0.4),
            inset 0 0 0 1px rgba(255, 255, 255, 0.2),
            0 0 80px rgba(59, 130, 246, 0.3);
    }
    
    .stat-number {
        font-size: clamp(2.5rem, 5vw, 4rem);
        font-weight: 900;
        display: block;
        background: linear-gradient(
            135deg,
            #60a5fa 0%,
            #3b82f6 25%,
            #93c5fd 50%,
            #3b82f6 75%,
            #60a5fa 100%
        );
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.8rem;
        animation: shimmerText 3s linear infinite;
        position: relative;
        z-index: 1;
    }
    
    .stat-label {
        font-size: 1rem;
        opacity: 0.9;
        color: #475569;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        position: relative;
        z-index: 1;
    }
    
    /* Textes dans les cartes */
    .content-card h1, .content-card h2, .content-card h3, 
    .content-card h4, .content-card h5, .content-card h6 {
        color: #1e293b !important;
        font-weight: 700;
    }
    
    .content-card p, .content-card div {
        color: #334155 !important;
    }
    
    /* Animations */
    @keyframes fadeInUp {
        from { 
            opacity: 0; 
            transform: translateY(30px); 
        }
        to { 
            opacity: 1; 
            transform: translateY(0); 
        }
    }
    
    .fade-in-up {
        animation: fadeInUp 0.8s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    /* Responsive Design */
    @media (max-width: 1200px) {
        .main .block-container {
            padding: 1rem;
        }
        
        .stats-container {
            grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
            gap: 1.5rem;
        }
    }
    
    @media (max-width: 768px) {
        .main-header {
            padding: 2rem 1.5rem;
            border-radius: 24px;
            margin-bottom: 1.5rem;
        }
        
        .main-title {
            font-size: 2.5rem;
            margin-bottom: 1rem;
        }
        
        .main-subtitle {
            font-size: 1rem;
        }
        
        .content-card {
            padding: 1.5rem;
            border-radius: 20px;
            margin-bottom: 1.5rem;
        }
        
        .stats-container {
            grid-template-columns: 1fr;
            gap: 1.2rem;
        }
        
        .stat-item {
            padding: 2rem 1.5rem;
        }
        
        .upload-section {
            padding: 2rem 1rem;
            border-radius: 24px;
        }
        
        .stButton>button {
            padding: 14px 28px;
            font-size: 1rem;
        }
        
        .detection-badge {
            padding: 12px 24px;
            font-size: 0.95rem;
            margin: 6px;
        }
        
        .confidence-bar-container {
            padding: 1.5rem;
        }
    }
    
    @media (max-width: 480px) {
        .main .block-container {
            padding: 0.75rem;
        }
        
        .main-header {
            padding: 1.5rem 1rem;
            border-radius: 20px;
        }
        
        .main-title {
            font-size: 2rem;
        }
        
        .content-card {
            padding: 1.2rem;
            border-radius: 16px;
        }
        
        .stat-item {
            padding: 1.5rem 1rem;
        }
        
        .stat-number {
            font-size: 2rem;
        }
        
        .upload-section {
            padding: 1.5rem 1rem;
            border-radius: 20px;
        }
        
        .stButton>button {
            padding: 12px 24px;
            font-size: 0.95rem;
        }
    }
    
    /* Style pour les éléments Streamlit */
    .content-card .stMarkdown, 
    .content-card .stText,
    .content-card .stWarning,
    .content-card .stInfo,
    .content-card .stSuccess {
        color: #334155 !important;
    }
    
    /* File uploader custom */
    [data-testid="stFileUploader"] {
        background: transparent;
    }
    
    [data-testid="stFileUploader"] section {
        border: none;
        background: transparent;
    }
    
    /* Success/Error messages */
    .stSuccess, .stError, .stWarning, .stInfo {
        background: rgba(255, 255, 255, 0.8);
        backdrop-filter: blur(10px);
        border-radius: 12px;
        border: 1px solid rgba(59, 130, 246, 0.2);
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

MODEL_PATH = "models/best.pt"

@st.cache_resource
def load_model(path=MODEL_PATH):
    if not os.path.exists(path):
        return None
    try:
        return YOLO(path)
    except Exception as e:
        st.error(f"Erreur lors du chargement du modèle : {e}")
        return None

model = load_model()

st.markdown("""
<div class="main-header fade-in-up">
    <div class="main-title">🗑️ Détection de Poubelles</div>
    <div class="main-subtitle">Analyse automatique par intelligence artificielle</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
uploaded_img = st.file_uploader(
    "🖼️ Choisir une image",
    type=["jpg", "jpeg", "png"],
    key="main_uploader",
    help="Formats : JPG, JPEG, PNG"
)
st.markdown("<br>", unsafe_allow_html=True)

if uploaded_img:
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Layout principal pour images
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("<div class='content-card fade-in-up'>", unsafe_allow_html=True)
        st.markdown("### 🖼️ Image originale")
        try:
            image = Image.open(uploaded_img).convert("RGB")
            st.image(image, caption="Image source uploadée", use_container_width=True)
        except Exception as e:
            st.error(f"❌ Erreur de chargement: {e}")
            uploaded_img = None
        st.markdown("</div>", unsafe_allow_html=True)

    # Bouton d'analyse
    st.markdown("<br>", unsafe_allow_html=True)
    analyze = st.button(
        "🔍 Analyser", 
        type="primary", 
        use_container_width=True
    )
    st.markdown("<br>", unsafe_allow_html=True)
    
    if analyze:
        if model is None:
            st.error("⚠️ Modèle non disponible")
        else:
            with st.spinner("🔍 Analyse en cours..."):
                # Conversion et prédiction
                img_array = np.array(image)
                
                try:
                    results = model.predict(img_array, conf=0.25, imgsz=640)
                except Exception as e:
                    st.error(f"❌ Erreur d'analyse : {e}")
                    results = None

                if results is None or len(results) == 0:
                    st.warning("🔍 Aucun objet détecté")
                else:
                    r = results[0]

                    # Image annotée
                    try:
                        annotated = r.plot()
                        annotated = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
                    except Exception:
                        annotated = img_array

                    # Affichage résultats dans colonne 2
                    with col2:
                        st.markdown("<div class='content-card fade-in-up'>", unsafe_allow_html=True)
                        st.markdown("### 🎯 Résultat")
                        st.image(annotated, caption="Détections", use_container_width=True)
                        st.markdown("</div>", unsafe_allow_html=True)

                    # Statistiques de détection
                    dets = getattr(r, "boxes", None)
                    if dets is not None and len(dets) > 0:
                        st.markdown("<div class='stats-container fade-in-up'>", unsafe_allow_html=True)
                        st.markdown(f"""
                        <div class="stat-item">
                            <span class="stat-number">{len(dets)}</span>
                            <span class="stat-label">Détections</span>
                        </div>
                        <div class="stat-item">
                            <span class="stat-number">YOLOv8</span>
                            <span class="stat-label">Modèle</span>
                        </div>
                        """, unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)

                    # Détails des détections
                    st.markdown("<div class='content-card fade-in-up'>", unsafe_allow_html=True)
                    st.markdown("### 📊 Détails")
                    
                    if dets is None or len(dets) == 0:
                        st.info("🔍 Aucun objet détecté")
                    else:
                        for i, box in enumerate(dets, start=1):
                            cls_idx = int(box.cls[0])
                            conf = float(box.conf[0])
                            cls_name = model.names[cls_idx] if hasattr(model, "names") else str(cls_idx)
                            
                            # Affichage avec barre de confiance
                            conf_percent = int(conf * 100)
                            st.markdown(f"""
                            <div class="confidence-bar-container">
                                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                                    <span class="detection-badge">🎯 {cls_name.upper()}</span>
                                    <strong style="font-size: 1.4rem; color: #1e40af; font-weight: 700;">{conf_percent}%</strong>
                                </div>
                                <div class="confidence-bar" style="width: {conf_percent}%;"></div>
                                <div style="text-align: center; color: #475569; font-size: 0.95rem; margin-top: 8px; font-weight: 500;">
                                    Confiance
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    st.markdown("</div>", unsafe_allow_html=True)

else:
    # Message d'information
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.info("👆 Choisissez une image pour commencer")
    st.markdown("<br>", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #475569; padding: 2rem 1rem;'>
    <h3 style='color: #1e293b; margin-bottom: 1rem; font-weight: 600;'>🗑️ Détection de Poubelles</h3>
    <p style='font-size: 1rem; margin-bottom: 0.5rem; color: #64748b;'>YOLOv8 & Streamlit</p>
    <p style='font-size: 0.9rem; opacity: 0.8; color: #94a3b8;'>Détection automatique par IA</p>
</div>
""", unsafe_allow_html=True)