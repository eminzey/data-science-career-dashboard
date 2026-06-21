import streamlit as st
import pandas as pd
import plotly.express as px
import time

st.set_page_config(page_title="Aman Mebrahtu - Data Science", layout="wide", page_icon="📊")

st.markdown("""
<style>
    /* Premium Apple/Tesla Style */
    .stApp {
        background-image: url('https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=1600');
        background-size: cover;
        background-attachment: fixed;
        background-position: center;
    }

    .main .block-container {
        background-color: rgba(30, 30, 35, 0.90);
        border-radius: 24px;
        padding: 50px 60px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        max-width: 1080px;
        margin: 40px auto;
        color: white;
    }

    h1, h2, h3, .big-font, p, label, span, a {
        color: white !important;
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", Inter, system-ui, sans-serif;
    }

    .big-font {
        font-size: 52px !important;
        font-weight: 700 !important;
        color: white !important;
    }

    /* Rich Wood Brown Sidebar */
    .stSidebar {
        background-color: #3f2a1f !important;   /* Warm wood brown */
        color: white !important;
    }
    
    .stSidebar .stRadio label {
        color: #f5f5f5 !important;
        font-weight: 500;
    }

    .stButton>button {
        background-color: #1d1d1f;
        color: white;
        border-radius: 14px;
        padding: 14px 32px;
        font-weight: 600;
        border: none;
    }
    
    .stButton>button:hover {
        background-color: #000000;
    }

    .project-card {
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 20px;
        padding: 32px;
        margin-bottom: 24px;
        color: white;
        transition: all 0.3s ease;
    }
    
    .project-card:hover {
        background: rgba(255,255,255,0.13);
        transform: translateY(-6px);
    }
</style>
""", unsafe_allow_html=True)

if 'stage' not in st.session_state:
    st.session_state.stage = 0

page = st.sidebar.radio("Navigation", ["Home", "Experience", "Projects", "Education & Military", "Contact"])

# Premium Header
col1, col2 = st.columns([1, 5])
with col1:
    st.image("profile_photo.jpg", width=140)
with col2:
    st.markdown('<p class="big-font">Aman Mebrahtu</p>', unsafe_allow_html=True)
    st.markdown("**Data Scientist | Logistics & Predictive Operations**", unsafe_allow_html=True)
    st.caption("Highland Park, NJ  •  732-532-7182  •  ematewie@gmail.com")

st.divider()

if page == "Home":
    st.write("**Detail-oriented Data Scientist with a Master’s degree and strong hands-on experience in transportation analytics, operations data, and data-driven decision making.**")
    st.write("I specialize in turning complex operational data into clear, actionable insights that improve efficiency and reduce costs.")

    if st.button("🌸 Explore My Data Story"):
        st.session_state.stage = 1

    if st.session_state.stage >= 1:
        st.success("Thank you. Here’s a quick overview of my strengths.")

        st.subheader("Key Strengths")
        kpis = st.columns(4)
        kpis[0].metric("Experience", "5+ Years")
        kpis[1].metric("Projects Built", "5+")
        kpis[2].metric("Core Tools", "Python • Power BI • SQL")
        kpis[3].metric("Domain Focus", "Logistics & Fleet")

        st.subheader("Core Skills")
        skills = pd.DataFrame({
            "Skill": ["Python & Analysis", "SQL & Modeling", "Power BI & Visualization", "Machine Learning", "Logistics Domain", "Business Impact"],
            "Level": [90, 85, 82, 75, 95, 88]
        })
        fig = px.bar(skills, x="Skill", y="Level", color="Level", title="Proficiency", color_continuous_scale="Viridis")
        st.plotly_chart(fig, use_container_width=True)

if page == "Experience":
    st.subheader("Professional Experience")

    st.markdown("### 🚀 Transport Analyst & Assistant Accountant")
    st.write("**Top Road, PA | 2023 – Present**")
    st.success("**Data-Focused Role** — Conducted in-depth analysis on routes, costs, and performance. Built dashboards and delivered insights that improved operational efficiency.")

    st.divider()

    st.markdown("### 🪖 Government Employee – Power Production")
    st.write("**177th Fighter Wing, NJ Air National Guard | 2025 – Present**")
    st.info("Part-time role (one weekend per month + two weeks per year). Structured to complement full-time civilian careers.")

    st.divider()

    st.write("**CDL A Operator & Moving Manager** — Moving Company (2021–2023)")
    st.write("**Tax Office Staff** — Eritrean Tax Office (2018–2021)")

if page == "Projects":
    st.subheader("Featured Projects")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('''
        <div class="project-card">
            <h4>🚚 Trucking_Analysis</h4>
            <p>Deep logistics and trucking data exploration using Python.</p>
            <a href="https://github.com/eminzey/Trucking_Analysis" target="_blank">View Repository →</a>
        </div>
        ''', unsafe_allow_html=True)
    with col2:
        st.markdown('''
        <div class="project-card">
            <h4>✈️ Infoflights</h4>
            <p>Flight data descriptions and analysis.</p>
            <a href="https://github.com/eminzey/Infoflights" target="_blank">View Repository →</a>
        </div>
        ''', unsafe_allow_html=True)

    st.markdown('''
    <div class="project-card">
        <h4>📊 S&P 500 ESG Sector Analysis</h4>
        <p>ESG data analysis and sector insights using Jupyter Notebook.</p>
        <a href="https://github.com/eminzey/S-P500_ESG_Sector_Analysis" target="_blank">View Repository →</a>
    </div>
    ''', unsafe_allow_html=True)

if page == "Education & Military":
    st.subheader("Education")
    st.write("**M.S. Data Science** — Eastern University (2026)")
    st.write("**B.S. Computer Science** — Eritrean Institute of Technology")

    st.subheader("Military Service")
    st.write("**NJ Air National Guard – 177th Fighter Wing**")
    st.write("Power Production (3E0X2) | 2025 – Present")

if page == "Contact":
    st.subheader("Let’s Connect")
    st.write("**Highland Park, NJ**")
    st.write("**Phone:** 732-532-7182")
    st.write("**Email:** ematewie@gmail.com")
    st.write("**LinkedIn:** [linkedin.com/in/aman-mebrahtu-401363290](https://www.linkedin.com/in/aman-mebrahtu-401363290)")
    st.write("**GitHub:** [github.com/eminzey](https://github.com/eminzey)")

st.sidebar.write("**Quick Links**")
st.sidebar.markdown("[GitHub](https://github.com/eminzey)")
st.sidebar.markdown("[LinkedIn](https://www.linkedin.com/in/aman-mebrahtu-401363290)")
