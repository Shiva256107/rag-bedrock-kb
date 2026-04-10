# 🚀 Enterprise Knowledge Base Q&A System (RAG with Amazon Bedrock)

## 📌 Overview

This project implements a **Retrieval-Augmented Generation (RAG)** system using Amazon Bedrock Knowledge Bases. It enables users to ask natural language questions on enterprise documents and receive accurate, context-aware answers.

---

## 🧠 Key Features

* 🔍 Semantic search using vector embeddings
* 📄 Context-aware answers from internal documents
* ⚡ Retrieval-Augmented Generation (RAG) pipeline
* 🌐 Interactive Streamlit web application
* ☁️ Deployed on AWS EC2 with IAM role-based access

---

## 🛠️ Tech Stack

* AWS Bedrock (Knowledge Bases, Titan Embeddings)
* Amazon S3 (Document storage)
* AWS EC2 (Deployment)
* Python
* Streamlit
* Boto3

---

## 🏗️ Architecture

User → Streamlit → Bedrock → Knowledge Base → S3

---

## 🚀 How to Run Locally

### 1️⃣ Clone the repository

git clone https://github.com/Shiva256107/rag-bedrock-kb.git
cd rag-bedrock-kb

### 2️⃣ Install dependencies

pip install -r requirements.txt

### 3️⃣ Configure AWS credentials

aws configure

### 4️⃣ Run the app

streamlit run app.py

---

## 🌐 Deployment

The application is deployed on AWS EC2 using IAM role-based authentication, ensuring secure access to AWS services without exposing credentials.

---

## 💡 Key Learnings

* Built a real-world GenAI application using RAG
* Worked with Amazon Bedrock Knowledge Bases
* Implemented secure IAM-based access control
* Deployed a scalable AI application on cloud infrastructure

---

## 🎯 Future Improvements

* Add chat history
* Support multiple documents
* Improve UI/UX
* Add authentication


