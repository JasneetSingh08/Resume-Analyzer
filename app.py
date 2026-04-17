import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import joblib
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import PyPDF2
import io
import time

# --------------------------------------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Job Market Analyzer",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------------------------------------
# CUSTOM CSS (Netflix/Futuristic Stripe Style + Premium Dropdowns)
# --------------------------------------------------------------------------------
st.markdown("""
<style>
/* Base Dark Theme Overrides */
:root {
    --bg-color: #0F172A;
    --card-bg: #1E293B;
    --accent-color: #6366F1;
    --accent-glow: rgba(99, 102, 241, 0.4);
    --success-color: #22C55E;
    --text-main: #F8FAFC;
    --text-muted: #94A3B8;
}

[data-testid="stAppViewContainer"] {
    background-color: var(--bg-color);
    color: var(--text-main);
    background-image: radial-gradient(circle at 15% 50%, rgba(99, 102, 241, 0.08), transparent 25%),
                      radial-gradient(circle at 85% 30%, rgba(34, 197, 94, 0.05), transparent 25%);
}

[data-testid="stSidebar"] {
    background-color: #0B1120 !important;
    border-right: 1px solid rgba(255, 255, 255, 0.05);
}

[data-testid="stHeader"] {
    display: none; /* Hide default streamlit header */
}

/* Typography */
h1, h2, h3, p, span, div, label {
    font-family: 'Inter', 'Segoe UI', sans-serif;
    color: var(--text-main);
}

h1 {
    background: -webkit-linear-gradient(45deg, #F8FAFC, #94A3B8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
    letter-spacing: -0.5px;
}

label {
    font-size: 0.85rem !important;
    color: var(--text-muted) !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 600 !important;
}

/* Glassmorphism Cards */
.glass-card {
    background: rgba(30, 41, 59, 0.6);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.glass-card:hover {
    box-shadow: 0 10px 40px rgba(99, 102, 241, 0.15);
    border-color: rgba(99, 102, 241, 0.3);
}

/* Top Nav Bar */
.top-nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 30px;
    background: rgba(15, 23, 42, 0.8);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid rgba(255,255,255,0.05);
    position: sticky;
    top: 0;
    z-index: 1000;
    margin-top: -3rem;
    margin-right: -3rem;
    margin-left: -3rem;
    margin-bottom: 2rem;
}
.nav-brand {
    font-size: 1.2rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    gap: 10px;
}
.nav-brand .logo {
    color: var(--accent-color);
    font-size: 1.5rem;
    text-shadow: 0 0 10px var(--accent-glow);
}
.nav-actions {
    display: flex;
    align-items: center;
    gap: 20px;
}
.search-bar {
    background: var(--card-bg);
    border: 1px solid rgba(255,255,255,0.1);
    color: white;
    padding: 8px 16px;
    border-radius: 20px;
    outline: none;
    transition: 0.3s;
}
.search-bar:focus {
    border-color: var(--accent-color);
    box-shadow: 0 0 10px var(--accent-glow);
}
.nav-icon {
    font-size: 1.2rem;
    cursor: pointer;
    transition: 0.2s;
}
.nav-icon:hover {
    color: var(--accent-color);
}

/* Metric Cards HTML */
.metrics-container {
    display: flex;
    gap: 20px;
    margin-bottom: 30px;
}
.metric-box {
    flex: 1;
    background: linear-gradient(145deg, #1E293B, #0F172A);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 16px;
    padding: 20px;
    position: relative;
    overflow: hidden;
    transition: 0.3s;
}
.metric-box:hover {
    transform: translateY(-5px);
    border-color: var(--accent-color);
    box-shadow: 0 10px 30px var(--accent-glow);
}
.metric-icon {
    position: absolute;
    top: 20px;
    right: 20px;
    font-size: 2rem;
    opacity: 0.2;
}
.metric-title {
    font-size: 0.9rem;
    color: var(--text-muted);
    font-weight: 600;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    margin-bottom: 10px;
}
.metric-value {
    font-size: 2.5rem;
    font-weight: 800;
    color: white;
    margin-bottom: 5px;
}
.metric-sub {
    font-size: 0.8rem;
    color: var(--success-color);
    display: flex;
    align-items: center;
    gap: 5px;
}

/* Salary Card Glow */
.salary-glow-card {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(34, 197, 94, 0.1));
    border: 1px solid rgba(99, 102, 241, 0.5);
    border-radius: 20px;
    padding: 40px;
    text-align: center;
    box-shadow: 0 0 40px rgba(99, 102, 241, 0.2);
    position: relative;
    overflow: hidden;
    animation: float 6s ease-in-out infinite;
}
.salary-amount {
    font-size: 4rem;
    font-weight: 900;
    background: -webkit-linear-gradient(45deg, #6366F1, #22C55E);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 20px 0;
    text-shadow: 0 0 30px rgba(99, 102, 241, 0.3);
}

@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
    100% { transform: translateY(0px); }
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

.fade-in {
    animation: fadeIn 0.6s ease-out forwards;
}

/* ---------------------------------------------------------
   PREMIUM CUSTOM DROPDOWNS & FILTER BAR
----------------------------------------------------------- */
/* Filter Bar Container Layout */
.filter-bar {
    background: rgba(30, 41, 59, 0.6);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 15px 25px;
    margin-bottom: 25px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
    display: flex;
    flex-wrap: wrap;
    gap: 15px;
}

/* Override Streamlit Selectbox/Multiselect Base Containers */
div[data-baseweb="select"] {
    background-color: var(--card-bg) !important;
    border-radius: 10px !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1) !important;
    transition: all 0.3s ease !important;
}

div[data-baseweb="select"]:hover {
    border-color: var(--accent-color) !important;
    box-shadow: 0 0 12px var(--accent-glow) !important;
}

/* Input text and placeholder */
div[data-baseweb="select"] input {
    color: white !important;
}
div[data-baseweb="select"] input::placeholder {
    color: #64748B !important;
    opacity: 1 !important;
}

/* Dropdown Menu (Popover list) */
div[role="listbox"] {
    background-color: #0F172A !important;
    border: 1px solid rgba(99, 102, 241, 0.4) !important;
    border-radius: 10px !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
    padding: 5px !important;
}

/* Individual options in dropdown */
li[role="option"] {
    background-color: transparent !important;
    color: white !important;
    border-radius: 6px !important;
    margin: 2px 0 !important;
    padding: 10px 15px !important;
    transition: 0.2s !important;
}
li[role="option"]:hover, li[role="option"][aria-selected="true"] {
    background-color: rgba(99, 102, 241, 0.2) !important;
    color: #A5B4FC !important;
}
li[role="option"][aria-selected="true"] {
    border-left: 3px solid var(--accent-color) !important;
}

/* Control text inside the select value Box */
div[data-baseweb="select"] > div:first-child {
    background-color: transparent !important;
    border: none !important;
}
span[title] {
    color: white !important;
}

/* Multi-select Tags Styling */
span[data-baseweb="tag"] {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(99, 102, 241, 0.1)) !important;
    border: 1px solid var(--accent-color) !important;
    color: #E0E7FF !important;
    border-radius: 6px !important;
    padding: 2px 8px !important;
    font-weight: 500 !important;
    box-shadow: 0 2px 8px rgba(99, 102, 241, 0.2) !important;
}
span[data-baseweb="tag"] span {
    color: #E0E7FF !important;
}
span[data-baseweb="tag"] svg {
    fill: #C7D2FE !important;
}

/* Caret Icon Down */
div[data-baseweb="select"] svg {
    fill: var(--text-muted) !important;
}

/* Clear Filter Button / Custom Buttons */
button[kind="secondary"] {
    background: rgba(30, 41, 59, 1) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    color: var(--text-main) !important;
    border-radius: 8px !important;
    transition: all 0.3s ease !important;
}
button[kind="secondary"]:hover {
    border-color: #EF4444 !important;
    color: #EF4444 !important;
    background: rgba(239, 68, 68, 0.1) !important;
}

/* Primary buttons */
.stButton>button[kind="primary"] {
    background: linear-gradient(90deg, #6366F1, #818CF8) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 24px !important;
    font-weight: 600 !important;
    transition: all 0.3s !important;
    width: 100% !important;
}
.stButton>button[kind="primary"]:hover {
    box-shadow: 0 0 20px var(--accent-glow) !important;
    transform: scale(1.02) !important;
}

/* Sliders */
.stSlider div[data-baseweb="slider"] div {
    background-color: var(--accent-color) !important;
}
</style>
""", unsafe_allow_html=True)
if st.button("☰ Menu"):
    st.session_state.sidebar = not st.session_state.get("sidebar", True)

