import os
import time
import streamlit as st
import boto3
from dotenv import load_dotenv

load_dotenv()

# ---------- CONFIG ----------
st.set_page_config(page_title="Enterprise KB Chat", page_icon="💬", layout="wide")

region = os.getenv("AWS_REGION", "eu-north-1")
knowledge_base_id = "VRCJS9JLQ0"
model_arn = "arn:aws:bedrock:eu-north-1::foundation-model/amazon.nova-lite-v1:0"

# ---------- SIDEBAR ----------
with st.sidebar:
    st.title("⚙️ Settings")
    st.markdown("### 🔗 System Info")
    st.write(f"Region: {region}")
    st.success("Knowledge Base Connected ✅")

    st.markdown("---")
    if st.button("🧹 Clear Chat"):
        st.session_state.history = []

# ---------- TITLE ----------
st.title("🤖 Enterprise AI Assistant")
st.caption("Ask questions from your internal documents (RAG powered)")
st.markdown("### 🧠 Ask anything from your company documents")

# ---------- SESSION ----------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------- INPUT ----------
col1, col2 = st.columns([5, 1])

with col1:
    question = st.text_input(
        "💡 Ask your question...",
        placeholder="e.g., What is leave policy?"
    )

with col2:
    ask = st.button("Ask 🚀")

# ---------- PROCESS ----------
if ask:
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            client = boto3.client("bedrock-agent-runtime", region_name=region)

            # ⏱️ START TIMER
            start_time = time.time()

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

            # ⏱️ END TIMER
            end_time = time.time()
            response_time = round(end_time - start_time, 2)

            answer = response["output"]["text"]

            # Save chat
            st.session_state.history.append(("user", question))
            st.session_state.history.append(("bot", answer, response_time))

        except Exception as e:
            st.error(f"Error: {str(e)}")

# ---------- CHAT DISPLAY ----------
st.markdown("## 💬 Conversation")

for item in st.session_state.history:
    if item[0] == "user":
        st.markdown(
            f"""
            <div style="
                background:#262730;
                padding:12px;
                border-radius:10px;
                margin-bottom:8px;
                text-align:right;
            ">
            🧑 {item[1]}
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div style="
                background:#1E3A5F;
                padding:12px;
                border-radius:10px;
                margin-bottom:5px;
            ">
            🤖 {item[1]}
            </div>
            <div style="font-size:12px;color:gray;margin-bottom:10px;">
            ⏱️ Response time: {item[2]} seconds
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------- FOOTER ----------
st.markdown("---")
st.markdown("🚀 Built with Amazon Bedrock | RAG System")