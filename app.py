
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
st.divider()

st.subheader("Add another message (Optional)")

channel_2 = st.selectbox(
    "Select second message channel",
    ["Email", "SMS", "WhatsApp", "Other"],
    key="channel_2"
)

message_2 = st.text_area(
    "Paste another suspicious message",
    height=150,
    placeholder="Paste the second message here..."
)

if st.button("Analyze Message"):

    if message.strip():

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

        report = investigate_messages(messages)

        st.success("Message analysis completed!")

        st.subheader("Investigation Results")

        for i, result in enumerate(report["message_results"], start=1):

            st.divider()
            st.write(f"### Message {i}")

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
            
            st.divider()

        st.subheader("Cross-Channel Evidence Correlation")

        related_messages = report["related_messages"]

        if related_messages:

            for pair in related_messages:

                st.success("Related messages detected!")

                st.write(
                    "Messages:",
                    pair["message_1"],
                    "and",
                    pair["message_2"]
                )

                st.write("Correlation Score:", pair["correlation_score"], "/100")

                st.write("Channels:", pair["channel_1"], "and", pair["channel_2"])

                st.write("Shared Evidence:", pair["shared_evidence"])

                st.write("Why are they related?")

                for reason in pair["explanation"]:
                    st.write("•", reason)

        else:
            st.info("No shared technical indicators were found between the messages.")

    else:
        st.warning("Please enter a message before analyzing.")
