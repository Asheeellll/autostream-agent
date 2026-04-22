# 🤖 Social-to-Lead Agentic Workflow

## 🚀 Overview

This project implements a GenAI-powered conversational agent that can:

* Answer product-related queries using Retrieval-Augmented Generation (RAG)
* Detect high-intent users based on input
* Capture and store user leads

The system simulates a real-world SaaS assistant that converts conversations into actionable leads.

---

## 🧠 Key Features

* 🔍 **RAG (Retrieval-Augmented Generation)**
  Uses FAISS vector database and HuggingFace embeddings to retrieve relevant information.

* 🎯 **Intent Detection**
  Identifies whether the user is asking about pricing, greeting, or showing buying intent.

* 📩 **Lead Capture System**
  Collects user name and email when high intent is detected.

* 💬 **Interactive Chat UI**
  Built using Streamlit for a clean conversational experience.

---

## 🛠️ Tech Stack

* Python
* LangChain
* FAISS
* HuggingFace Embeddings
* Sentence Transformers
* Streamlit

---

## 📁 Project Structure

```
autostream-agent/
│── rag/
│   └── rag_pipeline.py
│
│── utils/
│   ├── intent.py
│   └── lead.py
│
│── data/
│   └── knowledge.json
│
│── app.py
│── agent.py
│── test_rag.py
│── requirements.txt
│── README.md
│── leads.txt
```

---

## ▶️ How to Run

### 1. Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
streamlit run app.py
```

---

## 🎯 Demo Flow

1. Greeting

   ```
   hey
   ```

   → Agent responds with guidance

2. Product Query

   ```
   What is the price of Pro plan?
   ```

   → Agent retrieves relevant info using RAG

3. High Intent

   ```
   I want to buy this
   ```

   → Agent asks for user details

4. Lead Capture
   → Enter name and email
   → Data is stored in `leads.txt`

---

## 📌 Output

* Provides relevant answers using semantic search
* Detects user intent
* Stores leads locally in `leads.txt`

---

## 🧩 How It Works

1. User input is received via Streamlit UI
2. Intent is detected (greeting / pricing / high-intent)
3. If general query → RAG retrieves relevant data
4. If high-intent → lead capture form is shown
5. Data is saved for future use

---

## ⚠️ Notes

* First run may download embedding model (~90MB)
* Some warnings from libraries can be ignored
* Designed for demonstration and educational purposes

---

## 📣 Conclusion

This project demonstrates a complete **Agentic Workflow**:

* Retrieval + reasoning (RAG)
* Intent-based decision making
* Lead generation pipeline

It showcases how GenAI can be used in real-world business scenarios to convert user interaction into value.

---
