import streamlit as st
from src.helper import extract_text_from_pdf, ask_openai
from src.job_api import fetch_linkedin_jobs

st.set_page_config(page_title="AI Job Recommender", layout="wide", page_icon="🚀")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
    background-color: #0f0c29 !important;
    color: #EEEDFE !important;
}

.hero {
    background: #1a1640;
    border: 0.5px solid #3d35a0;
    border-radius: 16px;
    padding: 48px 40px;
    margin-bottom: 20px;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.hero-badge {
    display: inline-block;
    background: #CECBF6;
    color: #26215C;
    font-size: 12px;
    font-weight: 600;
    padding: 4px 14px;
    border-radius: 99px;
    margin-bottom: 16px;
}
.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.8rem;
    font-weight: 700;
    color: #EEEDFE;
    margin: 0 0 12px 0;
    letter-spacing: -0.5px;
}
.hero p {
    font-size: 1.05rem;
    color: #AFA9EC;
    margin: 0;
}

.stats-row {
    display: flex;
    gap: 14px;
    margin-bottom: 24px;
}
.stat-box {
    flex: 1;
    border-radius: 14px;
    padding: 20px 14px;
    text-align: center;
    border: 0.5px solid;
}
.stat-box .num { font-size: 1.6rem; font-weight: 600; display: block; margin-bottom: 4px; font-family: 'Space Grotesk', sans-serif; }
.stat-box .lbl { font-size: 0.82rem; display: block; }
.sb1 { background: #1e1a45; border-color: #534AB7; }
.sb1 .num { color: #CECBF6; } .sb1 .lbl { color: #7F77DD; }
.sb2 { background: #0d2a20; border-color: #0F6E56; }
.sb2 .num { color: #9FE1CB; } .sb2 .lbl { color: #1D9E75; }
.sb3 { background: #2a0f1e; border-color: #993556; }
.sb3 .num { color: #F4C0D1; } .sb3 .lbl { color: #D4537E; }

.upload-area {
    background: #1a1640;
    border: 1.5px dashed #534AB7;
    border-radius: 16px;
    padding: 20px 28px;
    text-align: center;
    margin-bottom: 10px;
}
.upload-area p { color: #AFA9EC; font-size: 14px; margin: 0; }

[data-testid="stFileUploader"] {
    background: #1a1640 !important;
    border: 1.5px dashed #534AB7 !important;
    border-radius: 14px !important;
    padding: 12px !important;
}
[data-testid="stFileUploader"] > div {
    background-color: #1a1640 !important;
    border: none !important;
}
[data-testid="stFileUploadDropzone"] {
    background-color: #1a1640 !important;
    color: #AFA9EC !important;
    border: none !important;
}
[data-testid="stFileUploadDropzone"] p,
[data-testid="stFileUploadDropzone"] span {
    color: #AFA9EC !important;
}
[data-testid="stFileUploadDropzone"] small {
    color: #534AB7 !important;
}
button[data-testid="stBaseButton-secondary"] {
    background-color: #534AB7 !important;
    color: #EEEDFE !important;
    border: 0.5px solid #7F77DD !important;
    border-radius: 8px !important;
}

.sec-header {
    display: flex;
    align-items: center;
    gap: 10px;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    margin-bottom: 12px;
    padding: 8px 16px;
    border-left: 4px solid;
    width: fit-content;
}
.sh-purple { background: #1e1a45; color: #CECBF6; border-left-color: #7F77DD; }
.sh-pink   { background: #2a0f1e; color: #F4C0D1; border-left-color: #D4537E; }
.sh-teal   { background: #0d2a20; color: #9FE1CB; border-left-color: #1D9E75; }

.info-card {
    border-radius: 14px;
    padding: 20px 24px;
    margin-bottom: 24px;
    font-size: 15px;
    line-height: 1.85;
    border: 0.5px solid;
    border-top-width: 3px;
}
.ic-purple { background: #1e1a45; border-color: #3C3489; border-top-color: #7F77DD; color: #CECBF6; }
.ic-pink   { background: #2a0f1e; border-color: #72243E; border-top-color: #D4537E; color: #F4C0D1; }
.ic-teal   { background: #0d2a20; border-color: #085041; border-top-color: #1D9E75; color: #9FE1CB; }

.divider-line {
    height: 1px;
    border: none;
    border-top: 0.5px solid #2a2550;
    margin: 24px 0;
}

.success-banner {
    background: #0d2a20;
    border: 0.5px solid #1D9E75;
    border-radius: 12px;
    padding: 12px 18px;
    font-size: 14px;
    color: #9FE1CB;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    gap: 10px;
}

.stButton > button {
    background: #534AB7 !important;
    color: #EEEDFE !important;
    border: 0.5px solid #7F77DD !important;
    border-radius: 12px !important;
    padding: 14px 32px !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    width: 100% !important;
}
.stButton > button:hover {
    background: #6c47ff !important;
}

.keyword-banner {
    background: #1e1a45;
    border: 0.5px solid #3C3489;
    border-radius: 12px;
    padding: 14px 20px;
    margin-bottom: 16px;
    color: #AFA9EC;
    font-size: 14px;
}
.keyword-banner strong { color: #CECBF6; }

.job-card {
    background: #12102e;
    border-radius: 14px;
    padding: 20px 24px;
    margin-bottom: 14px;
    border: 0.5px solid;
    border-left-width: 4px;
}
.jc-purple { border-color: #3C3489; border-left-color: #7F77DD; }
.jc-teal   { border-color: #085041; border-left-color: #1D9E75; }
.jc-pink   { border-color: #72243E; border-left-color: #D4537E; }
.jc-amber  { border-color: #633806; border-left-color: #EF9F27; }

.job-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    margin-bottom: 6px;
}
.jc-purple .job-title { color: #CECBF6; }
.jc-teal   .job-title { color: #9FE1CB; }
.jc-pink   .job-title { color: #F4C0D1; }
.jc-amber  .job-title { color: #FAC775; }

.job-company { font-size: 13px; color: #B4B2A9; margin-bottom: 3px; }
.job-meta    { font-size: 12px; color: #888780; margin-bottom: 12px; }

.job-link a {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 13px;
    font-weight: 600;
    padding: 7px 16px;
    border-radius: 8px;
    text-decoration: none !important;
    border: 0.5px solid;
}
.jc-purple .job-link a { background: #26215C; color: #CECBF6 !important; border-color: #534AB7; }
.jc-teal   .job-link a { background: #04342C; color: #9FE1CB !important; border-color: #0F6E56; }
.jc-pink   .job-link a { background: #4B1528; color: #F4C0D1 !important; border-color: #993556; }
.jc-amber  .job-link a { background: #412402; color: #FAC775 !important; border-color: #854F0B; }

h1, h2, h3 { color: #EEEDFE !important; }
p { color: #AFA9EC !important; }
label { color: #AFA9EC !important; }
.stSpinner > div { border-top-color: #7F77DD !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="hero-badge">✨ AI Powered</div>
    <h1>🚀 AI Job Recommender</h1>
    <p>Upload your resume · Get instant AI analysis · Discover LinkedIn jobs matched to you</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="stats-row">
    <div class="stat-box sb1"><span class="num">⚡ 3 min</span><span class="lbl">Instant Analysis</span></div>
    <div class="stat-box sb2"><span class="num">🎯 60+</span><span class="lbl">Jobs Fetched</span></div>
    <div class="stat-box sb3"><span class="num">🤖 GPT-4o</span><span class="lbl">AI Powered</span></div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="upload-area"><p>📎 Upload your resume (PDF) and let AI do the rest</p></div>', unsafe_allow_html=True)
uploaded_file = st.file_uploader("", type=["pdf"], label_visibility="collapsed")

if uploaded_file:
    with st.spinner("📄 Reading your resume..."):
        resume_text = extract_text_from_pdf(uploaded_file)

    with st.spinner("🤖 Summarizing your profile..."):
        summary = ask_openai(
            f"Summarize this resume highlighting the skills, education, and experience:\n\n{resume_text}",
            max_tokens=500
        )

    with st.spinner("🔍 Finding skill gaps..."):
        gaps = ask_openai(
            f"Analyze this resume and highlight missing skills, certifications, and experiences needed for better job opportunities:\n\n{resume_text}",
            max_tokens=400
        )

    with st.spinner("🗺️ Building your career roadmap..."):
        roadmap = ask_openai(
            f"Based on this resume, suggest a future roadmap to improve this person's career prospects (skills to learn, certifications needed, industry exposure):\n\n{resume_text}",
            max_tokens=400
        )

    st.markdown('<hr class="divider-line">', unsafe_allow_html=True)

    st.markdown('<div class="sec-header sh-purple">📑 Resume Summary</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="info-card ic-purple">{summary}</div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-header sh-pink">🛠️ Skill Gaps & Missing Areas</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="info-card ic-pink">{gaps}</div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-header sh-teal">🚀 Future Roadmap & Strategy</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="info-card ic-teal">{roadmap}</div>', unsafe_allow_html=True)

    st.markdown('<hr class="divider-line">', unsafe_allow_html=True)
    st.markdown('<div class="success-banner">✅ Analysis complete! Now find your perfect job below.</div>', unsafe_allow_html=True)

    if st.button("🔎 Find My LinkedIn Jobs"):
        with st.spinner("🧠 Extracting best job keywords..."):
            keywords = ask_openai(
                f"Based on this resume summary, suggest the best job titles and keywords for searching jobs. Give a comma-separated list only, no explanation.\n\nSummary: {summary}",
                max_tokens=100
            )
            search_keywords_clean = keywords.replace("\n", "").strip()

        st.markdown(f"""
        <div class="keyword-banner">
            <strong>🎯 Searching for:</strong>&nbsp;&nbsp;{search_keywords_clean}
        </div>
        """, unsafe_allow_html=True)

        with st.spinner("🌐 Fetching LinkedIn jobs... (this may take 1–2 minutes)"):
            linkedin_jobs = fetch_linkedin_jobs(search_keywords_clean, rows=60)

        st.markdown('<hr class="divider-line">', unsafe_allow_html=True)
        st.markdown('<div class="sec-header sh-purple">💼 Top LinkedIn Jobs For You</div>', unsafe_allow_html=True)

        colors = ["jc-purple", "jc-teal", "jc-pink", "jc-amber"]

        if linkedin_jobs:
            for i, job in enumerate(linkedin_jobs):
                title    = job.get("title", "N/A")
                company  = job.get("companyName", "N/A")
                location = job.get("location", "N/A")
                link     = job.get("link", "#")
                posted   = job.get("postedAt", "")
                color    = colors[i % len(colors)]
                posted_html = f'<div class="job-meta">📅 {posted}</div>' if posted else ""

                st.markdown(f"""
                <div class="job-card {color}">
                    <div class="job-title">{title}</div>
                    <div class="job-company">🏢 {company}</div>
                    <div class="job-meta">📍 {location}</div>
                    {posted_html}
                    <div class="job-link"><a href="{link}" target="_blank">View Job →</a></div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.warning("No LinkedIn jobs found. Try again with different keywords.")