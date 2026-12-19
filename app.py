import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Abhi S | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Design system ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --bg:#080d18; --panel:#101827; --panel2:#121e30; --line:#26364c;
        --text:#edf4ff; --muted:#9aabc2; --blue:#63a8ff; --cyan:#65e0d2; }
html, body, [class*="css"] { font-family:'Manrope',sans-serif; }
.stApp { background: radial-gradient(circle at 80% 0%, #142641 0, transparent 32%), var(--bg); color:var(--text); }
.block-container { max-width:1180px; padding-top:2.2rem; padding-bottom:4rem; }
h1,h2,h3 { color:var(--text)!important; letter-spacing:-.04em; }
p, li { color:#c3d0e2; line-height:1.75; }
a { color:var(--blue)!important; text-decoration:none!important; }
a:hover { color:var(--cyan)!important; }
[data-testid="stHeader"] { background:transparent; }
[data-testid="stToolbar"] { right:1rem; }
.hero { padding:3.1rem 0 2.2rem; border-bottom:1px solid var(--line); }
.eyebrow { color:var(--cyan); font-family:'DM Mono',monospace; letter-spacing:.12em; font-size:.78rem; text-transform:uppercase; }
.hero-title { font-size:clamp(2.8rem,7vw,5.4rem); line-height:1.02; font-weight:800; color:#f4f8ff; letter-spacing:-.07em; margin:.6rem 0 1rem; }
.hero-title span { color:var(--blue); }
.hero-copy { color:var(--muted); font-size:1.08rem; max-width:720px; }
.pill { display:inline-block; padding:.42rem .75rem; border:1px solid #314761; border-radius:99px; color:#c9ddf8; font-size:.78rem; margin:.25rem .3rem .2rem 0; background:#101c2c; }
.section-kicker { color:var(--cyan); font-family:'DM Mono',monospace; font-size:.75rem; letter-spacing:.13em; text-transform:uppercase; margin-bottom:.25rem; }
.section-title { font-size:2rem; font-weight:800; margin:0 0 1rem; }
.panel { background:linear-gradient(145deg,rgba(20,33,52,.95),rgba(13,22,36,.95)); border:1px solid var(--line); border-radius:18px; padding:1.25rem 1.35rem; height:100%; }
.panel h3 { font-size:1.08rem; margin:.2rem 0 .55rem; }
.panel p { font-size:.92rem; margin-bottom:.35rem; }
.metric { font-size:2.15rem; font-weight:800; letter-spacing:-.05em; color:#f2f7ff; }
.metric-label { color:var(--muted); font-size:.82rem; }
.tag { display:inline-block; color:#a9cfff; background:#142943; border:1px solid #294769; padding:.25rem .55rem; border-radius:7px; font-size:.72rem; margin:.2rem .25rem .1rem 0; }
.timeline-date { font-family:'DM Mono',monospace; color:var(--cyan); font-size:.76rem; }
.footer { border-top:1px solid var(--line); padding-top:1.5rem; color:var(--muted); font-size:.82rem; }
div.stButton > button, div.stDownloadButton > button { border-radius:10px; border:1px solid #3b6b9c; background:#18385d; color:white; font-weight:700; padding:.55rem 1rem; }
div.stButton > button:hover, div.stDownloadButton > button:hover { border-color:var(--cyan); color:white; background:#204a70; }
[data-testid="stMetric"] { background:#101b2b; border:1px solid var(--line); border-radius:14px; padding:1rem; }
[data-testid="stMetricLabel"] { color:var(--muted); }
[data-testid="stMetricValue"] { color:#f3f7ff; }
hr { border-color:var(--line); }
</style>
""", unsafe_allow_html=True)

def section(kicker, title):
    st.markdown(f'<div class="section-kicker">{kicker}</div><div class="section-title">{title}</div>', unsafe_allow_html=True)

def tags(items):
    st.markdown("".join(f'<span class="tag">{x}</span>' for x in items), unsafe_allow_html=True)

# ---------- Navigation ----------
nav = st.columns([1.5, 1, 1, 1, 1, 1, 1])
with nav[0]:
    st.markdown("**ABHI S.** <span style='color:#65e0d2'>/ PORTFOLIO</span>", unsafe_allow_html=True)
for col, label, anchor in zip(nav[1:], ["About", "Skills", "Experience", "Projects", "Education", "Contact"],
                              ["about", "skills", "experience", "projects", "education", "contact"]):
    with col:
        st.markdown(f"<a href='#{anchor}' style='font-size:.83rem;color:#c3d0e2!important'>{label}</a>", unsafe_allow_html=True)

# ---------- Hero ----------
st.markdown("""
<div class="hero">
  <div class="eyebrow">DATA ANALYST · ASPIRING DATA SCIENTIST · BENGALURU, INDIA</div>
  <div class="hero-title">Turning data into<br><span>clear decisions.</span></div>
  <div class="hero-copy">I'm Abhi, a BCA Analytics graduate who enjoys transforming complex datasets
  into meaningful insights through analytics, visualization and machine learning.</div>
  <div style="margin-top:1.1rem">
    <span class="pill">SQL & Python</span><span class="pill">Power BI & Tableau</span>
    <span class="pill">Machine Learning</span><span class="pill">Process Mining</span><span class="pill">AWS · Working Knowledge</span>
  </div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([1, 1, 1])
with c1:
    st.link_button("Let's connect ↗", "mailto:abhi998677@gmail.com", use_container_width=True)
with c2:
    st.link_button("LinkedIn ↗", "https://www.linkedin.com/in/abhi-s-366a50348/", use_container_width=True)
with c3:
    st.link_button("GitHub ↗", "https://github.com/AbhiS14", use_container_width=True)

st.write("")
m1, m2, m3, m4 = st.columns(4)
for col, value, label in [
    (m1, "748K+", "Website sessions analysed"),
    (m2, "19,953", "Customer orders analysed"),
    (m3, "91%", "Churn model accuracy"),
    (m4, "9.20", "BCA Analytics CGPA"),
]:
    with col:
        st.markdown(f'<div class="panel"><div class="metric">{value}</div><div class="metric-label">{label}</div></div>', unsafe_allow_html=True)

# ---------- About ----------
st.markdown("<div id='about'></div>", unsafe_allow_html=True)
st.write("")
section("01 / PROFILE", "About me")
a, b = st.columns([1.55, 1])
with a:
    st.markdown("""
    I am a **Data Analyst fresher and aspiring Data Scientist** with working knowledge of
    SQL, Python, PySpark, Power BI, Tableau, Celonis, machine learning and predictive modelling.
    I enjoy working across the analytics lifecycle—from data cleaning and exploration to
    dashboard development and communicating useful findings.

    My project experience spans **process mining, e-commerce analytics, customer churn and
    student performance**. I have also gained exposure to Generative AI and AWS cloud services.
    """)
with b:
    st.markdown("""
    <div class="panel">
      <div class="eyebrow">CURRENT FOCUS</div>
      <h3>Analytics that creates impact</h3>
      <p>Exploratory analysis · KPI design · Business reporting · Predictive modelling · Data storytelling</p>
      <hr>
      <p><b>Location</b><br>Bengaluru, India</p>
      <p><b>Education</b><br>BCA Analytics · Kristu Jayanti University</p>
      <p><b>Open to</b><br>Entry-level Data Analyst / Analytics opportunities</p>
    </div>
    """, unsafe_allow_html=True)

# ---------- Skills ----------
st.markdown("<div id='skills'></div>", unsafe_allow_html=True)
st.write("")
section("02 / TOOLKIT", "Technical skills")
skill_cols = st.columns(3)
skill_groups = [
    ("Programming & data", ["SQL", "Python", "R", "PySpark", "Pandas", "NumPy", "Matplotlib", "Seaborn", "Scikit-learn"]),
    ("BI & analytics", ["Power BI", "Tableau", "Qlik", "Celonis", "Excel", "EDA", "KPI Analysis", "Data Visualization", "Business Reporting"]),
    ("Databases, cloud & AI", ["MongoDB", "SQLite", "MySQL", "Amazon RDS", "AWS EC2", "S3", "EFS", "ELB", "Auto Scaling", "CloudWatch", "VPC", "IAM", "Route 53", "Machine Learning"]),
]
for col, (heading, items) in zip(skill_cols, skill_groups):
    with col:
        st.markdown(f'<div class="panel"><h3>{heading}</h3></div>', unsafe_allow_html=True)
        tags(items)

# ---------- Experience ----------
st.markdown("<div id='experience'></div>", unsafe_allow_html=True)
st.write("")
section("03 / EXPERIENCE", "Professional experience")
experiences = [
    ("Data Science Trainee", "Dr. Reddy's Foundation – Grow Tech", "24 July 2026 – 25 October 2026",
     ["Worked with AWS services, Pandas and NumPy for data handling, and applied feature engineering and machine learning algorithms.",
      "Built a flight price prediction regression model as a hands-on training project."],
     ["AWS", "Pandas", "NumPy", "Feature Engineering", "Machine Learning", "Regression"]),
    ("Python Developer Intern", "Hope Foundation", "May 2025 – July 2025",
     ["Independently built an AI-powered recruitment screening application in Python to automate candidate shortlisting.",
      "Developed modular, reusable code and implemented data preprocessing and validation pipelines for CSV, JSON and relational database sources."],
     ["Python", "Flask", "Data Preprocessing", "Validation", "SQL"]),
]
for role, org, date, bullets, tech in experiences:
    st.markdown(f'<div class="panel"><div class="timeline-date">{date}</div><h3>{role} · {org}</h3>' +
                "".join(f"<p>• {x}</p>" for x in bullets) + "</div>", unsafe_allow_html=True)
    tags(tech)
    st.write("")

# ---------- Projects ----------
st.markdown("<div id='projects'></div>", unsafe_allow_html=True)
st.write("")
section("04 / SELECTED WORK", "Projects")
projects = [
    ("01", "WoodCorp Order-to-Cash Process Mining", "Celonis · Capstone Project",
     "Analysed 19,953 customer orders and built three interactive dashboards covering the end-to-end Order-to-Cash cycle. Identified delivery bottlenecks and root-cause delays through event-log mining.",
     ["Celonis", "Process Mining", "KPI Dashboards"], "19,953 orders"),
    ("02", "Google Merchandise Store Analytics", "Python · Pandas · Power BI",
     "Cleaned and analysed 748K+ website session records. Built a Power BI dashboard covering traffic trends, engagement KPIs and device analytics, with traffic-source segmentation and conversion-funnel analysis.",
     ["Python", "Pandas", "Power BI", "E-commerce"], "748K+ sessions"),
    ("03", "Customer Churn & Retention Dashboard", "Python · MySQL · Scikit-learn · Power BI",
     "Analysed telecom churn data to identify key drivers and built a classification model with 91% prediction accuracy. Designed an executive dashboard with KPI cards, treemaps and funnel charts.",
     ["Classification", "Scikit-learn", "MySQL", "Power BI"], "91% accuracy"),
    ("04", "Student Performance Analytics", "Python · Pandas · Power BI",
     "Built KPI dashboards across 500+ student records to evaluate performance by demographics, grade level and study behaviour. Identified underperforming cohorts to support targeted academic interventions.",
     ["Python", "Pandas", "Power BI", "Education Analytics"], "500+ records"),
]
pcols = st.columns(2)
for i, (num, name, stack, desc, tech, metric) in enumerate(projects):
    with pcols[i % 2]:
        st.markdown(f"""
        <div class="panel" style="margin-bottom:1rem;min-height:245px">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <span class="eyebrow">PROJECT {num}</span>
            <span class="tag">{metric}</span>
          </div>
          <h3 style="font-size:1.2rem;margin-top:.8rem">{name}</h3>
          <div style="color:#65e0d2;font-size:.78rem;margin-bottom:.65rem">{stack}</div>
          <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)
        tags(tech)

# ---------- Certifications and achievements ----------
st.write("")
section("05 / CREDENTIALS", "Certifications & achievements")
cc1, cc2 = st.columns(2)
with cc1:
    st.markdown("""
    <div class="panel">
    <h3>Certifications</h3>
    <p>• Data Analyst – Grade B, ITC Infotech STEM Program</p>
    <p>• Microsoft Power BI Certification</p>
    <p>• Google Analytics – Beginner & Intermediate</p>
    <p>• Celonis Certification – Process Mining</p>
    <p>• Qlik Courses Certification</p>
    <p>• Microsoft Azure Fundamentals Certification</p>
    </div>
    """, unsafe_allow_html=True)
with cc2:
    st.markdown("""
    <div class="panel">
    <h3>Achievements & leadership</h3>
    <p>• Top 10 – Qlik Datathon</p>
    <p>• Participant – Agent Hack 2025 (UiPath Agentic AI)</p>
    <p>• Participant – WiDS Datathon</p>
    <p>• Student Coordinator – ACM Club</p>
    <p>• Volunteer – ICCI 2026; active member of CSA Club</p>
    <p>• Research contributions across papers on LLMs, Responsible AI and Explainable AI</p>
    </div>
    """, unsafe_allow_html=True)

# ---------- Education ----------
st.markdown("<div id='education'></div>", unsafe_allow_html=True)
st.write("")
section("06 / EDUCATION", "Academic background")
e1, e2, e3 = st.columns(3)
for col, degree, institute, result in [
    (e1, "BCA Analytics", "Kristu Jayanti University · 2023–2026", "CGPA · 9.20"),
    (e2, "Class XII · CEBA", "St Vincent Pallotti PU College · 2023", "94.33%"),
    (e3, "Class X", "A.K.R Memorial School · 2021", "89.44%"),
]:
    with col:
        st.markdown(f'<div class="panel"><div class="eyebrow">EDUCATION</div><h3>{degree}</h3><p>{institute}</p><div class="metric" style="font-size:1.5rem">{result}</div></div>', unsafe_allow_html=True)

# ---------- Contact ----------
st.markdown("<div id='contact'></div>", unsafe_allow_html=True)
st.write("")
section("07 / GET IN TOUCH", "Let's connect")
st.markdown("""
<div class="panel">
  <div class="eyebrow">OPEN TO PROFESSIONAL OPPORTUNITIES</div>
  <h2 style="margin:.45rem 0">Have a role or project in mind?</h2>
  <p>I'm interested in entry-level opportunities where I can apply analytics, problem-solving
  and data storytelling skills while continuing to learn and grow.</p>
  <p><b>Email:</b> <a href="mailto:abhi998677@gmail.com">abhi998677@gmail.com</a>
  &nbsp; · &nbsp; <b>Phone:</b> +91 7022721512</p>
  <p><b>LinkedIn:</b> <a href="https://www.linkedin.com/in/abhi-s-366a50348/">linkedin.com/in/abhi-s-366a50348</a>
  &nbsp; · &nbsp; <b>GitHub:</b> <a href="https://github.com/AbhiS14">github.com/AbhiS14</a></p>
</div>
""", unsafe_allow_html=True)

resume = Path(__file__).with_name("Abhi_S_Resume.pdf")
if resume.exists():
    with open(resume, "rb") as f:
        st.download_button("Download my resume ↓", f, file_name="Abhi_S_Resume.pdf", mime="application/pdf")

st.markdown("""
<div class="footer">
  © 2026 Abhi S · Designed to communicate insights, skills and impact.
  <span style="float:right">Built with Streamlit</span>
</div>
""", unsafe_allow_html=True)
