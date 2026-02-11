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

# Premium Modern Theme - Blue, White, Lavender & Mint
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(180deg, #ffffff 0%, #f0f4ff 50%, #fdf4ff 100%);
    }
    
    /* Premium Gradient Header */
    .main-header {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 50%, #06b6d4 100%);
        padding: 3.5rem 2.5rem;
        border-radius: 28px;
        text-align: center;
        margin-bottom: 2.5rem;
        box-shadow: 0 25px 80px rgba(59, 130, 246, 0.25),
                    0 10px 30px rgba(139, 92, 246, 0.15);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -30%;
        width: 80%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.15) 0%, transparent 60%);
    }
    
    .main-header h1 {
        color: white;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 3.2rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.5px;
        position: relative;
    }
    
    .main-header p {
        color: rgba(255,255,255,0.95);
        font-size: 1.25rem;
        margin-top: 1rem;
        font-weight: 500;
        position: relative;
    }
    
    /* Glass Cards */
    .info-card {
        background: rgba(255, 255, 255, 0.8);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(59, 130, 246, 0.1);
        border-radius: 20px;
        padding: 1.75rem;
        margin: 0.75rem 0;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.06);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .info-card:hover {
        transform: translateY(-6px) scale(1.01);
        box-shadow: 0 20px 50px rgba(59, 130, 246, 0.12),
                    0 8px 20px rgba(139, 92, 246, 0.08);
        border-color: rgba(139, 92, 246, 0.2);
        background: rgba(255, 255, 255, 0.95);
    }
    
    /* Gradient Button */
    .stButton>button {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        border: none;
        padding: 1.1rem 3.5rem;
        border-radius: 14px;
        font-weight: 600;
        font-size: 1.1rem;
        box-shadow: 0 8px 30px rgba(59, 130, 246, 0.35);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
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
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.25), transparent);
        transition: left 0.6s;
    }
    
    .stButton>button:hover::before {
        left: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-4px) scale(1.02);
        box-shadow: 0 15px 45px rgba(59, 130, 246, 0.45);
    }
    
    /* Elegant Input Fields */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input {
        background: rgba(255, 255, 255, 0.9);
        border: 2px solid rgba(59, 130, 246, 0.15);
        border-radius: 12px;
        color: #1e293b;
        padding: 1rem 1.25rem;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(59, 130, 246, 0.04);
    }
    
    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus {
        background: white;
        border-color: #8b5cf6;
        box-shadow: 0 0 0 4px rgba(139, 92, 246, 0.1),
                    0 8px 20px rgba(139, 92, 246, 0.08);
    }
    
    /* Gradient Labels */
    label {
        background: linear-gradient(135deg, #3b82f6, #8b5cf6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Beautiful Headings */
    h1, h2, h3 {
        color: #1e293b !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        font-weight: 700 !important;
    }
    
    h2 {
        background: linear-gradient(135deg, #3b82f6, #8b5cf6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    h3 {
        color: #6366f1 !important;
    }
    
    p {
        color: #475569;
        line-height: 1.6;
    }
    
    /* Premium Navigation Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        padding: 1.25rem;
        border-radius: 18px;
        box-shadow: 0 4px 24px rgba(59, 130, 246, 0.08);
        border: 1px solid rgba(59, 130, 246, 0.08);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(135deg, #f0f4ff 0%, #fdf4ff 100%);
        border-radius: 12px;
        padding: 0.9rem 2.25rem;
        color: #6366f1;
        font-weight: 600;
        font-size: 1rem;
        border: none;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.35);
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: linear-gradient(135deg, #e0e7ff 0%, #ede9fe 100%);
        transform: translateY(-2px);
    }
    
    /* Soft Info Boxes */
    .stInfo {
        background: linear-gradient(135deg, #eff6ff 0%, #f5f3ff 100%);
        border-left: 4px solid #6366f1;
        border-radius: 12px;
    }
    
    .stSuccess {
        background: linear-gradient(135deg, #ecfdf5 0%, #f0fdfa 100%);
        border-left: 4px solid #10b981;
        border-radius: 12px;
    }
    
    .stError {
        background: linear-gradient(135deg, #fef2f2 0%, #fff1f2 100%);
        border-left: 4px solid #ef4444;
        border-radius: 12px;
    }
    
    /* Gradient Metrics */
    [data-testid="stMetricValue"] {
        background: linear-gradient(135deg, #3b82f6, #8b5cf6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    [data-testid="stMetricLabel"] {
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    
    /* Glass DataFrames */
    .stDataFrame {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(59, 130, 246, 0.1);
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
    }
    
    /* Gradient Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(139, 92, 246, 0.2), rgba(59, 130, 246, 0.2), transparent);
        margin: 2.5rem 0;
    }
    
    /* Glass Expander */
    .stExpander {
        background: rgba(255, 255, 255, 0.8);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(59, 130, 246, 0.1);
        border-radius: 16px;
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
    
    # Organize features by type for better UI
    vitals = ['Patient Age', 'Blood cell count (mcL)', 'White Blood cell count (thousand per microliter)', 'Respiratory Rate (breaths/min)', 'Heart Rate (rates/min)']
    tests = ['Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5', 'Blood test result']
    genetics = ['Genes in mother\'s side', 'Inherited from father', 'Maternal gene', 'Paternal gene', 'Genetic Disorder', 'Disorder Subclass']
    family = ['Mother\'s age', 'Father\'s age', 'Father\'s name', 'Patient First Name', 'Family Name']
    history = ['H/O serious maternal illness', 'H/O radiation exposure (x-ray)', 'H/O substance abuse', 'Assisted conception IVF/ART', 'History of anomalies in previous pregnancies', 'No. of previous abortion', 'Birth defects', 'Birth asphyxia']
    
    input_data = {}
    
    # Initialize all with defaults
    for feature in numeric_features:
        input_data[feature] = 0.0
    for feature in categorical_features:
        input_data[feature] = "No" # Default categorical
    
    with st.form("prediction_form"):
        st.markdown("### 📋 Patient Data Entry")
        
        # 1. Primary Vitals (Always Visible)
        st.markdown("#### 🩺 Vital Signs & Demographics")
        col1, col2 = st.columns(2)
        
        # Distribute vitals/basic info into columns
        current_numeric = [f for f in numeric_features]
        current_categorical = [f for f in categorical_features]
        
        primary_fields = [f for f in vitals if f in current_numeric]
        
        # Help text / Examples
        help_text = {
            "Patient Age": "Example: 35 (Years)",
            "Blood cell count (mcL)": "Example: 4.8 (million/mcL)",
            "White Blood cell count (thousand per microliter)": "Example: 7.5 (thousand/mcL)",
            "Respiratory Rate (breaths/min)": "Normal range: 12-20",
            "Heart Rate (rates/min)": "Normal range: 60-100"
        }
        
        for i, feature in enumerate(primary_fields):
            with col1 if i % 2 == 0 else col2:
                input_data[feature] = st.number_input(
                    feature, 
                    value=0.0,
                    key=f"vital_{i}",
                    help=help_text.get(feature, "Enter value")
                )
        
        # 2. Clinical Tests (Expandable)
        with st.expander("🧪 Clinical & Genetic Tests (Test 1-5)", expanded=True):
            col_t1, col_t2 = st.columns(2)
            test_fields_num = [f for f in tests if f in current_numeric]
            test_fields_cat = [f for f in tests if f in current_categorical]
            
            all_tests = test_fields_num + test_fields_cat
            
            # Diagnostic Help Text
            test_help = {
                "Test 1": "Stability Marker: Rare indicator of systemic anomaly if abnormal (usually 0.0 in healthy profiles).",
                "Test 2": "Stability Marker: Baseline biochemical check; rarely deviates in control groups.",
                "Test 3": "Stability Marker: Consistent negative indicator; high value shifts risk significantly.",
                "Test 4": "Active Pathological Signal: Key diagnostic separator used to distinguish between complex disease signatures.",
                "Test 5": "Active Pathological Signal: Dynamic marker used to triangulate specific genetic disorders."
            }
            
            for i, feature in enumerate(all_tests):
                with col_t1 if i % 2 == 0 else col_t2:
                    if feature in current_numeric:
                        input_data[feature] = st.number_input(
                            feature, 
                            value=0.0, 
                            key=f"test_{i}",
                            help=test_help.get(feature, "Biochemical marker level")
                        )
                    else:
                        input_data[feature] = st.selectbox(
                            feature, 
                            ["Normal", "Abnormal", "Not Applicable"], 
                            key=f"test_{i}",
                            help=test_help.get(feature, "Result of genetic screening")
                        )

        # 3. Medical History & Genetics (Expandable)
        with st.expander("🧬 Medical History & Genetics"):
            col_h1, col_h2 = st.columns(2)
            
            # Remaining features
            used_features = set(primary_fields + all_tests)
            remaining_numeric = [f for f in current_numeric if f not in used_features]
            remaining_categorical = [f for f in current_categorical if f not in used_features]
            
            all_remaining = remaining_numeric + remaining_categorical
            
            for i, feature in enumerate(all_remaining):
                with col_h1 if i % 2 == 0 else col_h2:
                    if feature in current_numeric:
                        input_data[feature] = st.number_input(feature, value=0.0, key=f"rem_num_{i}")
                    else:
                        # Smart defaults for categorical
                        options = ["Yes", "No", "Not Applicable"]
                        
                        if "Gender" in feature:
                            options = ["Male", "Female", "Ambiguous"]
                        elif "Genetic Disorder" in feature:
                            options = ["Mitochondrial genetic inheritance disorders", "Single-gene inheritance diseases", "Multifactorial genetic inheritance disorders"]
                        
                        input_data[feature] = st.selectbox(feature, options, key=f"rem_cat_{i}")
        
        st.markdown("---")
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
        with col_btn2:
            submitted = st.form_submit_button("✨ Analyze Risk Profile", use_container_width=True)
            
    if submitted:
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
                    
                    st.markdown("### 🔍 Key Contributing Factors")
                    
                    for i, exp in enumerate(result.get('explanation', [])[:5], 1):
                        st.markdown(f"""
                            <div class="info-card">
                                <strong style="color: #6366f1;">Factor {i}:</strong> {exp.get('text', '')}
                            </div>
                        """, unsafe_allow_html=True)
                    
                    with st.expander("📊 View All Disease Probabilities"):
                        prob_df = pd.DataFrame([
                            {"Disease": k, "Probability": f"{v:.1%}"} 
                            for k, v in result['all_probabilities'].items()
                        ]).sort_values("Probability", ascending=False)
                        st.dataframe(prob_df, use_container_width=True, hide_index=True)
                    
                    # Summary Report Section
                    st.markdown("---")
                    st.markdown("### 📋 Summary Report")
                    
                    # Generate report text
                    from datetime import datetime
                    report_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    
                    risk_level = "HIGH RISK" if result['probability'] > 0.7 else "MODERATE RISK" if result['probability'] > 0.4 else "LOW RISK"
                    
                    report_text = f"""
================================================================================
              DISEASE RISK PREDICTION - PATIENT REPORT
================================================================================
Report Generated: {report_date}
System: AI-Powered Genetic Analysis Platform

================================================================================
                         PREDICTION SUMMARY
================================================================================

Predicted Condition: {result['prediction']}
Confidence Level: {result['probability']:.1%}
Risk Assessment: {risk_level}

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
                    
                    report_text += f"""
================================================================================
                         INPUT FEATURES USED
================================================================================

"""
                    for key, value in input_data.items():
                        if value != 0.0 and value != "":
                            report_text += f"{key}: {value}\n"
                    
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
                        # JSON format for detailed data
                        import json
                        json_report = json.dumps({
                            "report_date": report_date,
                            "prediction": result['prediction'],
                            "probability": result['probability'],
                            "risk_level": risk_level,
                            "all_probabilities": result['all_probabilities'],
                            "explanation": result.get('explanation', []),
                            "input_features": {k: v for k, v in input_data.items() if v != 0.0 and v != ""}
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
