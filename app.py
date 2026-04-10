import os
import streamlit as st
import boto3
from dotenv import load_dotenv

load_dotenv()

# ---------- CONFIG ----------
st.set_page_config(page_title="KB Chat", page_icon="💬", layout="centered")

region = os.getenv("AWS_REGION", "eu-north-1")
knowledge_base_id = 'VRCJS9JLQ0'

# ✅ FIXED MODEL ARN (IMPORTANT)
model_arn = "arn:aws:bedrock:eu-north-1::foundation-model/amazon.nova-lite-v1:0"

# ---------- SIDEBAR ----------
with st.sidebar:
    st.title("⚙️ Settings")
    st.info(f"Region: {region}")
    st.success("Knowledge Base Connected ✅")

# ---------- TITLE ----------
st.title("💬 Enterprise Knowledge Assistant")
st.caption("Ask questions from your documents (RAG powered)")

# ---------- SESSION ----------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------- INPUT ----------
question = st.text_input("💡 Enter your question")

if st.button("Ask 🚀"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            client = boto3.client(
                "bedrock-agent-runtime",
                region_name=region
            )

            with st.spinner("🤖 Thinking..."):
                response = client.retrieve_and_generate(
                    input={"text": question},
                    retrieveAndGenerateConfiguration={
                        "type": "KNOWLEDGE_BASE",
                        "knowledgeBaseConfiguration": {
                            "knowledgeBaseId": knowledge_base_id,
                            "modelArn": model_arn,
                        },
                    },
                )

            answer = response["output"]["text"]

            # Save chat
            st.session_state.history.append(("user", question))
            st.session_state.history.append(("bot", answer))

        except Exception as e:
            st.error(f"Error: {str(e)}")

# ---------- CHAT DISPLAY ----------
st.markdown("### 💬 Conversation")

for role, msg in st.session_state.history:
    if role == "user":
        st.markdown(
            f"<div style='background:#262730;padding:10px;border-radius:10px;margin-bottom:5px'>🧑 <b>You:</b> {msg}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div style='background:#1E3A5F;padding:10px;border-radius:10px;margin-bottom:10px'>🤖 <b>Bot:</b> {msg}</div>",
            unsafe_allow_html=True
        )