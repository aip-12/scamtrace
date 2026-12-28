
import streamlit as st
import json

from src.investigator import investigate_messages


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="SCAMTRACE | Cyber Investigation",
    page_icon="🔍",
    layout="wide"
)


# =========================================================
# SESSION STATE
# =========================================================

if "investigation_report" not in st.session_state:
    st.session_state.investigation_report = None


# =========================================================
# GLOBAL CSS — GLASSMORPHISM THEME
# =========================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(ellipse at 5% 10%,
        rgba(139, 92, 246, 0.22), transparent 38%),
        radial-gradient(ellipse at 95% 15%,
        rgba(59, 130, 246, 0.18), transparent 38%),
        radial-gradient(ellipse at 50% 100%,
        rgba(245, 158, 11, 0.12), transparent 45%),
        #090A12;

    color: #F8FAFC;
}

/* MAIN CONTENT */

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* HEADINGS */

h1 {
    color: #FBBF24 !important;
    font-weight: 850 !important;
    letter-spacing: 1px;
}

h2 {
    color: #C4B5FD !important;
    font-weight: 750 !important;
}

h3 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

/* GENERAL TEXT */

p, label {
    color: #E2E8F0;
}

/* GLASS METRIC CARDS */

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.055);
    backdrop-filter: blur(18px);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.25);
    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(245,158,11,0.7);
    transform: translateY(-3px);
}

div[data-testid="stMetricValue"] {
    color: #FBBF24 !important;
    font-size: 30px;
    font-weight: 800;
}

div[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
    font-weight: 600;
}

/* TEXT AREA */

div[data-testid="stTextArea"] textarea {
    background: rgba(255,255,255,0.07) !important;
    color: white !important;
    border: 1px solid rgba(167,139,250,0.4);
    border-radius: 14px;
    padding: 14px;
    backdrop-filter: blur(15px);
}

div[data-testid="stTextArea"] textarea:focus {
    border: 1px solid #FBBF24 !important;
    box-shadow: 0 0 15px rgba(251,191,36,0.2);
}

/* SELECT BOX */

div[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(167,139,250,0.4);
    border-radius: 12px;
}

/* BUTTONS */

div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(
        110deg,
        #F59E0B,
        #EC4899,
        #8B5CF6
    ) !important;

    color: white !important;
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 14px;
    padding: 12px 24px;
    font-weight: 750;
    transition: all 0.3s ease;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 28px rgba(236,72,153,0.3);
}

/* GLASS CONTAINERS */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 15px;
}

/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 12px;
    backdrop-filter: blur(12px);
}

/* DATAFRAME */

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 12px;
    overflow: hidden;
}

/* DIVIDERS */

hr {
    border: none;
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(167,139,250,0.65),
        rgba(251,191,36,0.55),
        transparent
    );
    margin: 28px 0;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HERO SECTION
# =========================================================

st.html("""
<div style="
    padding: 35px;
    border-radius: 22px;
    background: linear-gradient(
        120deg,
        rgba(255,255,255,0.08),
        rgba(139,92,246,0.12),
        rgba(59,130,246,0.08)
    );
    border: 1px solid rgba(255,255,255,0.16);
    backdrop-filter: blur(20px);
    box-shadow: 0 10px 40px rgba(0,0,0,0.25);
    margin-bottom: 25px;
">

    <p style="
        color:#FBBF24;
        letter-spacing:3px;
        font-size:12px;
        font-weight:bold;
    ">
        CYBER THREAT INTELLIGENCE
    </p>

    <h1 style="
        font-size:48px;
        margin:0;
        color:white;
    ">
        SCAM<span style="color:#F59E0B;">TRACE</span>
    </h1>

    <h3 style="
        color:#C4B5FD;
        font-size:20px;
        margin-top:8px;
    ">
        Detect • Analyze • Investigate
    </h3>

    <p style="
        color:#CBD5E1;
        font-size:15px;
    ">
        Digital Scam Investigation and Evidence Correlation System
    </p>

    <p style="
        color:#94A3B8;
        font-size:13px;
    ">
        Smart investigation. Safer tomorrow.
    </p>

</div>
""")


st.write(
    "Analyze suspicious digital messages, identify risk indicators, "
    "and discover connections across communication channels."
)

st.divider()


# =========================================================
# MESSAGE INPUT SECTION
# =========================================================

st.html("""
<div style="
    background:rgba(255,255,255,0.065);
    border:1px solid rgba(255,255,255,0.16);
    border-left:4px solid #F59E0B;
    padding:18px 22px;
    border-radius:15px;
    margin-bottom:18px;
">

    <h3 style="margin:0;color:#FBBF24;">
        ◈ Message Investigation
    </h3>

    <p style="margin:6px 0 0 0;color:#CBD5E1;font-size:14px;">
        Submit suspicious messages for evidence extraction
        and risk assessment.
    </p>

</div>
""")


channel = st.selectbox(
    "Select communication channel",
    ["SMS", "Email", "WhatsApp", "Other"]
)

message = st.text_area(
    "Message 1 — Paste suspicious message",
    height=150,
    placeholder="Paste your suspicious message here..."
)


# =========================================================
# SECOND MESSAGE
# =========================================================

st.divider()

st.subheader("Add Another Message (Optional)")

st.caption(
    "Add a second message to investigate possible cross-channel connections."
)

channel_2 = st.selectbox(
    "Select second message channel",
    ["Email", "SMS", "WhatsApp", "Other"],
    key="channel_2"
)

message_2 = st.text_area(
    "Message 2 — Paste another message",
    height=150,
    placeholder="Paste the second suspicious message here..."
)