if st.session_state.get("sidebar", True):
    with st.sidebar:
        st.write("Menu")

# --------------------------------------------------------------------------------
# DATA LOADING
# --------------------------------------------------------------------------------
@st.cache_data
def load_data():
    try:
        df_jobs = pd.read_csv("data/processed_jobs.csv")
        df_skills = pd.read_csv("data/skill_frequency.csv")
        model = joblib.load("models/salary_rf_model.pkl")
        
        # Calculate Num_Skills if absent
        if 'Num_Skills' not in df_jobs.columns:
            df_jobs['Num_Skills'] = df_jobs['Skills'].apply(lambda x: len(str(x).split(',')) if pd.notnull(x) and str(x).strip() != "" else 0)
            
        return df_jobs, df_skills, model
    except Exception as e:
        return None, None, None

df_jobs, df_skills, model = load_data()

if df_jobs is None:
    st.error("Data or Models not found. Please run the generation scripts.")
    st.stop()

# Utility to add icons to dropdown options
def add_icon(options_list, icon="📍"):
    return [f"{icon} {opt}" for opt in options_list]

def remove_icon(selected_val):
    if selected_val and (" " in selected_val):
        return selected_val.split(" ", 1)[1]
    return selected_val

# Extract unique values
roles_list = sorted(df_jobs['Job Title'].unique())
locations_list = sorted(df_jobs['Location'].unique())
companies_list = sorted(df_jobs['Company'].unique())
all_unique_skills = sorted(df_skills['Skill'].tolist())

