import streamlit as st
import requests
import pandas as pd
import json
import time

# Configuration
# Force 8000 to match backend
API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Disease Risk Predictor",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar connection check
with st.sidebar:
    st.markdown("### 🔌 Server Status")
    try:
        health_check = requests.get(f"{API_URL}/health", timeout=2)
        if health_check.status_code == 200:
            st.success(f"🟢 Connected to API: {API_URL}")
        else:
            st.error(f"🔴 API Error: {health_check.status_code}")
    except:
        st.error(f"🔴 API Offline: {API_URL}")
    st.markdown("---")

# 🎨 PREMIUM MEDICAL SAAS UI - Clean & Stable
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@400;500;600;700;800;900&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Clean soft gradient background */
    .stApp {
        background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 40%, #fdf4ff 100%);
    }
    
    /* Premium hero section with clean design */
    .main-header {
        background: linear-gradient(135deg, rgba(139, 92, 246, 0.95) 0%, rgba(196, 181, 253, 0.9) 100%);
        padding: 4.5rem 3rem;
        border-radius: 32px;
        text-align: center;
        margin-bottom: 3rem;
        box-shadow: 
            0 20px 60px rgba(139, 92, 246, 0.15),
            0 10px 30px rgba(196, 181, 253, 0.1);
        position: relative;
        overflow: hidden;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.3);
        animation: fadeInDown 0.8s ease;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Subtle shine effect */
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
        animation: shine 8s ease-in-out infinite;
    }
    
    @keyframes shine {
        0% { left: -100%; }
        50% { left: 100%; }
        100% { left: 100%; }
    }
    
    .main-header h1 {
        color: white;
        font-family: 'Poppins', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -1px;
        text-shadow: 0 2px 20px rgba(0, 0, 0, 0.1);
        position: relative;
        z-index: 1;
    }
    
    .main-header p {
        color: rgba(255, 255, 255, 0.95);
        font-size: 1.3rem;
        margin-top: 1rem;
        font-weight: 500;
        position: relative;
        z-index: 1;
    }
    
    /* Premium glassmorphism cards - Apple Health style */
    .info-card {
        background: rgba(255, 255, 255, 0.65);
        backdrop-filter: blur(14px) saturate(180%);
        -webkit-backdrop-filter: blur(14px) saturate(180%);
        border: 1px solid rgba(255, 255, 255, 0.4);
        border-radius: 24px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(139, 92, 246, 0.08);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    /* Subtle shimmer on hover */
    .info-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 50%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
        transition: left 0.6s ease;
    }
    
    .info-card:hover::before {
        left: 150%;
    }
    
    .info-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 20px 40px rgba(139, 92, 246, 0.12);
        border-color: rgba(196, 181, 253, 0.5);
    }
    
    /* Clean modern buttons - Stripe style */
    .stButton>button {
        background: linear-gradient(135deg, #8B5CF6 0%, #C4B5FD 100%);
        color: white;
        border: none;
        padding: 1rem 3rem;
        border-radius: 14px;
        font-weight: 600;
        font-size: 1.05rem;
        letter-spacing: 0.3px;
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.25);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .stButton>button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
        transition: left 0.5s ease;
    }
    
    .stButton>button:hover::before {
        left: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 32px rgba(139, 92, 246, 0.3);
    }
    
    .stButton>button:active {
        transform: translateY(-1px);
    }
    
    /* Clean input fields - Notion style with DARK text */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input {
        background: #FFFFFF !important;
        backdrop-filter: blur(10px);
        border: 1.5px solid rgba(139, 92, 246, 0.15);
        border-radius: 12px;
        padding: 0.75rem 1rem !important;
        font-size: 15px !important;
        color: #000000 !important;
        font-weight: 600 !important;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(139, 92, 246, 0.04);
        -webkit-text-fill-color: #000000 !important;
        line-height: 1.5 !important;
    }
    
    /* Selectbox wrapper - don't style the outer div */
    .stSelectbox {
        margin-bottom: 1rem;
    }
    
    /* Selectbox control container */
    .stSelectbox [data-baseweb="select"] {
        background: #FFFFFF !important;
        border: 1.5px solid rgba(139, 92, 246, 0.15) !important;
        border-radius: 12px !important;
        box-shadow: 0 2px 8px rgba(139, 92, 246, 0.04) !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
    }
    
    /* Selectbox inner control */
    .stSelectbox [data-baseweb="select"] > div {
        background: #FFFFFF !important;
        border: none !important;
        min-height: 45px !important;
        padding: 0.5rem 1rem !important;
        width: 100% !important;
        display: flex !important;
        align-items: center !important;
    }
    
    /* Indicators container (dropdown arrow) - give it fixed width */
    .stSelectbox [class*="IndicatorsContainer"] {
        flex-shrink: 0 !important;
        width: 40px !important;
    }
    
    /* COMPREHENSIVE DROPDOWN TEXT STYLING - FIXED LAYOUT */
    
    /* Force proper font family and rendering */
    .stSelectbox, .stSelectbox * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
        -webkit-font-smoothing: antialiased !important;
        -moz-osx-font-smoothing: grayscale !important;
        text-rendering: optimizeLegibility !important;
    }
    
    /* Value container - proper sizing */
    .stSelectbox [class*="ValueContainer"] {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-size: 15px !important;
        padding: 0.5rem 0.75rem !important;
        display: flex !important;
        align-items: center !important;
        width: 100% !important;
        flex: 1 !important;
    }
    
    /* Single value - THE MOST IMPORTANT ONE */
    .stSelectbox [class*="singleValue"],
    .stSelectbox [class*="SingleValue"] {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        opacity: 1 !important;
        position: static !important;
        width: 100% !important;
        max-width: 100% !important;
        overflow: visible !important;
        text-overflow: clip !important;
        white-space: nowrap !important;
    }
    
    /* All text inside selectbox */
    .stSelectbox div[data-baseweb="select"] span {
        color: #000000 !important;
        font-weight: 600 !important;
        -webkit-text-fill-color: #000000 !important;
        font-size: 15px !important;
    }
    
    /* Dropdown menu items */
    .stSelectbox [role="option"] {
        color: #000000 !important;
        font-weight: 500 !important;
        background: white !important;
        -webkit-text-fill-color: #000000 !important;
        font-size: 15px !important;
        padding: 0.75rem 1rem !important;
    }
    
    /* Dropdown menu items on hover */
    .stSelectbox [role="option"]:hover {
        color: #000000 !important;
        background: rgba(139, 92, 246, 0.1) !important;
        -webkit-text-fill-color: #000000 !important;
    }
    
    /* Fix for the control element */
    .stSelectbox [class*="control"] {
        background: white !important;
        min-height: 45px !important;
    }
    
    /* Fix for menu */
    .stSelectbox [class*="menu"] {
        background: white !important;
        z-index: 9999 !important;
    }
    
    .stSelectbox [class*="menu"] * {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
    }
    
    /* Input elements */
    .stSelectbox input {
        color: #000000 !important;
        font-weight: 600 !important;
        -webkit-text-fill-color: #000000 !important;
        font-size: 15px !important;
    }
    
    /* All divs and spans - simplified */
    .stSelectbox div, .stSelectbox span {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
    }
    
    .stTextInput>div>div>input:hover,
    .stNumberInput>div>div>input:hover,
    .stSelectbox>div>div>div:hover {
        border-color: rgba(139, 92, 246, 0.3);
        box-shadow: 0 4px 12px rgba(139, 92, 246, 0.08);
    }
    
    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus,
    .stSelectbox>div>div>div:focus {
        background: white;
        border-color: #8B5CF6;
        box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.1);
        outline: none;
        color: #0f172a !important;
    }
    
    /* Darker labels */
    label {
        color: #1e293b !important;
        font-weight: 700 !important;
        font-size: 0.9rem !important;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        transition: all 0.3s ease;
    }
    
    label:hover {
        color: #8B5CF6 !important;
    }
    
    /* Clean typography - Inter font system with DARK text */
    h1, h2, h3 {
        color: #0f172a !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 700 !important;
        animation: fadeIn 0.6s ease;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    h2 {
        color: #1e293b !important;
        font-size: 2rem;
    }
    
    h3 {
        color: #1e293b !important;
        font-size: 1.3rem;
        font-weight: 600 !important;
    }
    
    p {
        color: #1e293b;
        line-height: 1.7;
        font-weight: 500;
    }
    
    /* Make all body text darker */
    .stMarkdown, .stText {
        color: #0f172a !important;
    }
    
    /* Card text darker */
    .info-card h3 {
        color: #0f172a !important;
        font-weight: 700 !important;
    }
    
    .info-card p {
        color: #334155 !important;
        font-weight: 500 !important;
    }
    
    /* Modern tabs - Linear style with DARK text */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        padding: 0.8rem;
        border-radius: 16px;
        box-shadow: 0 4px 16px rgba(139, 92, 246, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.4);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 12px;
        padding: 0.8rem 2rem;
        color: #1e293b;
        font-weight: 700;
        font-size: 0.95rem;
        transition: all 0.3s ease;
        border: none;
    }
    
    .stTabs [aria-selected="true"] {
        background: white;
        color: #0f172a;
        box-shadow: 0 4px 12px rgba(139, 92, 246, 0.15);
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255, 255, 255, 0.5);
        color: #0f172a;
    }
    
    /* Clean metrics - Apple Health style with DARK text */
    [data-testid="stMetricValue"] {
        color: #0f172a;
        font-family: 'Poppins', sans-serif;
        font-size: 2.5rem;
        font-weight: 800;
    }
    
    [data-testid="stMetricLabel"] {
        color: #1e293b;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-size: 0.85rem;
        font-weight: 700;
    }
    
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.65);
        backdrop-filter: blur(14px);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid rgba(255, 255, 255, 0.4);
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.08);
        transition: all 0.3s ease;
    }
    
    [data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 32px rgba(139, 92, 246, 0.12);
    }
    
    /* Clean tables */
    .stDataFrame {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.4);
        background: rgba(255, 255, 255, 0.65);
        backdrop-filter: blur(14px);
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.08);
    }
    
    .stDataFrame:hover {
        box-shadow: 0 12px 32px rgba(139, 92, 246, 0.12);
    }
    
    .stDataFrame thead th {
        background: linear-gradient(135deg, #8B5CF6, #C4B5FD) !important;
        color: white !important;
        font-weight: 600 !important;
        padding: 1rem !important;
    }
    
    .stDataFrame tbody tr:hover {
        background: rgba(139, 92, 246, 0.04) !important;
    }
    
    /* Subtle divider */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(139, 92, 246, 0.2), transparent);
        margin: 2.5rem 0;
    }
    
    /* Clean expanders with DARK text */
    .stExpander {
        background: rgba(255, 255, 255, 0.65);
        backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.4);
        border-radius: 16px;
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.08);
        transition: all 0.3s ease;
    }
    
    .stExpander:hover {
        box-shadow: 0 12px 32px rgba(139, 92, 246, 0.12);
    }
    
    .stExpander summary {
        font-weight: 700;
        color: #0f172a;
        font-size: 1rem;
    }
    
    .stExpander summary:hover {
        color: #8B5CF6;
    }
    
    /* Soft alert boxes */
    .stInfo, .stSuccess, .stError, .stWarning {
        border-radius: 14px;
        padding: 1.2rem;
        border: 1px solid;
        backdrop-filter: blur(10px);
    }
    
    .stInfo {
        background: rgba(238, 242, 255, 0.8);
        border-color: rgba(139, 92, 246, 0.3);
    }
    
    .stSuccess {
        background: rgba(236, 253, 245, 0.8);
        border-color: rgba(167, 243, 208, 0.5);
    }
    
    .stError {
        background: rgba(254, 242, 242, 0.8);
        border-color: rgba(239, 68, 68, 0.3);
    }
    
    .stWarning {
        background: rgba(255, 251, 235, 0.8);
        border-color: rgba(245, 158, 11, 0.3);
    }
    
    /* File uploader */
    .stFileUploader {
        background: rgba(255, 255, 255, 0.65);
        backdrop-filter: blur(14px);
        border: 2px dashed rgba(139, 92, 246, 0.3);
        border-radius: 16px;
        padding: 2rem;
        transition: all 0.3s ease;
    }
    
    .stFileUploader:hover {
        border-color: rgba(139, 92, 246, 0.5);
        background: rgba(255, 255, 255, 0.8);
    }
    
    /* Clean sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, 
            rgba(248, 250, 252, 0.95) 0%, 
            rgba(238, 242, 255, 0.95) 100%
        );
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255, 255, 255, 0.4);
        box-shadow: 2px 0 20px rgba(139, 92, 246, 0.05);
    }
    
    /* Minimal scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(248, 250, 252, 0.5);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: rgba(139, 92, 246, 0.3);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(139, 92, 246, 0.5);
    }
    
    /* Download button */
    .stDownloadButton>button {
        background: linear-gradient(135deg, #A7F3D0, #7DD3FC) !important;
        color: #1e293b !important;
    }
    
    .stDownloadButton>button:hover {
        transform: translateY(-3px) !important;
    }
</style>
""", unsafe_allow_html=True)

def get_model_info():
    try:
        response = requests.get(f"{API_URL}/model_info", timeout=5)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return None

def check_health():
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def show_home():
    st.markdown("""
        <div class="main-header">
            <h1>🧬 Disease Risk Prediction System</h1>
            <p>AI-Powered Genetic Analysis Platform</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 🎯 Disease Detection Capabilities")
        diseases = [
            ("Leigh Syndrome", "Rare mitochondrial disorder affecting the nervous system"),
            ("Mitochondrial Myopathy", "Muscle weakness from mitochondrial dysfunction"),
            ("Cystic Fibrosis", "Genetic disorder affecting lungs and digestive system"),
            ("Tay-Sachs", "Rare genetic disorder destroying nerve cells"),
            ("Hemochromatosis", "Iron overload affecting multiple organs"),
            ("Alzheimer's Disease", "Progressive neurodegenerative disorder")
        ]
        
        for disease, desc in diseases:
            st.markdown(f"""
                <div class="info-card">
                    <h3 style="margin:0; font-size: 1.2rem; color: #6366f1;">🧬 {disease}</h3>
                    <p style="margin: 0.5rem 0 0 0; color: #64748b; font-size: 0.9rem;">{desc}</p>
                </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 📊 System Stats")
        
        metrics = [
            ("6", "Diseases", "🎯"),
            ("AI", "Powered", "🤖"),
            ("100%", "Secure", "🔒"),
            ("Real-time", "Analysis", "⚡")
        ]
        
        for value, label, icon in metrics:
            st.markdown(f"""
                <div class="info-card" style="text-align: center; padding: 1.25rem;">
                    <div style="font-size: 1.75rem;">{icon}</div>
                    <h3 style="margin: 0.5rem 0; font-size: 1.75rem; color: #6366f1;">{value}</h3>
                    <p style="margin: 0; color: #64748b; font-size: 0.9rem;">{label}</p>
                </div>
            """, unsafe_allow_html=True)

def show_predict(model_info):
    st.markdown("""
        <div class="main-header">
            <h1>🔬 Patient Risk Assessment</h1>
            <p>Enter patient information for AI-powered analysis</p>
        </div>
    """, unsafe_allow_html=True)
    
    if not model_info:
        st.error("⚠️ Unable to connect to AI backend. Please ensure the API is running.")
        return

    numeric_features = model_info.get("numeric_features", [])
    categorical_features = model_info.get("categorical_features", [])
    
    if not numeric_features and not categorical_features:
        st.error("No features available from model")
        return

    # ── TASK 4: Guidance box for the doctor ──
    st.info("""
    **How to fill this form:**
    Enter values directly from the patient's diagnostic reports:
    - **Haematology values** → from CBC (Complete Blood Count) report
    - **Lactate/Pyruvate ratio** → from metabolic blood panel report
    - **Enzyme activity** → from lysosomal enzyme assay report
    - **CFTR score** → from genetic mutation panel report
    - **Vital signs** → from clinical examination record
    - **Symptom severity** → assessed by the attending physician
    - **Genetic history** → from genetic counselling or DNA test report
    """)

    # ══════════════════════════════════════════════════════════════════
    # 🆕 NEW FEATURE: Document Upload & Auto-Fill
    # ══════════════════════════════════════════════════════════════════
    st.markdown("---")
    st.markdown("### 📤 Smart Document Upload")
    
    uploaded_file = st.file_uploader(
        "Choose a medical report file",
        type=['pdf', 'jpg', 'jpeg', 'png'],
        help="Upload CBC report, metabolic panel, or any medical document",
        key="medical_report_upload"
    )
    
    if uploaded_file is not None:
        st.success(f"✅ File uploaded: {uploaded_file.name}")
        
        if st.button("🔍 Extract Values from Report", type="primary", use_container_width=True):
            with st.spinner("🤖 AI is analyzing your document..."):
                try:
                    # Import the extractor
                    import sys
                    import os
                    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
                    from document_extractor import get_extractor
                    
                    # Read file bytes
                    file_bytes = uploaded_file.read()
                    
                    # Extract values
                    extractor = get_extractor()
                    extracted_values, extracted_text, confidence = extractor.extract_from_file(
                        file_bytes, uploaded_file.name
                    )
                    
                    if extracted_values:
                        st.success(f"✅ Extracted {len(extracted_values)} values (Confidence: {confidence:.0%})")
                        
                        # Display extracted values
                        st.markdown("#### 📊 Extracted Values:")
                        cols = st.columns(2)
                        field_mapping = extractor.get_field_mapping()
                        
                        for idx, (field, value) in enumerate(extracted_values.items()):
                            with cols[idx % 2]:
                                display_name = field_mapping.get(field, field)
                                st.metric(display_name, value)
                        
                        # Store in session state for auto-fill
                        st.session_state['extracted_values'] = extracted_values
                        st.session_state['extraction_confidence'] = confidence
                        st.session_state['extraction_timestamp'] = time.time()  # Add timestamp to force refresh
                        
                        st.success("✅ **Form will auto-fill on next page load!** Scroll down to review the populated fields.")
                        st.info("🔄 **Reloading page to apply extracted values...**")
                        time.sleep(1)
                        st.rerun()  # Trigger reload to apply values
                        
                        # Show extracted text preview
                        with st.expander("📄 View Extracted Text"):
                            st.text_area("Raw Text", extracted_text[:1000], height=200, disabled=True)
                    else:
                        st.warning("⚠️ No medical values found in the document. Please check the file quality or enter values manually.")
                        
                except Exception as e:
                    st.error(f"❌ Error processing document: {str(e)}")
                    st.info("💡 Tip: Ensure the document is clear and contains medical test results")
    
    
    st.markdown("---")

    # ── Clinical label mapping (display only — keys stay the same) ──
    clinical_labels = {
        "Test 1": "Haemoglobin Level (g/dL)",
        "Test 2": "White Blood Cell Count (×10³/μL)",
        "Test 3": "Lactate / Pyruvate Ratio (mmol/L)",
        "Test 4": "Lysosomal Enzyme Activity (nmol/min/mL)",
        "Test 5": "CFTR Gene Mutation Score (index 0–1)",
        "Blood cell count (mcL)": "Blood Cell Count (cells/μL)",
        "Blood test result": "Overall Blood Test Interpretation",
        "Genes in mother's side": "Maternal Gene Mutation Detected",
        "Inherited from father": "Paternal Inheritance Confirmed",
        "History of anomalies in previous pregnancies": "Family History of Genetic Anomalies",
        "Maternal gene": "Maternal Gene Type Identified",
        "Patient Age": "Patient Age (years)",
        "Respiratory Rate (breaths/min)": "Respiration Rate (breaths/min)",
        "Heart Rate (rates/min)": "Heart Rate (beats/min)",
        "Symptom 1": "Muscle Weakness / Hypotonia",
        "Symptom 2": "Developmental Delay",
        "Symptom 3": "Seizure History",
        "Symptom 4": "Respiratory Difficulty",
        "Symptom 5": "Chronic Fatigue / Exercise Intolerance",
    }

    # ── Symptom severity maps (TASK 2) ──
    symptom_maps = {
        "Symptom 1": {
            "Not present": 0.0,
            "Mild — noticeable but functional": 0.33,
            "Moderate — affects daily tasks": 0.66,
            "Severe — non-functional / bedridden": 1.0,
        },
        "Symptom 2": {
            "Age-appropriate development": 0.0,
            "Mild — slightly behind milestones": 0.33,
            "Moderate — 2 or more milestones missed": 0.66,
            "Severe — non-verbal or immobile": 1.0,
        },
        "Symptom 3": {
            "No seizures reported": 0.0,
            "Single episode — febrile or isolated": 0.33,
            "Recurring — controlled with medication": 0.66,
            "Frequent — drug-resistant": 1.0,
        },
        "Symptom 4": {
            "Normal breathing": 0.0,
            "Mild — occasional shortness of breath": 0.33,
            "Moderate — requires clinical intervention": 0.66,
            "Severe — ventilator or O2 dependent": 1.0,
        },
        "Symptom 5": {
            "No fatigue reported": 0.0,
            "Mild — tires faster than peers": 0.33,
            "Moderate — limits physical activity": 0.66,
            "Severe — minimal exertion causes exhaustion": 1.0,
        },
    }

    symptom_captions = {
        "Symptom 1": "Assessed during physical exam. Relevant for: Leigh syndrome, Mitochondrial myopathy",
        "Symptom 2": "Based on developmental milestone assessment. Relevant for: Tay-Sachs, Leigh syndrome",
        "Symptom 3": "From patient history or EEG findings. Relevant for: Tay-Sachs, Gaucher disease, Leigh syndrome",
        "Symptom 4": "From pulmonary function test or clinical observation. Relevant for: Cystic Fibrosis, Mitochondrial myopathy",
        "Symptom 5": "Self-reported or caregiver-reported. Relevant for: Mitochondrial myopathy, Leigh syndrome",
    }

    # Track the human-readable symptom selections for the report
    symptom_selections = {}

    current_numeric = list(numeric_features)
    current_categorical = list(categorical_features)
    input_data = {}

    # Initialize all with defaults
    default_values = {}
    for feature in numeric_features:
        # Set appropriate defaults for specific fields
        if feature == "Mother's age":
            default_values[feature] = 25.0
        elif feature == "Father's age":
            default_values[feature] = 30.0
        elif feature == "Patient Age":
            default_values[feature] = 0.0
        elif feature == "Test 1":
            default_values[feature] = 13.5
        elif feature == "Test 2":
            default_values[feature] = 7.0
        elif feature == "Test 3":
            default_values[feature] = 1.2
        elif feature == "Test 4":
            default_values[feature] = 45.0
        elif feature == "Test 5":
            default_values[feature] = 0.1
        else:
            default_values[feature] = 0.0
    for feature in categorical_features:
        # Special defaults for specific fields
        if feature == "Genetic Disorder":
            default_values[feature] = "Mitochondrial genetic inheritance disorders"
        elif feature == "Respiratory Rate (breaths/min)":
            default_values[feature] = "Normal (30-60)"
        elif feature == "Heart Rate (rates/min":
            default_values[feature] = "Normal"
        elif feature == "Status":
            default_values[feature] = "Alive"
        elif feature == "Place of birth":
            default_values[feature] = "Institute"
        elif feature == "Follow-up":
            default_values[feature] = "High"
        elif feature == "Birth defects":
            default_values[feature] = "Singular"
        elif feature == "Gender":
            default_values[feature] = "Male"
        elif feature == "Blood test result":
            default_values[feature] = "normal"
        else:
            default_values[feature] = "No"
    
    # ══════════════════════════════════════════════════════════════════
    # 🆕 Apply extracted values if available (AUTOMATIC - NO BUTTON NEEDED)
    # ══════════════════════════════════════════════════════════════════
    
    if 'extracted_values' in st.session_state and st.session_state['extracted_values']:
        extracted = st.session_state['extracted_values']
        st.success(f"✅ **Auto-filled {len(extracted)} fields from uploaded document**")
        
        # Show what was extracted in a nice format
        with st.expander("📋 View Extracted Values", expanded=True):
            cols = st.columns(2)
            for idx, (field, value) in enumerate(extracted.items()):
                with cols[idx % 2]:
                    st.write(f"✓ **{field}** = {value}")
            
            # Add button to clear extracted values
            if st.button("🗑️ Clear Extracted Values", key="clear_extracted"):
                del st.session_state['extracted_values']
                if 'extraction_confidence' in st.session_state:
                    del st.session_state['extraction_confidence']
                if 'extraction_timestamp' in st.session_state:
                    del st.session_state['extraction_timestamp']
                st.rerun()
        
        # Apply extracted values to default_values (override defaults with extracted values)
        for field, value in extracted.items():
            if field in default_values or field in numeric_features or field in categorical_features:
                default_values[field] = value
        
        st.info("📝 **Scroll down to see the auto-filled form fields below**")
        st.warning("⚠️ **If fields are not updating**: Try clearing extracted values above and re-uploading the document.")
    
    # Copy default_values to input_data for initial form rendering
    input_data = default_values.copy()
    
    # Use timestamp in keys to force widget refresh when new values are extracted
    key_suffix = f"_{int(st.session_state.get('extraction_timestamp', 0))}"

    with st.form("prediction_form"):
        st.markdown("### 📋 Patient Data Entry")

        # ════════════════════════════════════════════
        # Section 1: Patient Information
        # ════════════════════════════════════════════
        st.subheader("👤 Section 1: Patient Information")
        st.divider()
        col1, col2 = st.columns(2)

        with col1:
            if "Patient Age" in current_numeric:
                default_age = int(default_values.get("Patient Age", 0))
                input_data["Patient Age"] = st.number_input(
                    "Patient Age (years)", min_value=0, max_value=120, step=1, value=default_age, key=f"sec1_age{key_suffix}"
                )
        with col2:
            if "Gender" in current_categorical:
                default_gender = default_values.get("Gender", "Male")
                gender_options = ["Male", "Female", "Ambiguous"]
                gender_index = gender_options.index(default_gender) if default_gender in gender_options else 0
                input_data["Gender"] = st.selectbox(
                    "Gender", gender_options, index=gender_index, key=f"sec1_gender{key_suffix}"
                )

        # ════════════════════════════════════════════
        # Section 2: Haematology Panel
        # ════════════════════════════════════════════
        st.subheader("🩸 Section 2: Haematology Panel")
        st.caption("From CBC (Complete Blood Count) report")
        st.divider()
        col1, col2 = st.columns(2)

        with col1:
            if "Test 1" in current_numeric:
                default_test1 = float(default_values.get("Test 1", 13.5))
                # Show indicator if value was extracted
                label = "Haemoglobin Level (g/dL)"
                if 'extracted_values' in st.session_state and "Test 1" in st.session_state.get('extracted_values', {}):
                    label = "✨ Haemoglobin Level (g/dL) (auto-filled)"
                input_data["Test 1"] = st.number_input(
                    label, min_value=0.0, max_value=25.0, step=0.1, value=default_test1, key=f"sec2_test1{key_suffix}"
                )
                st.caption("Normal range: 12.0 – 17.5 g/dL  |  Detects: anaemia linked to Leigh syndrome, Mitochondrial myopathy")

            if "Blood cell count (mcL)" in current_numeric:
                default_bcc = float(default_values.get("Blood cell count (mcL)", 0.0))
                input_data["Blood cell count (mcL)"] = st.number_input(
                    "Blood Cell Count (cells/μL)", min_value=0.0, max_value=10000000.0, step=100.0, value=default_bcc, key=f"sec2_bcc{key_suffix}"
                )
                st.caption("From CBC report — total RBC/platelet count")

        with col2:
            if "Test 2" in current_numeric:
                default_test2 = float(default_values.get("Test 2", 7.0))
                input_data["Test 2"] = st.number_input(
                    "White Blood Cell Count (×10³/μL)", min_value=0.0, max_value=50.0, step=0.1, value=default_test2, key=f"sec2_test2{key_suffix}"
                )
                st.caption("Normal range: 4.5 – 11.0 ×10³/μL  |  Detects: immune anomalies in metabolic disorders")

            if "Blood test result" in current_categorical:
                default_btr = default_values.get("Blood test result", "normal")
                # Map extracted value to display value
                btr_map = {"normal": "Normal", "slightly abnormal": "Slightly Abnormal", "abnormal": "Abnormal", "inconclusive": "Inconclusive"}
                btr_options = ["Normal", "Slightly Abnormal", "Abnormal", "Inconclusive"]
                default_btr_display = btr_map.get(default_btr.lower() if isinstance(default_btr, str) else "normal", "Normal")
                btr_index = btr_options.index(default_btr_display) if default_btr_display in btr_options else 0
                _btr_display = st.selectbox(
                    "Overall Blood Test Interpretation",
                    btr_options,
                    index=btr_index,
                    key=f"sec2_btr{key_suffix}"
                )
                # Model was trained with lowercase values
                input_data["Blood test result"] = _btr_display.lower()

        # ════════════════════════════════════════════
        # Section 3: Metabolic & Enzyme Panel
        # ════════════════════════════════════════════
        st.subheader("🧪 Section 3: Metabolic & Enzyme Panel")
        st.caption("From enzyme assay + metabolic screening report")
        st.divider()
        col1, col2 = st.columns(2)

        with col1:
            if "Test 3" in current_numeric:
                default_test3 = float(default_values.get("Test 3", 1.2))
                input_data["Test 3"] = st.number_input(
                    "Lactate / Pyruvate Ratio (mmol/L)", min_value=0.0, max_value=30.0, step=0.1, value=default_test3, key=f"sec3_test3{key_suffix}"
                )
                st.caption("Normal range: 0.5 – 2.2 mmol/L  |  Detects: mitochondrial dysfunction — critical marker for Leigh syndrome")

            if "Test 5" in current_numeric:
                default_test5 = float(default_values.get("Test 5", 0.1))
                input_data["Test 5"] = st.number_input(
                    "CFTR Gene Mutation Score (index 0–1)", min_value=0.0, max_value=1.0, step=0.01, value=default_test5, key=f"sec3_test5{key_suffix}"
                )
                st.caption("Normal range: 0.0 – 0.2  |  Detects: CFTR mutations — primary marker for Cystic Fibrosis")

        with col2:
            if "Test 4" in current_numeric:
                default_test4 = float(default_values.get("Test 4", 45.0))
                input_data["Test 4"] = st.number_input(
                    "Lysosomal Enzyme Activity (nmol/min/mL)", min_value=0.0, max_value=200.0, step=0.5, value=default_test4, key=f"sec3_test4{key_suffix}"
                )
                st.caption("Normal range: 10.0 – 80.0 nmol/min/mL  |  Detects: enzyme deficiency in Tay-Sachs, Gaucher disease")

        # ════════════════════════════════════════════
        # Section 4: Vital Signs & General Health
        # ════════════════════════════════════════════
        st.subheader("🩺 Section 4: Vital Signs & General Health")
        st.caption("From clinical examination and patient history")
        st.divider()
        col1, col2 = st.columns(2)

        with col1:
            if "Respiratory Rate (breaths/min)" in current_categorical:
                default_resp = default_values.get("Respiratory Rate (breaths/min)", "Normal (30-60)")
                resp_options = ["Normal (30-60)", "Tachypnea"]
                resp_index = resp_options.index(default_resp) if default_resp in resp_options else 0
                # Show indicator if value was extracted
                label = "Respiratory Rate"
                if 'extracted_values' in st.session_state and "Respiratory Rate (breaths/min)" in st.session_state.get('extracted_values', {}):
                    label = "✨ Respiratory Rate (auto-filled)"
                input_data["Respiratory Rate (breaths/min)"] = st.selectbox(
                    label, resp_options, index=resp_index, key=f"sec4_resp{key_suffix}"
                )
                st.caption("Normal (30-60 breaths/min) | Tachypnea = elevated breathing rate")

            if "Status" in current_categorical:
                default_status = default_values.get("Status", "Alive")
                status_options = ["Alive", "Deceased"]
                status_index = status_options.index(default_status) if default_status in status_options else 0
                input_data["Status"] = st.selectbox(
                    "Patient Status", status_options, index=status_index, key=f"sec4_status{key_suffix}"
                )
                st.caption("Current vital status of the patient")

            if "Place of birth" in current_categorical:
                default_pob = default_values.get("Place of birth", "Institute")
                pob_options = ["Institute", "Home"]
                pob_index = pob_options.index(default_pob) if default_pob in pob_options else 0
                input_data["Place of birth"] = st.selectbox(
                    "Place of Birth", pob_options, index=pob_index, key=f"sec4_birthplace{key_suffix}"
                )
                st.caption("Location where the patient was born")

            if "Folic acid" in current_categorical:
                default_folic = default_values.get("Folic acid", "No")
                folic_options = ["Yes", "No", "Unknown"]
                folic_index = folic_options.index(default_folic) if default_folic in folic_options else 1
                input_data["Folic acid"] = st.selectbox(
                    "Folic Acid Supplementation", folic_options, index=folic_index, key=f"sec4_folic{key_suffix}"
                )
                st.caption("Maternal folic acid supplementation during pregnancy")

            if "IVF" in current_categorical:
                default_ivf = default_values.get("IVF", "No")
                ivf_options = ["Yes", "No", "Unknown"]
                ivf_index = ivf_options.index(default_ivf) if default_ivf in ivf_options else 1
                input_data["IVF"] = st.selectbox(
                    "IVF Conception", ivf_options, index=ivf_index, key=f"sec4_ivf{key_suffix}"
                )
                st.caption("Was the patient conceived via IVF?")

        with col2:
            if "Heart Rate (rates/min" in current_categorical:
                default_hr = default_values.get("Heart Rate (rates/min", "Normal")
                hr_options = ["Normal", "Tachycardia"]
                hr_index = hr_options.index(default_hr) if default_hr in hr_options else 0
                input_data["Heart Rate (rates/min"] = st.selectbox(
                    "Heart Rate", hr_options, index=hr_index, key=f"sec4_hr{key_suffix}"
                )
                st.caption("Normal = 60-100 bpm | Tachycardia = >100 bpm")

            if "Parental consent" in current_categorical:
                default_consent = default_values.get("Parental consent", "Yes")
                consent_options = ["Yes", "No"]
                consent_index = consent_options.index(default_consent) if default_consent in consent_options else 0
                input_data["Parental consent"] = st.selectbox(
                    "Parental Consent Obtained", consent_options, index=consent_index, key=f"sec4_consent{key_suffix}"
                )
                st.caption("Consent for treatment/data usage")

            if "Follow-up" in current_categorical:
                default_followup = default_values.get("Follow-up", "High")
                followup_options = ["High", "Low"]
                followup_index = followup_options.index(default_followup) if default_followup in followup_options else 0
                input_data["Follow-up"] = st.selectbox(
                    "Follow-up Priority", followup_options, index=followup_index, key=f"sec4_followup{key_suffix}"
                )
                st.caption("Clinician-assigned follow-up urgency level")

            if "Birth defects" in current_categorical:
                default_bd = default_values.get("Birth defects", "Singular")
                bd_options = ["Multiple", "Singular"]
                bd_index = bd_options.index(default_bd) if default_bd in bd_options else 1
                input_data["Birth defects"] = st.selectbox(
                    "Birth Defects", bd_options, index=bd_index, key=f"sec4_birthdefects{key_suffix}"
                )
                st.caption("Number/type of birth defects observed")

        # ════════════════════════════════════════════
        # Section 5: Genetic & Family History
        # ════════════════════════════════════════════
        st.subheader("🧬 Section 5: Genetic & Family History")
        st.caption("From genetic screening + family history form")
        st.divider()
        col1, col2 = st.columns(2)

        with col1:
            if "Mother's age" in current_numeric:
                default_mother_age = int(default_values.get("Mother's age", 25))
                input_data["Mother's age"] = st.number_input(
                    "Mother's Age (years)", min_value=10, max_value=60, step=1, value=default_mother_age, key=f"sec5_mother_age{key_suffix}"
                )
                st.caption("Age of mother at patient's birth")

            if "Genes in mother's side" in current_categorical:
                default_maternal_mut = default_values.get("Genes in mother's side", "No")
                maternal_mut_options = ["Yes", "No"]
                maternal_mut_index = maternal_mut_options.index(default_maternal_mut) if default_maternal_mut in maternal_mut_options else 1
                input_data["Genes in mother's side"] = st.selectbox(
                    "Maternal Gene Mutation Detected", maternal_mut_options, index=maternal_mut_index, key=f"sec5_maternal_mut{key_suffix}"
                )
                st.caption("From maternal genetic screening panel report")

            if "History of anomalies in previous pregnancies" in current_categorical:
                default_hist_anom = default_values.get("History of anomalies in previous pregnancies", "No")
                hist_anom_options = ["Yes", "No"]
                hist_anom_index = hist_anom_options.index(default_hist_anom) if default_hist_anom in hist_anom_options else 1
                input_data["History of anomalies in previous pregnancies"] = st.selectbox(
                    "Family History of Genetic Anomalies", hist_anom_options, index=hist_anom_index, key=f"sec5_hist_anom{key_suffix}"
                )
                st.caption("Self-reported or from family medical history form")

            if "Folic acid details (peri-conceptional)" in current_categorical:
                default_folic_peri = default_values.get("Folic acid details (peri-conceptional)", "No")
                folic_peri_options = ["Yes", "No"]
                folic_peri_index = folic_peri_options.index(default_folic_peri) if default_folic_peri in folic_peri_options else 1
                input_data["Folic acid details (peri-conceptional)"] = st.selectbox(
                    "Folic Acid Supplementation (peri-conceptional)", folic_peri_options, index=folic_peri_index, key=f"sec5_folic{key_suffix}"
                )
                st.caption("Maternal folic acid intake around conception")

            if "H/O serious maternal illness" in current_categorical:
                default_maternal_ill = default_values.get("H/O serious maternal illness", "No")
                maternal_ill_options = ["Yes", "No"]
                maternal_ill_index = maternal_ill_options.index(default_maternal_ill) if default_maternal_ill in maternal_ill_options else 1
                input_data["H/O serious maternal illness"] = st.selectbox(
                    "History of Serious Maternal Illness", maternal_ill_options, index=maternal_ill_index, key=f"sec5_maternal_ill{key_suffix}"
                )
                st.caption("Any serious illness during pregnancy or before")

            if "Assisted conception IVF/ART" in current_categorical:
                default_ivf_art = default_values.get("Assisted conception IVF/ART", "No")
                ivf_art_options = ["Yes", "No"]
                ivf_art_index = ivf_art_options.index(default_ivf_art) if default_ivf_art in ivf_art_options else 1
                input_data["Assisted conception IVF/ART"] = st.selectbox(
                    "Assisted Conception (IVF/ART)", ivf_art_options, index=ivf_art_index, key=f"sec5_ivf{key_suffix}"
                )
                st.caption("Was the patient conceived via IVF or ART?")

        with col2:
            if "Father's age" in current_numeric:
                default_father_age = int(default_values.get("Father's age", 30))
                input_data["Father's age"] = st.number_input(
                    "Father's Age (years)", min_value=10, max_value=80, step=1, value=default_father_age, key=f"sec5_father_age{key_suffix}"
                )
                st.caption("Age of father at patient's birth")

            if "Inherited from father" in current_categorical:
                default_paternal = default_values.get("Inherited from father", "No")
                paternal_options = ["Yes", "No"]
                paternal_index = paternal_options.index(default_paternal) if default_paternal in paternal_options else 1
                input_data["Inherited from father"] = st.selectbox(
                    "Paternal Inheritance Confirmed", paternal_options, index=paternal_index, key=f"sec5_paternal{key_suffix}"
                )
                st.caption("From paternal genetic history or DNA test report")

            if "Maternal gene" in current_categorical:
                default_maternal_gene = default_values.get("Maternal gene", "No")
                maternal_gene_options = ["Yes", "No", "Not Applicable"]
                maternal_gene_index = maternal_gene_options.index(default_maternal_gene) if default_maternal_gene in maternal_gene_options else 1
                input_data["Maternal gene"] = st.selectbox(
                    "Maternal Gene Type Identified",
                    maternal_gene_options,
                    index=maternal_gene_index,
                    key=f"sec5_maternal_gene{key_suffix}"
                )

            if "Paternal gene" in current_categorical:
                default_paternal_gene = default_values.get("Paternal gene", "No")
                paternal_gene_options = ["Yes", "No", "Not Applicable"]
                paternal_gene_index = paternal_gene_options.index(default_paternal_gene) if default_paternal_gene in paternal_gene_options else 1
                input_data["Paternal gene"] = st.selectbox(
                    "Paternal Gene Type Identified",
                    paternal_gene_options,
                    index=paternal_gene_index,
                    key=f"sec5_paternal_gene{key_suffix}"
                )
                st.caption("From paternal genetic screening panel report")

            if "H/O radiation exposure (x-ray)" in current_categorical:
                default_radiation = default_values.get("H/O radiation exposure (x-ray)", "No")
                radiation_options = ["No", "Yes", "Not applicable", "-"]
                radiation_index = radiation_options.index(default_radiation) if default_radiation in radiation_options else 0
                input_data["H/O radiation exposure (x-ray)"] = st.selectbox(
                    "H/O Radiation Exposure (X-Ray)", radiation_options, index=radiation_index, key=f"sec5_radiation{key_suffix}"
                )
                st.caption("Maternal radiation exposure during pregnancy")

            if "H/O substance abuse" in current_categorical:
                default_substance = default_values.get("H/O substance abuse", "No")
                substance_options = ["No", "Yes", "Not applicable", "-"]
                substance_index = substance_options.index(default_substance) if default_substance in substance_options else 0
                input_data["H/O substance abuse"] = st.selectbox(
                    "H/O Substance Abuse", substance_options, index=substance_index, key=f"sec5_substance{key_suffix}"
                )
                st.caption("Maternal substance use history")

            if "No. of previous abortion" in current_numeric:
                default_abort = int(default_values.get("No. of previous abortion", 0))
                input_data["No. of previous abortion"] = st.number_input(
                    "No. of Previous Abortions", min_value=0, max_value=10, step=1, value=default_abort, key=f"sec5_abort{key_suffix}"
                )

            if "Birth asphyxia" in current_categorical:
                default_asphyxia = default_values.get("Birth asphyxia", "No")
                asphyxia_options = ["Yes", "No", "No record"]
                asphyxia_index = asphyxia_options.index(default_asphyxia) if default_asphyxia in asphyxia_options else 1
                input_data["Birth asphyxia"] = st.selectbox(
                    "Birth Asphyxia", asphyxia_options, index=asphyxia_index, key=f"sec5_asphyxia{key_suffix}"
                )
                st.caption("Oxygen deprivation at birth")

            if "Autopsy shows birth defect (if applicable)" in current_categorical:
                default_autopsy = default_values.get("Autopsy shows birth defect (if applicable)", "Not applicable")
                autopsy_options = ["Yes", "No", "Not applicable"]
                autopsy_index = autopsy_options.index(default_autopsy) if default_autopsy in autopsy_options else 2
                input_data["Autopsy shows birth defect (if applicable)"] = st.selectbox(
                    "Autopsy Shows Birth Defect", autopsy_options, index=autopsy_index, key=f"sec5_autopsy{key_suffix}"
                )

            if "White Blood cell count (thousand per microliter)" in current_numeric:
                default_wbc_ext = float(default_values.get("White Blood cell count (thousand per microliter)", 7.0))
                input_data["White Blood cell count (thousand per microliter)"] = st.number_input(
                    "Extended WBC Count (×10³/μL)", min_value=0.0, max_value=100.0, step=0.1, value=default_wbc_ext,
                    key=f"sec5_wbc{key_suffix}"
                )
                st.caption("Normal range: 4.5 – 11.0 ×10³/μL")

            if "Genetic Disorder" in current_categorical:
                default_genetic_disorder = default_values.get("Genetic Disorder", "Mitochondrial genetic inheritance disorders")
                genetic_disorder_options = [
                    "Mitochondrial genetic inheritance disorders",
                    "Single-gene inheritance diseases",
                    "Multifactorial genetic inheritance disorders"
                ]
                genetic_disorder_index = genetic_disorder_options.index(default_genetic_disorder) if default_genetic_disorder in genetic_disorder_options else 0
                input_data["Genetic Disorder"] = st.selectbox(
                    "Genetic Disorder",
                    genetic_disorder_options,
                    index=genetic_disorder_index,
                    key=f"sec5_genetic_disorder{key_suffix}"
                )
                st.caption("Broad category of the genetic disorder — critical for model accuracy")

        # Remaining genetic/family/history features not explicitly mapped above
        explicitly_handled = {
            "Patient Age", "Gender",
            "Test 1", "Test 2", "Test 3", "Test 4", "Test 5",
            "Blood cell count (mcL)", "Blood test result",
            "White Blood cell count (thousand per microliter)",
            "Respiratory Rate (breaths/min)", "Heart Rate (rates/min",  # Note: no closing paren in dataset
            "Status", "Follow-up", "Place of birth", "Parental consent",
            "Genes in mother's side", "Inherited from father",
            "Maternal gene", "Paternal gene",
            "Mother's age", "Father's age",
            "Folic acid details (peri-conceptional)",
            "H/O serious maternal illness",
            "H/O radiation exposure (x-ray)",
            "H/O substance abuse",
            "Assisted conception IVF/ART",
            "History of anomalies in previous pregnancies",
            "No. of previous abortion",
            "Birth defects", "Birth asphyxia",
            "Autopsy shows birth defect (if applicable)",
            "Genetic Disorder",
            "Symptom 1", "Symptom 2", "Symptom 3", "Symptom 4", "Symptom 5",
            # Engineered features — auto-computed in API, hide from UI
            "Test3_squared", "Test4_inverse", "Test5_squared",
            "LPR_x_S2", "LPR_x_S3", "Enzyme_x_S3", "Hgb_x_S5",
        }

        remaining_numeric = [f for f in current_numeric if f not in explicitly_handled]
        remaining_categorical = [f for f in current_categorical if f not in explicitly_handled]
        all_remaining = remaining_numeric + remaining_categorical

        if all_remaining:
            with st.expander("📂 Additional Patient Fields"):
                col_r1, col_r2 = st.columns(2)
                for i, feature in enumerate(all_remaining):
                    with col_r1 if i % 2 == 0 else col_r2:
                        if feature in current_numeric:
                            input_data[feature] = st.number_input(feature, value=0.0, key=f"rem_{i}")
                        else:
                            options = ["Yes", "No", "Not Applicable"]
                            if "Gender" in feature:
                                options = ["Male", "Female", "Ambiguous"]
                            elif "Genetic Disorder" in feature:
                                options = ["Mitochondrial genetic inheritance disorders", "Single-gene inheritance diseases", "Multifactorial genetic inheritance disorders"]
                            input_data[feature] = st.selectbox(feature, options, key=f"rem_cat_{i}")

        # ════════════════════════════════════════════
        # Section 6: Clinical Symptom Assessment
        # ════════════════════════════════════════════
        st.subheader("🏥 Section 6: Clinical Symptom Assessment")
        st.caption("Assessed by attending physician")
        st.divider()

        st.warning("""
        **Symptom Assessment Notice:**
        Symptom severity must be assessed by the attending physician.
        Do NOT estimate. If a symptom has not been formally evaluated,
        select "Not present" and document it separately in the
        patient record.
        """)

        col1, col2 = st.columns(2)

        symptom_keys = ["Symptom 1", "Symptom 2", "Symptom 3", "Symptom 4", "Symptom 5"]
        for idx, skey in enumerate(symptom_keys):
            smap = symptom_maps.get(skey, {})
            label = clinical_labels.get(skey, skey)
            caption = symptom_captions.get(skey, "")
            if smap:
                with col1 if idx % 2 == 0 else col2:
                    # Determine default selection based on extracted value
                    default_symptom_value = default_values.get(skey, 0.0)
                    default_selection = "Not present"  # Default
                    
                    # Find the closest match in the symptom map
                    if default_symptom_value > 0:
                        min_diff = float('inf')
                        for option_text, option_value in smap.items():
                            diff = abs(option_value - default_symptom_value)
                            if diff < min_diff:
                                min_diff = diff
                                default_selection = option_text
                    
                    # Get the index of the default selection
                    options_list = list(smap.keys())
                    default_index = options_list.index(default_selection) if default_selection in options_list else 0
                    
                    # Add sparkle indicator if value was extracted
                    display_label = label
                    if 'extracted_values' in st.session_state and skey in st.session_state.get('extracted_values', {}):
                        display_label = f"✨ {label} (auto-filled)"
                    
                    # 🔑 USE DYNAMIC KEY SUFFIX TO FORCE REFRESH ON NEW EXTRACTION
                    selected = st.selectbox(display_label, options_list, index=default_index, key=f"symptom_{idx}{key_suffix}")
                    st.caption(caption)
                    input_data[skey] = smap[selected]
                    symptom_selections[skey] = selected

        st.markdown("---")

        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
        with col_btn2:
            submitted = st.form_submit_button("✨ Analyze Risk Profile", use_container_width=True)

    if submitted:
        # Debug: Show ALL values being sent to API
        st.write("### 🔍 Debug: ALL Values Being Sent to API")
        st.write(f"**Total fields being sent: {len(input_data)}**")
        
        # Show key fields for diagnosis
        key_fields = ["Patient Age", "Test 1", "Test 2", "Test 3", "Test 4", "Test 5",
                     "Symptom 1", "Symptom 2", "Symptom 3", "Symptom 4", "Symptom 5",
                     "Genetic Disorder"]
        
        with st.expander("View All Values Being Sent", expanded=True):
            cols = st.columns(2)
            for idx, (field, value) in enumerate(input_data.items()):
                with cols[idx % 2]:
                    if field in key_fields:
                        st.write(f"**{field}**: `{value}` ⭐")
                    else:
                        st.write(f"{field}: `{value}`")
        
        with st.spinner("🧬 AI is analyzing patient data..."):
            time.sleep(0.8)
            try:
                res = requests.post(
                    f"{API_URL}/predict",
                    json={"features": input_data},
                    timeout=15
                )

                if res.status_code == 200:
                    result = res.json()

                    st.markdown("---")
                    st.markdown(f"""
                        <div style="background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 50%, #06b6d4 100%);
                                    padding: 2.5rem; border-radius: 20px; text-align: center;
                                    box-shadow: 0 20px 60px rgba(99, 102, 241, 0.3);">
                            <h2 style="color: white; margin: 0; font-size: 2rem;">
                                🎯 Predicted Condition: {result['prediction']}
                            </h2>
                        </div>
                    """, unsafe_allow_html=True)

                    st.markdown("")

                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Confidence Level", f"{result['probability']:.1%}")
                    with col2:
                        risk = "High Risk" if result['probability'] > 0.7 else "Moderate Risk" if result['probability'] > 0.4 else "Low Risk"
                        st.metric("Risk Assessment", risk)
                    with col3:
                        st.metric("Diseases Analyzed", len(result['all_probabilities']))

                    st.markdown("### 🔍 AI Explanation - Key Contributing Factors")
                    st.markdown("*Understanding what influenced this prediction*")
                    
                    explanations = result.get('explanation', [])
                    
                    if explanations:
                        # Create simple, clean explanations without visible code
                        for i, exp in enumerate(explanations[:10], 1):
                            feature = exp.get('feature', 'Unknown')
                            direction = exp.get('direction', 'increases')
                            strength = exp.get('impact_strength', 'Moderate')
                            percentage = exp.get('percentage', 0)
                            explanation_text = exp.get('text', '')
                            
                            # Choose icon based on direction
                            if direction == "increases":
                                icon = "🔴"
                                risk_text = "increases risk"
                            else:
                                icon = "🟢"
                                risk_text = "decreases risk"
                            
                            # Display clean explanation
                            st.markdown(f"**{icon} #{i} {feature}** — *{strength} impact ({percentage:.1f}%)*")
                            st.write(explanation_text)
                            st.progress(min(percentage / 100, 1.0))
                            st.markdown("---")
                    else:
                        st.info("No detailed explanation available for this prediction.")

                    with st.expander("📊 View All Disease Probabilities"):
                        prob_df = pd.DataFrame([
                            {"Disease": k, "Probability": f"{v:.1%}"}
                            for k, v in result['all_probabilities'].items()
                        ]).sort_values("Probability", ascending=False)
                        st.dataframe(prob_df, use_container_width=True, hide_index=True)

                    # ── TASK 5: Clinical downloadable report ──
                    st.markdown("---")
                    st.markdown("### 📋 Summary Report")

                    from datetime import datetime
                    report_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    risk_level = "HIGH RISK" if result['probability'] > 0.7 else "MODERATE RISK" if result['probability'] > 0.4 else "LOW RISK"

                    # Report helpers
                    def _flag(val, lo, hi):
                        """Return an out-of-range warning string."""
                        try:
                            v = float(val)
                        except (TypeError, ValueError):
                            return ""
                        if v < lo:
                            return "  ⚠ Below normal"
                        if v > hi:
                            return "  ⚠ Above normal"
                        return ""

                    report_text = f"""─────────────────────────────────────────
GENETIC DISEASE RISK ASSESSMENT REPORT
Generated by: Anti-Gravity Prediction System
Date: {report_date}
─────────────────────────────────────────
DISCLAIMER: This report is AI-generated and intended to
assist clinical decision-making only. It does not replace
a formal diagnosis by a qualified medical professional.
─────────────────────────────────────────

================================================================================
                         PREDICTION SUMMARY
================================================================================

Predicted Condition: {result['prediction']}
Confidence Level:    {result['probability']:.1%}
Risk Assessment:     {risk_level}

================================================================================
                      KEY CONTRIBUTING FACTORS
================================================================================
(Based on SHAP Explainability Analysis)

"""
                    for i, exp in enumerate(result.get('explanation', [])[:5], 1):
                        report_text += f"Factor {i}: {exp.get('text', '')}\n\n"

                    report_text += """
================================================================================
                     ALL DISEASE PROBABILITIES
================================================================================

Disease                          | Probability
---------------------------------|------------
"""
                    for disease, prob in sorted(result['all_probabilities'].items(), key=lambda x: x[1], reverse=True):
                        report_text += f"{disease:<32} | {prob:.1%}\n"

                    # ── Clinical input values with units, ranges, and flags ──
                    report_text += """
================================================================================
              HAEMATOLOGY PANEL  (from CBC report)
================================================================================

"""
                    hgb = input_data.get("Test 1", 0.0)
                    report_text += f"Haemoglobin Level:            {hgb} g/dL  (Normal: 12.0–17.5){_flag(hgb, 12.0, 17.5)}\n"
                    wbc = input_data.get("Test 2", 0.0)
                    report_text += f"White Blood Cell Count:       {wbc} ×10³/μL  (Normal: 4.5–11.0){_flag(wbc, 4.5, 11.0)}\n"
                    bcc = input_data.get("Blood cell count (mcL)", 0.0)
                    report_text += f"Blood Cell Count:             {bcc} cells/μL\n"
                    btr = input_data.get("Blood test result", "")
                    report_text += f"Overall Blood Test:           {btr}\n"

                    report_text += """
================================================================================
         METABOLIC & ENZYME PANEL  (from enzyme assay report)
================================================================================

"""
                    lpr = input_data.get("Test 3", 0.0)
                    report_text += f"Lactate/Pyruvate Ratio:       {lpr} mmol/L  (Normal: 0.5–2.2){_flag(lpr, 0.5, 2.2)}\n"
                    lea = input_data.get("Test 4", 0.0)
                    report_text += f"Lysosomal Enzyme Activity:    {lea} nmol/min/mL  (Normal: 10.0–80.0){_flag(lea, 10.0, 80.0)}\n"
                    cftr = input_data.get("Test 5", 0.0)
                    report_text += f"CFTR Gene Mutation Score:     {cftr}  (Normal: 0.0–0.2){_flag(cftr, 0.0, 0.2)}\n"

                    report_text += """
================================================================================
              VITAL SIGNS  (from clinical examination)
================================================================================

"""
                    rr = input_data.get("Respiratory Rate (breaths/min)", 0)
                    report_text += f"Respiration Rate:             {rr} breaths/min  (Normal: 12–20){_flag(rr, 12, 20)}\n"
                    hr = input_data.get("Heart Rate (rates/min)", 0)
                    report_text += f"Heart Rate:                   {hr} beats/min  (Normal: 60–100){_flag(hr, 60, 100)}\n"
                    age = input_data.get("Patient Age", 0)
                    report_text += f"Patient Age:                  {age} years\n"

                    report_text += """
================================================================================
         GENETIC & FAMILY HISTORY  (from genetic screening)
================================================================================

"""
                    _maternal_key = "Genes in mother's side"
                    report_text += f"Maternal Gene Mutation:       {input_data.get(_maternal_key, 'N/A')}\n"
                    report_text += f"Paternal Inheritance:         {input_data.get('Inherited from father', 'N/A')}\n"
                    report_text += f"Family History of Anomalies:  {input_data.get('History of anomalies in previous pregnancies', 'N/A')}\n"
                    report_text += f"Maternal Gene Type:           {input_data.get('Maternal gene', 'N/A')}\n"

                    report_text += """
================================================================================
       CLINICAL SYMPTOM ASSESSMENT  (by attending physician)
================================================================================

"""
                    symptom_report_labels = {
                        "Symptom 1": "Muscle Weakness / Hypotonia",
                        "Symptom 2": "Developmental Delay",
                        "Symptom 3": "Seizure History",
                        "Symptom 4": "Respiratory Difficulty",
                        "Symptom 5": "Chronic Fatigue / Exercise Intolerance",
                    }
                    for skey in ["Symptom 1", "Symptom 2", "Symptom 3", "Symptom 4", "Symptom 5"]:
                        lbl = symptom_report_labels.get(skey, skey)
                        human_val = symptom_selections.get(skey, "Not present")
                        report_text += f"{lbl}: {human_val}\n"

                    # Remaining features not explicitly printed above
                    remaining_report_keys = [
                        k for k in input_data
                        if k not in {
                            "Test 1", "Test 2", "Test 3", "Test 4", "Test 5",
                            "Blood cell count (mcL)", "Blood test result",
                            "Respiratory Rate (breaths/min)", "Heart Rate (rates/min)",
                            "Patient Age", "Gender",
                            "Genes in mother's side", "Inherited from father",
                            "History of anomalies in previous pregnancies", "Maternal gene",
                            "Symptom 1", "Symptom 2", "Symptom 3", "Symptom 4", "Symptom 5",
                        }
                        and input_data[k] != 0.0 and input_data[k] != ""
                    ]
                    if remaining_report_keys:
                        report_text += """
================================================================================
                     ADDITIONAL INPUT FIELDS
================================================================================

"""
                        for rk in remaining_report_keys:
                            report_text += f"{clinical_labels.get(rk, rk)}: {input_data[rk]}\n"

                    report_text += """
================================================================================
                           DISCLAIMER
================================================================================

This report is generated by an AI-based prediction system for informational
purposes only. It should NOT be used as a substitute for professional medical
advice, diagnosis, or treatment. Always consult with a qualified healthcare
provider for medical decisions.

The predictions are based on machine learning models trained on historical
data and may not account for all individual factors.

================================================================================
                         END OF REPORT
================================================================================
"""

                    # Display report preview
                    st.markdown(f"""
                        <div class="info-card" style="background: linear-gradient(135deg, #f0f4ff, #fdf4ff);">
                            <h4 style="color: #6366f1; margin: 0;">📄 Report Preview</h4>
                            <p style="margin: 0.5rem 0 0 0; color: #64748b;">
                                <strong>Prediction:</strong> {result['prediction']}<br>
                                <strong>Confidence:</strong> {result['probability']:.1%}<br>
                                <strong>Risk Level:</strong> {risk_level}<br>
                                <strong>Generated:</strong> {report_date}
                            </p>
                        </div>
                    """, unsafe_allow_html=True)

                    # Download buttons
                    col_dl1, col_dl2 = st.columns(2)

                    with col_dl1:
                        st.download_button(
                            label="📥 Download Report (TXT)",
                            data=report_text,
                            file_name=f"patient_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )

                    with col_dl2:
                        import json
                        json_report = json.dumps({
                            "report_date": report_date,
                            "prediction": result['prediction'],
                            "probability": result['probability'],
                            "risk_level": risk_level,
                            "all_probabilities": result['all_probabilities'],
                            "explanation": result.get('explanation', []),
                            "input_features": {clinical_labels.get(k, k): v for k, v in input_data.items() if v != 0.0 and v != ""}
                        }, indent=2)

                        st.download_button(
                            label="📥 Download Data (JSON)",
                            data=json_report,
                            file_name=f"patient_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                            mime="application/json",
                            use_container_width=True
                        )

                else:
                    st.error(f"❌ Analysis Error: {res.status_code}")
            except Exception as e:
                st.error(f"❌ Connection Error: {str(e)}")

def show_batch():
    st.markdown("""
        <div class="main-header">
            <h1>📁 Batch Analysis</h1>
            <p>Upload CSV file for bulk patient risk assessment</p>
        </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "📤 Select CSV File", 
        type="csv",
        help="Upload a CSV file containing patient data"
    )
    
    # Sample Data Section
    with st.expander("📥 Download Sample Data for Testing"):
        st.markdown("Use these files to test the batch analysis feature:")
        
        cols = st.columns(3)
        samples = [
            ("General Sample", "batch_general_sample.csv"),
            ("Pediatric Cases", "batch_pediatric_cases.csv"),
            ("Critical Care", "batch_critical_care.csv")
        ]
        
        import os
        # Path relative to app.py (src/streamlit_app/app.py -> data/batch_samples)
        # We need to go up from src/streamlit_app to anti_gravity, then into data
        SAMPLE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'batch_samples')
        
        for i, (label, filename) in enumerate(samples):
            file_path = os.path.join(SAMPLE_DIR, filename)
            if os.path.exists(file_path):
                with open(file_path, "rb") as f:
                    cols[i].download_button(
                        label=f"📄 {label}",
                        data=f,
                        file_name=filename,
                        mime="text/csv",
                        use_container_width=True
                    )
            else:
                cols[i].warning(f"{filename} not found")
    
    if uploaded_file:
        st.success(f"✅ File loaded: **{uploaded_file.name}**")
        
        try:
            df = pd.read_csv(uploaded_file)
            st.markdown("### 👁️ Data Preview")
            st.dataframe(df.head(10), use_container_width=True, hide_index=True)
            st.info(f"📊 Total records: **{len(df)}**")
            uploaded_file.seek(0)
        except:
            st.error("Error reading file")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("✨ Process Batch Analysis", use_container_width=True):
                with st.spinner("🧬 Processing batch data..."):
                    try:
                        uploaded_file.seek(0)
                        res = requests.post(
                            f"{API_URL}/batch_predict",
                            files={"file": uploaded_file},
                            timeout=60
                        )
                        
                        if res.status_code == 200:
                            results = res.json()
                            df_res = pd.DataFrame(results)
                            
                            st.success(f"✅ Successfully processed **{len(results)}** records")
                            st.markdown("### 📊 Analysis Results")
                            st.dataframe(df_res, use_container_width=True, hide_index=True)
                            
                            csv = df_res.to_csv(index=False).encode('utf-8')
                            st.download_button(
                                "⬇️ Download Results",
                                csv,
                                "batch_predictions.csv",
                                "text/csv",
                                use_container_width=True
                            )
                        else:
                            st.error(f"❌ API Error ({res.status_code}): {res.text[:200]}")
                    except Exception as e:
                        st.error(f"❌ Processing failed: {str(e)}")

def main():
    tab1, tab2, tab3 = st.tabs(["🏠 Home", "🔬 Patient Assessment", "📁 Batch Analysis"])
    
    with tab1:
        show_home()
    
    with tab2:
        model_info = get_model_info()
        show_predict(model_info)
    
    with tab3:
        show_batch()

if __name__ == "__main__":
    main()
