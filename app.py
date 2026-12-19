import streamlit as st
from pathlib import Path

# ---------------------------------------------------------
# Page configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Abhi S | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------
# Custom styling
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #080d18;
        --panel: #101827;
        --line: #26364c;
        --text: #edf4ff;
        --muted: #9aabc2;
        --blue: #63a8ff;
        --cyan: #65e0d2;
    }

    html, body, [class*="css"] {
        font-family: 'Manrope', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at 80% 0%, #142641 0, transparent 32%), var(--bg);
        color: var(--text);
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2.2rem;
        padding-bottom: 4rem;
    }

    h1, h2, h3 {
        color: var(--text) !important;
        letter-spacing: -0.04em;
    }

    p, li {
        color: #c3d0e2;
        line-height: 1.75;
    }

    a {
        color: var(--blue) !important;
        text-decoration: none !important;
    }

    a:hover {
        color: var(--cyan) !important;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stToolbar"] {
        right: 1rem;
    }

    .hero {
        padding: 3.1rem 0 2.2rem;
        border-bottom: 1px solid var(--line);
    }

    .eyebrow {
        color: var(--cyan);
        font-family: 'DM Mono', monospace;
        letter-spacing: 0.12em;
        font-size: 0.78rem;
        text-transform: uppercase;
    }

    .hero-title {
        font-size: clamp(2.8rem, 7vw, 5.4rem);
        line-height: 1.02;
        font-weight: 800;
        color: #f4f8ff;
        letter-spacing: -0.07em;
        margin: 0.6rem 0 1rem;
    }

    .hero-title span {
        color: var(--blue);
    }

    .hero-copy {
        color: var(--muted);
        font-size: 1.08rem;
        max-width: 720px;
    }

    .pill {
        display: inline-block;
        padding: 0.42rem 0.75rem;
        border: 1px solid #314761;
        border-radius: 99px;
        color: #c9ddf8;
        font-size: 0.78rem;
        margin: 0.25rem 0.3rem 0.2rem 0;
        background: #101c2c;
    }

    .section-kicker {
        color: var(--cyan);
        font-family: 'DM Mono', monospace;
        font-size: 0.75rem;
        letter-spacing: 0.13em;
        text-transform: uppercase;
        margin-bottom: 0.25rem;
    }

    .section-title {
        font-size: 2rem;
        font-weight: 800;
        margin: 0 0 1rem;
        color: var(--text);
    }

    .panel {
        background: linear-gradient(145deg, rgba(20,33,52,0.95), rgba(13,22,36,0.95));
        border: 1px solid var(--line);
        border-radius: 18px;
        padding: 1.25rem 1.35rem;
        height: 100%;
    }

    .panel h3 {
        font-size: 1.08rem;
        margin: 0.2rem 0 0.55rem;
    }

    .panel p {
        font-size: 0.92rem;
        margin-bottom: 0.35rem;
    }

    .metric {
        font-size: 2.15rem;
        font-weight: 800;
        letter-spacing: -0.05em;
        color: #f2f7ff;
    }

    .metric-label {
        color: var(--muted);
        font-size: 0.82rem;
    }

    .tag {
        display: inline-block;
        color: #a9cfff;
        background: #142943;
        border: 1px solid #294769;
        padding: 0.25rem 0.55rem;
        border-radius: 7px;
        font-size: 0.72rem;
        margin: 0.2rem 0.25rem 0.1rem 0;
    }

    .timeline-date {
        font-family: 'DM Mono', monospace;
        color: var(--cyan);
        font-size: 0.76rem;
    }

    .footer {
        border-top: 1px solid var(--line);
        padding-top: 1.5rem;
        color: var(--muted);
        font-size: 0.82rem;
    }

    /* Main navigation buttons */
    [data-testid="stLinkButton"] a {
        background: #18385d !important;
        color: #ffffff !important;
        border: 1px solid #3b6b9c !important;
        border-radius: 10px !important;
        font-family: 'Manrope', sans-serif !important;
        font-weight: 700 !important;
        padding: 0.65rem 1rem !important;
        text-decoration: none !important;
        box-shadow: 0 3px 10px rgba(0,0,0,0.15) !important;
        transition: all 0.2s ease-in-out !important;
    }

    [data-testid="stLinkButton"] a:hover {
        background: #245580 !important;
        color: #ffffff !important;
        border-color: var(--cyan) !important;
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(99,168,255,0.20) !important;
    }

    [data-testid="stLinkButton"] a:focus-visible {
        outline: 2px solid var(--cyan) !important;
        outline-offset: 3px !important;
    }

    /* Resume download button */
    div[data-testid="stDownloadButton"] button {
        background: #18385d !important;
        color: #ffffff !important;
        border: 1px solid #3b6b9c !important;
        border-radius: 10px !important;
        font-family: 'Manrope', sans-serif !important;
        font-weight: 700 !important;
        padding: 0.65rem 1rem !important;
    }

    div[data-testid="stDownloadButton"] button:hover {
        background: #245580 !important;
        border-color: var(--cyan) !important;
        color: #ffffff !important;
    }

    [data-testid="stMetric"] {
        background: #101b2b;
        border: 1px solid var(--line);
        border-radius: 14px;
        padding: 1rem;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted);
    }

    [data-testid="stMetricValue"] {
        color: #f3f7ff;
    }

    hr {
        border-color: var(--line);
    }

    @media (max-width: 700px) {
        .hero {
            padding-top: 1.5rem;
        }
        .hero-title {
            font-size: 2.8rem;
        }
        .section-title {
            font-size: 1.65rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Helper functions
# ---------------------------------------------------------
def section(kicker: str, title: str) -> None:
    st.markdown(
        f'<div class="section-kicker">{kicker}</div>'
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True,
    )


def tags(items: list[str]) -> None:
    tag_html = "".join(
        f'<span class="tag">{item}</span>' for item in items
    )
    st.markdown(tag_html, unsafe_allow_html=True)


# ---------------------------------------------------------
# Navigation
# ---------------------------------------------------------
nav_columns = st.columns([1.5, 1, 1, 1, 1, 1, 1])

with nav_columns[0]:
    st.markdown(
        "**ABHI S.** <span style='color:#65e0d2'>/ PORTFOLIO</span>",
        unsafe_allow_html=True,
    )

navigation_items = [
    ("About", "about"),
    ("Skills", "skills"),
    ("Experience", "experience"),
    ("Projects", "projects"),
    ("Education", "education"),
    ("Contact", "contact"),
]

for column, (label, anchor) in zip(nav_columns[1:], navigation_items):
    with column:
        st.markdown(
            f"<a href='#{anchor}' style='font-size:0.83rem;color:#c3d0e2!important'>{label}</a>",
            unsafe_allow_html=True,
        )


# ---------------------------------------------------------
# Hero section
# ---------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">DATA ANALYST · ASPIRING DATA SCIENTIST · BENGALURU, INDIA</div>
        <div class="hero-title">Turning data into<br><span>clear decisions.</span></div>
        <div class="hero-copy">
            I'm Abhi, a BCA Analytics graduate who enjoys transforming complex datasets
            into meaningful insights through analytics, visualization and machine learning.
        </div>
        <div style="margin-top:1.1rem">
            <span class="pill">SQL &amp; Python</span>
            <span class="pill">Power BI &amp; Tableau</span>
            <span class="pill">Machine Learning</span>
            <span class="pill">Process Mining</span>
            <span class="pill">AWS · Working Knowledge</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

button_columns = st.columns(3)
with button_columns[0]:
    st.link_button(
        "Let's connect ↗",
        "mailto:abhi998677@gmail.com",
        use_container_width=True,
    )
with button_columns[1]:
    st.link_button(
        "LinkedIn ↗",
        "https://www.linkedin.com/in/abhi-s-366a50348/",
        use_container_width=True,
    )
with button_columns[2]:
    st.link_button(
        "GitHub ↗",
        "https://github.com/AbhiS14",
        use_container_width=True,
    )


# ---------------------------------------------------------
# Portfolio highlights
# ---------------------------------------------------------
st.write("")
metric_columns = st.columns(4)

metrics = [
    ("748K+", "Website sessions analysed"),
    ("19,953", "Customer orders analysed"),
    ("91%", "Churn model accuracy"),
    ("9.20", "BCA Analytics CGPA"),
]

for column, (value, label) in zip(metric_columns, metrics):
    with column:
        st.markdown(
            f"""
            <div class="panel">
                <div class="metric">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------------------------------------------------------
# About
# ---------------------------------------------------------
st.markdown("<div id='about'></div>", unsafe_allow_html=True)
st.write("")
section("01 / PROFILE", "About me")

about_columns = st.columns([1.55, 1])

with about_columns[0]:
    st.markdown(
        """
        I am a **Data Analyst fresher and aspiring Data Scientist** with working
        knowledge of SQL, Python, PySpark, Power BI, Tableau, Celonis, machine
        learning and predictive modelling.

        I enjoy working across the analytics lifecycle—from data cleaning and
        exploration to dashboard development and communicating useful findings.

        My project experience spans **process mining, e-commerce analytics,
        customer churn and student performance**. I have also gained exposure
        to Generative AI and AWS cloud services.
        """
    )

with about_columns[1]:
    st.markdown(
        """
        <div class="panel">
            <div class="eyebrow">CURRENT FOCUS</div>
            <h3>Analytics that creates impact</h3>
            <p>Exploratory analysis · KPI design · Business reporting · Predictive modelling · Data storytelling</p>
            <hr>
            <p><b>Location</b><br>Bengaluru, India</p>
            <p><b>Education</b><br>BCA Analytics · Kristu Jayanti University</p>
            <p><b>Open to</b><br>Entry-level Data Analyst / Analytics opportunities</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# Technical skills
# ---------------------------------------------------------
st.markdown("<div id='skills'></div>", unsafe_allow_html=True)
st.write("")
section("02 / TOOLKIT", "Technical skills")

skill_columns = st.columns(3)

skill_groups = [
    (
        "Programming & data",
        [
            "SQL", "Python", "R", "PySpark", "Pandas", "NumPy",
            "Matplotlib", "Seaborn", "Scikit-learn",
        ],
    ),
    (
        "BI & analytics",
        [
            "Power BI", "Tableau", "Qlik", "Celonis", "Excel",
            "EDA", "KPI Analysis", "Data Visualization", "Business Reporting",
        ],
    ),
    (
        "Databases, cloud & AI",
        [
            "MongoDB", "SQLite", "MySQL", "Amazon RDS", "AWS EC2",
            "S3", "EFS", "ELB", "Auto Scaling", "CloudWatch",
            "VPC", "IAM", "Route 53", "Machine Learning",
        ],
    ),
]

for column, (heading, skill_items) in zip(skill_columns, skill_groups):
    with column:
        st.markdown(
            f'<div class="panel"><h3>{heading}</h3></div>',
            unsafe_allow_html=True,
        )
        tags(skill_items)


# ---------------------------------------------------------
# Experience
# ---------------------------------------------------------
st.markdown("<div id='experience'></div>", unsafe_allow_html=True)
st.write("")
section("03 / EXPERIENCE", "Professional experience")

experiences = [
    {
        "role": "Data Science Trainee",
        "organisation": "Dr. Reddy's Foundation – Grow Tech",
        "date": "24 July 2026 – 25 October 2026",
        "points": [
            "Worked with AWS services, Pandas and NumPy for data handling, and applied feature engineering and machine learning algorithms.",
            "Built a flight price prediction regression model as a hands-on training project.",
        ],
        "skills": [
            "AWS", "Pandas", "NumPy", "Feature Engineering",
            "Machine Learning", "Regression",
        ],
    },
    {
        "role": "Python Developer Intern",
        "organisation": "Hope Foundation",
        "date": "May 2025 – July 2025",
        "points": [
            "Independently built an AI-powered recruitment screening application in Python to automate candidate shortlisting.",
            "Developed modular, reusable code and implemented data preprocessing and validation pipelines for CSV, JSON and relational database sources.",
        ],
        "skills": [
            "Python", "Flask", "Data Preprocessing", "Validation", "SQL",
        ],
    },
]

for experience in experiences:
    bullet_html = "".join(
        f"<p>• {point}</p>" for point in experience["points"]
    )
    st.markdown(
        f"""
        <div class="panel">
            <div class="timeline-date">{experience['date']}</div>
            <h3>{experience['role']} · {experience['organisation']}</h3>
            {bullet_html}
        </div>
        """,
        unsafe_allow_html=True,
    )
    tags(experience["skills"])
    st.write("")


# ---------------------------------------------------------
# Projects
# ---------------------------------------------------------
st.markdown("<div id='projects'></div>", unsafe_allow_html=True)
st.write("")
section("04 / SELECTED WORK", "Projects")

projects = [
    {
        "number": "01",
        "name": "WoodCorp Order-to-Cash Process Mining",
        "stack": "Celonis · Capstone Project",
        "description": (
            "Analysed 19,953 customer orders and built three interactive dashboards "
            "covering the end-to-end Order-to-Cash cycle. Identified delivery "
            "bottlenecks and root-cause delays through event-log mining."
        ),
        "skills": ["Celonis", "Process Mining", "KPI Dashboards"],
        "highlight": "19,953 orders",
    },
    {
        "number": "02",
        "name": "Google Merchandise Store Analytics",
        "stack": "Python · Pandas · Power BI",
        "description": (
            "Cleaned and analysed 748K+ website session records. Built a Power BI "
            "dashboard covering traffic trends, engagement KPIs and device analytics, "
            "with traffic-source segmentation and conversion-funnel analysis."
        ),
        "skills": ["Python", "Pandas", "Power BI", "E-commerce"],
        "highlight": "748K+ sessions",
    },
    {
        "number": "03",
        "name": "Customer Churn & Retention Dashboard",
        "stack": "Python · MySQL · Scikit-learn · Power BI",
        "description": (
            "Analysed telecom churn data to identify key drivers and built a "
            "classification model with 91% prediction accuracy. Designed an "
            "executive dashboard with KPI cards, treemaps and funnel charts."
        ),
        "skills": ["Classification", "Scikit-learn", "MySQL", "Power BI"],
        "highlight": "91% accuracy",
    },
    {
        "number": "04",
        "name": "Student Performance Analytics",
        "stack": "Python · Pandas · Power BI",
        "description": (
            "Built KPI dashboards across 500+ student records to evaluate "
            "performance by demographics, grade level and study behaviour. "
            "Identified underperforming cohorts to support targeted interventions."
        ),
        "skills": ["Python", "Pandas", "Power BI", "Education Analytics"],
        "highlight": "500+ records",
    },
]

project_columns = st.columns(2)

for index, project in enumerate(projects):
    with project_columns[index % 2]:
        st.markdown(
            f"""
            <div class="panel" style="margin-bottom:1rem; min-height:245px;">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:0.5rem;">
                    <span class="eyebrow">PROJECT {project['number']}</span>
                    <span class="tag">{project['highlight']}</span>
                </div>
                <h3 style="font-size:1.2rem; margin-top:0.8rem;">{project['name']}</h3>
                <div style="color:#65e0d2; font-size:0.78rem; margin-bottom:0.65rem;">
                    {project['stack']}
                </div>
                <p>{project['description']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        tags(project["skills"])


# ---------------------------------------------------------
# Certifications and achievements
# ---------------------------------------------------------
st.write("")
section("05 / CREDENTIALS", "Certifications & achievements")

credential_columns = st.columns(2)

with credential_columns[0]:
    st.markdown(
        """
        <div class="panel">
            <h3>Certifications</h3>
            <p>• Data Analyst – Grade B, ITC Infotech STEM Program</p>
            <p>• Microsoft Power BI Certification</p>
            <p>• Google Analytics – Beginner &amp; Intermediate</p>
            <p>• Celonis Certification – Process Mining</p>
            <p>• Qlik Courses Certification</p>
            <p>• Microsoft Azure Fundamentals Certification</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with credential_columns[1]:
    st.markdown(
        """
        <div class="panel">
            <h3>Achievements &amp; leadership</h3>
            <p>• Top 10 – Qlik Datathon</p>
            <p>• Participant – Agent Hack 2025 (UiPath Agentic AI)</p>
            <p>• Participant – WiDS Datathon</p>
            <p>• Student Coordinator – ACM Club</p>
            <p>• Volunteer – ICCI 2026; active member of the CSA Club</p>
            <p>• Research contributions across papers on LLMs, Responsible AI and Explainable AI</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# Education
# ---------------------------------------------------------
st.markdown("<div id='education'></div>", unsafe_allow_html=True)
st.write("")
section("06 / EDUCATION", "Academic background")

education_columns = st.columns(3)

education = [
    (
        "BCA Analytics",
        "Kristu Jayanti University · 2023–2026",
        "CGPA · 9.20",
    ),
    (
        "Class XII · CEBA",
        "St Vincent Pallotti PU College · 2023",
        "94.33%",
    ),
    (
        "Class X",
        "A.K.R Memorial School · 2021",
        "89.44%",
    ),
]

for column, (degree, institute, result) in zip(education_columns, education):
    with column:
        st.markdown(
            f"""
            <div class="panel">
                <div class="eyebrow">EDUCATION</div>
                <h3>{degree}</h3>
                <p>{institute}</p>
                <div class="metric" style="font-size:1.5rem;">{result}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------------------------------------------------------
# Contact
# ---------------------------------------------------------
st.markdown("<div id='contact'></div>", unsafe_allow_html=True)
st.write("")
section("07 / GET IN TOUCH", "Let's connect")

st.markdown(
    """
    <div class="panel">
        <div class="eyebrow">OPEN TO PROFESSIONAL OPPORTUNITIES</div>
        <h2 style="margin:0.45rem 0;">Have a role or project in mind?</h2>
        <p>
            I'm interested in entry-level opportunities where I can apply analytics,
            problem-solving and data storytelling skills while continuing to learn and grow.
        </p>
        <p>
            <b>Email:</b>
            <a href="mailto:abhi998677@gmail.com">abhi998677@gmail.com</a>
            &nbsp; · &nbsp;
            <b>Phone:</b> +91 7022721512
        </p>
        <p>
            <b>LinkedIn:</b>
            <a href="https://www.linkedin.com/in/abhi-s-366a50348/">linkedin.com/in/abhi-s-366a50348</a>
            &nbsp; · &nbsp;
            <b>GitHub:</b>
            <a href="https://github.com/AbhiS14">github.com/AbhiS14</a>
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Resume download
# Keep Abhi_S_Resume.pdf in the same folder as this app.py file.
# ---------------------------------------------------------
resume_path = Path(__file__).resolve().parent / "Abhi_S_Resume.pdf"

if resume_path.is_file():
    with resume_path.open("rb") as resume_file:
        resume_bytes = resume_file.read()

    st.download_button(
        label="Download my resume ↓",
        data=resume_bytes,
        file_name="Abhi_S_Resume.pdf",
        mime="application/pdf",
    )
else:
    st.info(
        "Resume PDF not found. Add Abhi_S_Resume.pdf to the same folder "
        "as app.py to enable the download button."
    )


# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------
st.markdown(
    """
    <div class="footer">
        © 2026 Abhi S · Designed to communicate insights, skills and impact.
        <span style="float:right;">Built with Streamlit</span>
    </div>
    """,
    unsafe_allow_html=True,
)