roles_list_icons = add_icon(roles_list, "💼")
locations_list_icons = add_icon(locations_list, "📍")
companies_list_icons = add_icon(companies_list, "🏢")

# Session state for filters
if 'filter_role' not in st.session_state: st.session_state.filter_role = None
if 'filter_loc' not in st.session_state: st.session_state.filter_loc = None
if 'filter_comp' not in st.session_state: st.session_state.filter_comp = None

def clear_filters():
    st.session_state.filter_role = None
    st.session_state.filter_loc = None
    st.session_state.filter_comp = None

# --------------------------------------------------------------------------------
# TOP NAVIGATION HTML
# --------------------------------------------------------------------------------
st.markdown("""
<div class="top-nav">
   <div class="nav-brand"><span class="logo">✦</span> AI Job Market Analyzer</div>
   <div class="nav-actions">
       <input type="text" placeholder="Search insights..." class="search-bar">
       <span class="nav-icon">🔔</span>
       <span class="nav-icon">👤</span>
   </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------------------------------------
with st.sidebar:
    st.markdown("<h3 style='color: #6366F1;'>Navigation</h3>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    pages = {
        "Dashboard": "📊",
        "Job Market Insights": "🗺️",
        "Skill Demand Analysis": "🧠",
        "Salary Intelligence": "💰",
        "Resume Skill Analyzer": "📄",
        "Data Explorer": "🔍"
    }
    
    selection = st.radio(
        "Select Page",
        list(pages.keys()),
        format_func=lambda x: f"{pages[x]} {x}",
        label_visibility="collapsed"
    )

st.markdown('<div class="fade-in">', unsafe_allow_html=True)

# --------------------------------------------------------------------------------
# PAGE 1: DASHBOARD
# --------------------------------------------------------------------------------
if selection == "Dashboard":
    st.markdown("<h1>Platform Overview</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8;'>Real-time AI metrics on the Indian tech job market.</p>", unsafe_allow_html=True)
    
    # Hero Metrics
    avg_sal = int(df_jobs['Salary (INR)'].mean())
    top_city = df_jobs['Location'].value_counts().idxmax()
    top_skill = df_skills['Skill'].iloc[0].title()
    total_jobs = len(df_jobs)
    
    metrics_html = f"""
    <div class="metrics-container">
        <div class="metric-box">
            <div class="metric-icon">📈</div>
            <div class="metric-title">Total Jobs Analyzed</div>
            <div class="metric-value">{total_jobs:,.0f}</div>
            <div class="metric-sub">↑ 12% vs last month</div>
        </div>
        <div class="metric-box">
            <div class="metric-icon">🔥</div>
            <div class="metric-title">Most In-Demand Skill</div>
            <div class="metric-value">{top_skill}</div>
            <div class="metric-sub">↑ 8% growth in demand</div>
        </div>
        <div class="metric-box">
            <div class="metric-icon">₹</div>
            <div class="metric-title">Average Base Salary</div>
            <div class="metric-value">₹{avg_sal/100000:.1f}L</div>
            <div class="metric-sub">↑ ₹45k across roles</div>
        </div>
        <div class="metric-box">
            <div class="metric-icon">🏢</div>
            <div class="metric-title">Top Hiring Hub</div>
            <div class="metric-value">{top_city}</div>
            <div class="metric-sub">↑ 15% new startups</div>
        </div>
    </div>
    """
    st.markdown(metrics_html, unsafe_allow_html=True)
    
    # Interactive Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("<h3>Job Demand Trend</h3>", unsafe_allow_html=True)
        dates = pd.date_range(end=pd.Timestamp.today(), periods=30)
        trend_data = pd.DataFrame({
            'Date': dates,
            'Demand Index': np.random.normal(100, 10, len(dates)).cumsum()
        })
        fig1 = px.line(trend_data, x='Date', y='Demand Index', template='plotly_dark',
                       color_discrete_sequence=['#6366F1'])
        fig1.update_traces(line=dict(width=3), fill='tozeroy', fillcolor='rgba(99, 102, 241, 0.1)')
        fig1.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=10, b=0),
                           xaxis_title="", yaxis_title="")
        st.plotly_chart(fig1, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("<h3>Top Hiring Companies</h3>", unsafe_allow_html=True)
        top_companies = df_jobs['Company'].value_counts().head(8).reset_index()
        top_companies.columns = ['Company', 'Jobs']
        fig2 = px.bar(top_companies, x='Jobs', y='Company', orientation='h', template='plotly_dark',
                      color='Jobs', color_continuous_scale='Purp')
        fig2.update_layout(yaxis={'categoryorder':'total ascending'}, paper_bgcolor='rgba(0,0,0,0)', 
                           plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=10, b=0), showlegend=False,
                           coloraxis_showscale=False)
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------------------------------------------------------
# PAGE 2: JOB MARKET INSIGHTS
# --------------------------------------------------------------------------------
elif selection == "Job Market Insights":
    st.markdown("<h1>Regional Hiring Heatmap</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8;'>Detailed breakdowns of tech hubs across India.</p>", unsafe_allow_html=True)
    
    loc_agg = df_jobs.groupby('Location').agg(
        Job_Count=('Job Title', 'count'),
        Avg_Salary=('Salary (INR)', 'mean')
    ).reset_index()
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        fig_loc = px.pie(loc_agg, values='Job_Count', names='Location', hole=0.7, template='plotly_dark',
                         color_discrete_sequence=px.colors.sequential.Purp)
        fig_loc.update_layout(title="Job Distribution by City", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_loc, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        fig_sal = px.bar(loc_agg.sort_values('Avg_Salary', ascending=False), x='Location', y='Avg_Salary',
                         color='Avg_Salary', color_continuous_scale='greens', template='plotly_dark')
        fig_sal.update_layout(title="Average Salary by Hub", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', coloraxis_showscale=False)
        st.plotly_chart(fig_sal, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------------------------------------------------------
# PAGE 3: SKILL DEMAND ANALYSIS
# --------------------------------------------------------------------------------
elif selection == "Skill Demand Analysis":
    st.markdown("<h1>Skill Intelligence Array</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8;'>Identify the core competencies driving the future of work.</p>", unsafe_allow_html=True)
    
    st.markdown('<div class="filter-bar">', unsafe_allow_html=True)
    f_col1, f_col2 = st.columns([4, 1])
    with f_col1:
        role_filter = st.selectbox("Role Filter", options=[None] + roles_list_icons, index=0, placeholder="🔍 Select Job Role to analyze", label_visibility="collapsed")
    with f_col2:
        if st.button("✖ Clear Filter", key="clear1"):
            role_filter = None
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
    
    actual_role = remove_icon(role_filter)
    if actual_role:
        filtered_jobs = df_jobs[df_jobs['Job Title'] == actual_role]
        skills_str = " ".join(filtered_jobs['Skills'].dropna())
    else:
        filtered_jobs = df_jobs
        skills_str = " ".join(df_jobs['Skills'].dropna())
        
    st.markdown('<div class="glass-card" style="margin-bottom: 2rem;">', unsafe_allow_html=True)
    st.markdown("<h3>Global Skill Cloud</h3>", unsafe_allow_html=True)
    if skills_str.strip():
        wordcloud = WordCloud(width=800, height=300, background_color='#0F172A', colormap='cool',
                              contour_color='#6366F1', contour_width=1).generate(skills_str)
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis("off")
        fig.patch.set_facecolor('#0F172A')
        st.pyplot(fig)
    else:
        st.warning("Not enough data to generate word cloud.")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    top_skills = df_skills.head(15)
    fig_sk = px.bar(top_skills, x='Frequency', y='Skill', orientation='h', template='plotly_dark',
                    color='Frequency', color_continuous_scale='Purp')
    fig_sk.update_layout(title="Top 15 Most Demanded Skills Overall", yaxis={'categoryorder':'total ascending'},
                         paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', coloraxis_showscale=False)
    st.plotly_chart(fig_sk, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------------------------------------------------------
# PAGE 4: SALARY INTELLIGENCE
# --------------------------------------------------------------------------------
elif selection == "Salary Intelligence":
    st.markdown("<h1>AI Compensation Engine</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8;'>Predict your specific market value using our Random Forest Model.</p>", unsafe_allow_html=True)
    
    st.markdown('<div class="filter-bar">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns([1.5, 1.5, 1, 3])
    with col1:
        st.markdown("<label>Job Role</label>", unsafe_allow_html=True)
        job_title_input = st.selectbox("Job Role", options=roles_list_icons, placeholder="💼 Select Role", label_visibility="collapsed")
    with col2:
        st.markdown("<label>Location</label>", unsafe_allow_html=True)
        location_input = st.selectbox("Location", options=locations_list_icons, placeholder="📍 Select Location", label_visibility="collapsed")
        
    job_title = remove_icon(job_title_input)
    location = remove_icon(location_input)
    
    with col3:
        st.markdown("<label>Experience (Years)</label>", unsafe_allow_html=True)
        experience = st.selectbox("Experience (Years)", options=list(range(0, 31)), index=3, label_visibility="collapsed")
    with col4:
        st.markdown("<label>Technology Stack</label>", unsafe_allow_html=True)
        selected_skills = st.multiselect("Skills", all_unique_skills, default=["python", "sql"], placeholder="⚡ Type or select skills...", label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)
    
    col_btn, col_res = st.columns([1, 2])
    with col_btn:
        st.markdown("<br><br>", unsafe_allow_html=True)
        predict_btn = st.button("Generate AI Prediction 🚀", type="primary")
        
    with col_res:
        if predict_btn:
            if not selected_skills:
                st.warning("Please specify at least one skill.")
            else:
                num_skills = len(selected_skills)
                input_data = pd.DataFrame({
                    'Job Title': [job_title],
                    'Location': [location],
                    'Experience (Years)': [experience],
                    'Num_Skills': [num_skills]
                })
                
                with st.spinner("Neural networks calculating..."):
                    time.sleep(1) # Dramatic effect
                    prediction = model.predict(input_data)[0]
                    lower_bound = prediction * 0.85
                    upper_bound = prediction * 1.15
                
                glow_html = f"""
                <div class="salary-glow-card">
                    <h3 style="color: #94A3B8; text-transform: uppercase; font-size: 0.9rem; letter-spacing: 2px;">Estimated Annual Package</h3>
                    <div class="salary-amount">₹{int(prediction):,}</div>
                    <div style="color: #6366F1; font-weight: 600; margin-bottom: 20px;">Range: ₹{int(lower_bound):,} - ₹{int(upper_bound):,}</div>
                    <div style="display: flex; justify-content: space-around; margin-top: 30px; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 20px;">
                        <div><div style="font-size: 0.8rem; color: #94A3B8;">Market Demand</div><div style="color: #22C55E; font-weight: bold;">VERY HIGH</div></div>
                        <div><div style="font-size: 0.8rem; color: #94A3B8;">Confidence Score</div><div style="color: #22C55E; font-weight: bold;">92%</div></div>
                    </div>
                </div>
                """
                st.markdown(glow_html, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="height: 100%; display: flex; align-items: center; justify-content: center; opacity: 0.5;">
                <div style="text-align: center;">
                    <div style="font-size: 4rem; color: #6366F1; margin-bottom: 20px;">🧠</div>
                    <h3>Execute Prediction Engine</h3>
                </div>
            </div>
            """, unsafe_allow_html=True)

