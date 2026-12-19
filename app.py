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

# Keep Abhi_S_Resume.pdf in the same folder as app.py
resume = Path(__file__).with_name("Abhi_S_Resume.pdf")
if resume.exists():
    with open(resume, "rb") as resume_file:
        st.download_button(
            "Download my resume ↓",
            resume_file,
            file_name="Abhi_S_Resume.pdf",
            mime="application/pdf",
        )
else:
    st.info("Resume PDF is not currently available. Please add Abhi_S_Resume.pdf beside app.py.")


# ---------- Footer ----------
st.markdown("""
<div class="footer">
  © 2026 Abhi S · Designed to communicate insights, skills and impact.
  <span style="float:right">Built with Streamlit</span>
</div>
""", unsafe_allow_html=True)