# =========================================================
# ANALYSIS BUTTON
# =========================================================

if st.button("🔍 Analyze Messages", use_container_width=True):

    if not message.strip():

        st.warning("Please enter at least one message before analyzing.")

        st.session_state.investigation_report = None

    else:

        messages = [
            {
                "channel": channel,
                "text": message
            }
        ]

        if message_2.strip():
            messages.append({
                "channel": channel_2,
                "text": message_2
            })

        try:
            report = investigate_messages(messages)

            st.session_state.investigation_report = report

            st.success("Investigation completed successfully!")

        except Exception as error:
            st.error(f"Investigation failed: {error}")
            st.session_state.investigation_report = None


# =========================================================
# INVESTIGATION RESULTS
# =========================================================

report = st.session_state.investigation_report

if report:

    st.divider()

    st.header("Investigation Results")

    # -----------------------------------------------------
    # INDIVIDUAL MESSAGE RESULTS
    # -----------------------------------------------------

    for i, result in enumerate(report["message_results"], start=1):

        st.subheader(f"Message {i} — {result['channel']}")

        st.metric(
            label="THREAT RISK SCORE",
            value=f"{result['risk_score']}/100",
            help="Heuristic score based on extracted suspicious indicators."
        )

        # RISK LEVEL

        if result["risk_level"] == "High":

            st.error(
                "🔴 HIGH RISK — Strong suspicious indicators detected"
            )

        elif result["risk_level"] == "Medium":

            st.warning(
                "🟡 MEDIUM RISK — Some suspicious indicators detected"
            )

        else:

            st.success(
                "🟢 LOW RISK — Few or no suspicious indicators detected"
            )

        # RISK EXPLANATION

        st.markdown("### Why Was This Risk Assigned?")

        if result["risk_reasons"]:

            for reason in result["risk_reasons"]:
                st.write("•", reason)

        else:

            st.write("No suspicious indicators were identified.")

        # EXTRACTED EVIDENCE

        st.markdown("### Extracted Evidence")

        evidence = result["evidence"]

        col1, col2 = st.columns(2)

        with col1:

            with st.container(border=True):
                st.markdown("**🌐 URLs**")
                st.write(evidence["urls"] or "None detected")

            with st.container(border=True):
                st.markdown("**🔗 Domains**")
                st.write(evidence["domains"] or "None detected")

            with st.container(border=True):
                st.markdown("**📞 Phone Numbers**")
                st.write(evidence["phone_numbers"] or "None detected")

        with col2:

            with st.container(border=True):
                st.markdown("**⚠️ Suspicious Keywords**")
                st.write(
                    evidence["suspicious_keywords"] or "None detected"
                )

            with st.container(border=True):
                st.markdown("**🔐 Credential Requests**")
                st.write(
                    evidence["credential_requests"] or "None detected"
                )

        st.divider()

    # -----------------------------------------------------
    # CROSS-CHANNEL CORRELATION
    # -----------------------------------------------------

    st.header("Cross-Channel Evidence Correlation")

    related_messages = report["related_messages"]

    if related_messages:

        for pair in related_messages:

            st.success(
                "🔗 CONNECTION IDENTIFIED — Shared technical evidence found."
            )

            st.caption(
                "This indicates a possible relationship between messages, "
                "not proof that they belong to the same scam campaign."
            )

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Correlation Score",
                    f"{pair['correlation_score']}/100"
                )

            with col2:

                st.metric(
                    "Cross-Channel Match",
                    "Yes" if pair["cross_channel"] else "No"
                )

            st.write(
                f"**Messages:** {pair['message_1']} and {pair['message_2']}"
            )

            st.write(
                f"**Channels:** {pair['channel_1']} and {pair['channel_2']}"
            )

            st.markdown("### Shared Evidence")

            st.json(pair["shared_evidence"])

            st.markdown("### Why Are They Related?")

            for reason in pair["explanation"]:
                st.write("•", reason)

    else:

        st.info(
            "No shared technical indicators were found between the messages."
        )

    # -----------------------------------------------------
    # EVIDENCE SOURCE RECORDS
    # -----------------------------------------------------

    st.divider()

    st.header("Evidence Source Records")

    st.caption(
        "Trace each extracted technical indicator back to its "
        "original message and communication channel."
    )

    if report["evidence_sources"]:

        st.dataframe(
            report["evidence_sources"],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No technical evidence sources were extracted.")

    # -----------------------------------------------------
    # DOWNLOAD REPORT
    # -----------------------------------------------------

    st.divider()

    st.header("Download Investigation Report")

    report_json = json.dumps(report, indent=4, ensure_ascii=False)

    st.download_button(
        label="⬇ Download Investigation Report (JSON)",
        data=report_json,
        file_name="SCAMTRACE_Investigation_Report.json",
        mime="application/json",
        use_container_width=True
    )


# =========================================================
# FOOTER
# =========================================================

st.html("""
<div style="
    margin-top:45px;
    padding:22px;
    text-align:center;
    background:rgba(255,255,255,0.035);
    border:1px solid rgba(255,255,255,0.10);
    border-radius:15px;
">

    <p style="
        color:#FBBF24;
        font-weight:bold;
        letter-spacing:2px;
    ">
        SCAMTRACE
    </p>

    <p style="color:#94A3B8;font-size:12px;">
        Digital Scam Investigation • Evidence Intelligence
    </p>

    <p style="color:#64748B;font-size:11px;">
        Smart investigation. Safer tomorrow.
    </p>

</div>
""")