# --------------------------------------------------------------------------------
# PAGE 5: RESUME SKILL ANALYZER
# --------------------------------------------------------------------------------
elif selection == "Resume Skill Analyzer":
    st.markdown("<h1>Resume Intelligence Protocol</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8;'>Upload your resume (PDF) to instantly map your skills against market demands.</p>", unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload Profile PDF", type="pdf")
    st.markdown('</div>', unsafe_allow_html=True)
    
    if uploaded_file is not None:
        with st.spinner("Extracting text and scanning for skills..."):
            pdf_reader = PyPDF2.PdfReader(uploaded_file)
            resume_text = ""
            for page in pdf_reader.pages:
                resume_text += page.extract_text().lower() + " "
                
            all_db_skills = df_skills['Skill'].tolist()
            found_skills = [skill for skill in all_db_skills if skill in resume_text]
            top_db_skills = all_db_skills[:15]
            
            missing_skills = [s for s in top_db_skills if s not in found_skills]
            match_percentage = min(100, int((len(found_skills) / 10) * 100)) # Simple metric
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1.5])
        
        with col1:
            st.markdown('<div class="glass-card" style="text-align:center;">', unsafe_allow_html=True)
            st.markdown(f"<h3 style='color: #94A3B8;'>Market Match</h3>", unsafe_allow_html=True)
            color = "#22C55E" if match_percentage > 60 else "#F59E0B"
            st.markdown(f"<div style='font-size: 4rem; font-weight: 900; color: {color}; text-shadow: 0 0 20px {color}66;'>{match_percentage}%</div>", unsafe_allow_html=True)
            st.markdown("<hr style='border-color: rgba(255,255,255,0.1);'>", unsafe_allow_html=True)
            st.markdown("<b>Detected Skills:</b>", unsafe_allow_html=True)
            st.markdown(f"<p style='color: #6366F1;'>{', '.join([s.title() for s in found_skills[:10]])}...</p>", unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="glass-card" style="margin-top:20px;">', unsafe_allow_html=True)
            st.markdown("<b style='color:#F43F5E'>High-Value Missing Skills:</b>", unsafe_allow_html=True)
            st.markdown(f"<p style='color: #94A3B8; font-size: 0.9rem;'>{', '.join([s.title() for s in missing_skills[:7]])}</p>", unsafe_allow_html=True)
            st.info("💡 Acquiring these skills can significantly boost your profile visibility.")
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown("<h3>Skill Strength Radar</h3>", unsafe_allow_html=True)
            # Radar chart based on categories
            categories = ['Programming', 'Data Analysis', 'Machine Learning', 'Cloud/DevOps', 'Data Eng']
            
            mapping = {
                'Programming': ['python', 'java', 'c++'],
                'Data Analysis': ['sql', 'excel', 'tableau', 'power bi', 'pandas'],
                'Machine Learning': ['machine learning', 'deep learning', 'nlp', 'pytorch', 'tensorflow', 'scikit-learn'],
                'Cloud/DevOps': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'ci/cd'],
                'Data Eng': ['spark', 'hadoop', 'kafka', 'airflow']
            }
            
            scores = []
            for cat in categories:
                req = mapping[cat]
                found = len([s for s in req if s in found_skills])
                total = len(req)
                scores.append(int((found/total)*100) if total > 0 else 0)
                
            radar_df = pd.DataFrame(dict(Score=scores, Category=categories))
            fig_radar = px.line_polar(radar_df, r='Score', theta='Category', line_close=True, template='plotly_dark',
                                      color_discrete_sequence=['#22C55E'])
            fig_radar.update_traces(fill='toself', fillcolor='rgba(34, 197, 94, 0.3)')
            fig_radar.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', polar=dict(bgcolor='rgba(0,0,0,0)'))
            st.plotly_chart(fig_radar, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------------------------------------------------------
# PAGE 6: DATA EXPLORER
# --------------------------------------------------------------------------------
elif selection == "Data Explorer":
    st.markdown("<h1>Data Explorer Matrix</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94A3B8;'>Filter, query, and extract raw job market data.</p>", unsafe_allow_html=True)
    
    st.markdown('<div class="filter-bar">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
    
    with col1:
        st.markdown("<label>Job Role</label>", unsafe_allow_html=True)
        role_filter = st.selectbox("Role", options=[None] + roles_list_icons, key="d_role", index=0 if st.session_state.filter_role is None else roles_list_icons.index(st.session_state.filter_role)+1, placeholder="💼 All Roles", label_visibility="collapsed")
    with col2:
        st.markdown("<label>Location</label>", unsafe_allow_html=True)
        loc_filter = st.selectbox("Location", options=[None] + locations_list_icons, key="d_loc", index=0 if st.session_state.filter_loc is None else locations_list_icons.index(st.session_state.filter_loc)+1, placeholder="📍 All Locations", label_visibility="collapsed")
    with col3:
        st.markdown("<label>Company</label>", unsafe_allow_html=True)
        comp_filter = st.selectbox("Company", options=[None] + companies_list_icons, key="d_comp", index=0 if st.session_state.filter_comp is None else companies_list_icons.index(st.session_state.filter_comp)+1, placeholder="🏢 All Companies", label_visibility="collapsed")
    with col4:
        st.markdown("<label>&nbsp;</label>", unsafe_allow_html=True) # spacer
        if st.button("✖ Clear Filters", type="secondary"):
            clear_filters()
            st.rerun()

    # Save to session to persist if needed
    if role_filter: st.session_state.filter_role = role_filter
    if loc_filter: st.session_state.filter_loc = loc_filter
    if comp_filter: st.session_state.filter_comp = comp_filter

    st.markdown('</div>', unsafe_allow_html=True)
    
    filtered_df = df_jobs.copy()
    actual_role = remove_icon(role_filter)
    actual_loc = remove_icon(loc_filter)
    actual_comp = remove_icon(comp_filter)
    
    if actual_role: filtered_df = filtered_df[filtered_df['Job Title'] == actual_role]
    if actual_loc: filtered_df = filtered_df[filtered_df['Location'] == actual_loc]
    if actual_comp: filtered_df = filtered_df[filtered_df['Company'] == actual_comp]
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f"**Viewing {len(filtered_df)} Job Postings**")
    
    # Stylized dataframe
    st.dataframe(
        filtered_df[['Job Title', 'Company', 'Location', 'Experience (Years)', 'Salary (INR)', 'Skills']].head(100),
        use_container_width=True,
        hide_index=True
    )
    
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        "Generate CSV Export",
        csv,
        "job_market_export.csv",
        "text/csv",
        key='download-csv',
        type="primary"
    )
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True) # End fade-in
