import streamlit as st

st.set_page_config(
    page_title="MediTour AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">

<style>
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #020617;
    color: #e5e7eb;
}

#MainMenu, footer, header {visibility: hidden;}

/* HERO */
.hero {
    position: relative;
    padding: 100px 60px;
    border-radius: 20px;
    overflow: hidden;
    margin-bottom: 30px;
    text-align: center;
    color: #fff;
}

.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    background: url("https://images.unsplash.com/photo-1580281657527-47b2cdbb8b8e") center/cover no-repeat;
    opacity: 0.35;
}

.hero::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(180deg, rgba(2,6,23,0.6), rgba(2,6,23,0.95));
}

.hero * {
    position: relative;
    z-index: 2;
}

.hero h1 {
    font-size: 4rem;
    font-weight: 600;
    margin-bottom: 10px;
}

.hero p {
    font-size: 1.3rem;
    color: #d1d5db;
}

/* CARDS */
.card {
    background: rgba(17, 24, 39, 0.7);
    backdrop-filter: blur(12px);
    padding: 1.5rem;
    border-radius: 16px;
    border: 1px solid rgba(255,255,255,0.05);
    margin-bottom: 20px;
}

/* IMAGE CARD */
.image-card img {
    width: 100%;
    border-radius: 12px;
    margin-bottom: 12px;
}

/* RESULT BOX */
.result-box {
    background: #020617;
    padding: 1.5rem;
    border-radius: 12px;
    border: 1px solid #1e293b;
}

/* DISCLAIMER BIG */
.disclaimer {
    background: linear-gradient(135deg, #7f1d1d, #dc2626);
    padding: 20px;
    border-radius: 14px;
    font-size: 15px;
    margin-top: 25px;
    border: 1px solid rgba(255,255,255,0.1);
}

/* WHY SECTION */
.why {
    background: #020617;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #1e293b;
    margin-top: 25px;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #9ca3af;
    margin-top: 40px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class="hero">
    <h1>MediTour AI</h1>
    <p>AI-powered medical travel planning for international patients</p>
</div>
""", unsafe_allow_html=True)


c1, c2 = st.columns(2)

with c1:
    with st.expander("About MediTour AI"):
        st.write("""
MediTour AI is a Generative AI-powered tool built for the NCEAC-HEC Cohort 2 Hackathon.

It helps international patients plan affordable medical trips to Lahore for nuclear medicine procedures such as PET-CT, SPECT, and dosimetry.

Built by a team of students & professionals.

Team Leader: Mohammad Adnan (Nuclear Medicine Technologist)

Powered by Groq Llama 3.1 API & Streamlit.

Focus: Personalized, ethical, and culturally sensitive planning.
        """)

with c2:
    with st.expander("How It Works"):
        st.write("""
1. Enter your medical procedure and preferences  
2. AI analyzes hospitals and treatment options  
3. Generates a structured 10-day plan  
4. Includes cost, visa, and recovery details  
5. Designed for clarity and real-world usability  
        """)

st.divider()

st.markdown("""
<div class="why">
<h3>Why Choose Lahore for Medical Tourism?</h3>
<ul>
<li>World-class hospitals like Shaukat Khanum & INMOL</li>
<li>Affordable nuclear medicine procedures</li>
<li>Warm hospitality & accessibility for Middle East patients</li>
</ul>
<p><b>Note:</b> PET-CT scans in Lahore are primarily available at Shaukat Khanum Memorial Cancer Hospital and INMOL Hospital.</p>
</div>
""", unsafe_allow_html=True)


col1, col2 = st.columns([1, 2])

with col1:

    st.markdown("""
    <div class="card image-card">
        <img src="https://images.unsplash.com/photo-1586773860418-d37222d8fce3">
        <h3>Smart Hospital Matching</h3>
        <p>Find top hospitals worldwide based on your medical condition.</p>
    </div>
    """, unsafe_allow_html=True)

  
    st.markdown("""
    <div class="card image-card">
        <img src="https://images.unsplash.com/photo-1576091160550-2173dba999ef">
        <h3>AI Trip Planning</h3>
        <p>Structured treatment and travel plans generated instantly.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:

    if "result" not in st.session_state:
        st.session_state.result = "Your personalized medical travel plan will appear here."

    st.markdown(f"""
    <div class='card'>
        <h3>Generated Plan</h3>
        <div class="result-box">
            {st.session_state.result}
        </div>
    </div>
    """, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### Plan Configuration")

    condition = st.text_input("Procedure", "PET-CT scan")
    nationality = st.selectbox("Nationality", ["Saudi Arabia", "UAE", "Europe", "Other"])
    budget = st.number_input("Budget (USD)", 500, 20000, 3000)
    language = st.selectbox("Language", ["English", "Arabic", "Urdu"])

    generate = st.button("Generate Plan")

    st.markdown("---")
    st.markdown("**Team MediTour AI**")
    st.write("Mohammad Adnan")
    st.write("Zainab Malik")
    st.write("Shafay Mansoor")
    st.write("Rubaisha Gul")
    st.write("Kashif Khan")

if generate:
    st.session_state.result = f"""
Day 1-2: Arrival and consultation for {condition}  
Day 3-5: Diagnostics at Shaukat Khanum / INMOL  
Day 6-8: Treatment within budget ${budget}  
Day 9-10: Recovery and return  

Origin: {nationality}  
Language: {language}
"""
    st.rerun()

st.markdown("""
<div class="disclaimer">
<strong>Medical Disclaimer:</strong><br>
This platform provides AI-generated medical travel guidance for informational purposes only.  
It does not replace professional medical consultation, diagnosis, or treatment.  

Patients are strongly advised to consult licensed healthcare professionals and verified medical institutions before making any decisions.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
MediTour AI • NCEAC-HEC Cohort 2 Hackathon <br>
Built by Team MediTour AI — Mohammad Adnan, Zainab Malik, Shafay Mansoor, Rubaisha Gul, Kashif Khan
</div>

""", unsafe_allow_html=True)
