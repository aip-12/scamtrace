
import streamlit as st
from src.investigator import investigate_messages

st.set_page_config(
    page_title="SCAMTRACE",
    page_icon="🔍",
    layout="wide"
)

st.title("SCAMTRACE")
st.subheader("Digital Scam Investigation and Evidence Correlation System")

st.write(
    "Analyze suspicious digital messages, identify risk indicators, "
    "and discover connections across communication channels."
)

st.divider()

st.header("Message Investigation")

channel = st.selectbox(
    "Select communication channel",
    ["SMS", "Email", "WhatsApp", "Other"]
)

message = st.text_area(
    "Paste the suspicious message here",
    height=150,
    placeholder="Paste your message here..."
)

if st.button("Analyze Message"):

    if message.strip():

        messages = [
            {
                "channel": channel,
                "text": message
            }
        ]

        report = investigate_messages(messages)

        st.success("Message analysis completed!")

        result = report["message_results"][0]

        st.subheader("Investigation Results")

        st.metric(
            "Risk Score",
            f'{result["risk_score"]}/100'
        )

        st.write("Risk Level:", result["risk_level"])

        st.write("### Why was this risk assigned?")

        for reason in result["risk_reasons"]:
            st.write("•", reason)

        st.write("### Extracted Evidence")

        evidence = result["evidence"]

        st.write("**URLs:**", evidence["urls"])
        st.write("**Domains:**", evidence["domains"])
        st.write("**Phone Numbers:**", evidence["phone_numbers"])
        st.write("**Suspicious Keywords:**", evidence["suspicious_keywords"])
        st.write("**Credential Requests:**", evidence["credential_requests"])

    else:
        st.warning("Please enter a message before analyzing.")
