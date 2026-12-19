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
