# GenAI Project

PDF_Question_Answering_System_Gemini: AI-Powered Research & Document Assistant

This project is a RAG (Retrieval-Augmented Generation) application that allows users to have a conversation with their PDF documents. Below is a professional README.md for this project.

PDF_Question_Answering_System_Gemini is a Streamlit-based web application. Users can upload multiple PDF files and ask questions about the content. It uses Google Gemini 1.5 Flash, LangChain, and FAISS. The tool retrieves relevant context from documents to provide accurate, detailed answers.

## Dscription

The tool automates the process of searching through long research papers, legal contracts, or technical manuals. It reads PDF files, breaks them into manageable chunks, and converts them into high-dimensional vectors (embeddings). These are stored locally. When a user asks a question, the system finds the most relevant text segments. It then uses Gemini AI to generate a precise answer based only on the uploaded context.

## Tech Stack

Language: Python 3.x
AI Model: Google gemini-2.5-flash (Generative AI)
Orchestration: LangChain (Chains, Prompt Templates, Retreivers)
Vector Database: FAISS (Facebook AI Similarity Search)
Embeddings: models/gemini-embedding-001
Frontend: Streamlit
PDF Processing: PyPDF2

### Developer installation guide

1. Clone the Repository
   bash
   git clone https://github.com
   cd gemini-pdf-chat
   Download and Install conda

2. Initialize conda in git bash and Set Up a Virtual Environment

# On Windows:

bash
conda init
Create venv -
conda create -p ./venv python=3.10

Activate venv -
conda activate venv/

3. Install all dependency using below command from base location (from app.js file location)
   bash
   pip install -r requirement.txt

4. Create the Gemini API key from [create Gemini API key]{https://aistudio.google.com/app/api-keys}, if not available.
   Use the Gemini API key in .env file

5. Run the app.py file using below command
   bash
   streamlit run app.py

### Impact & Use Cases

1. Research & Education
   Students and researchers can upload research papers. They can instantly find specific methodologies, results, or citations across all documents simultaneously.
2. Legal & Compliance
   Legal professionals can query long contracts for specific clauses. For example, "What is the termination period?" They can do this without reading through hundreds of pages.
3. Corporate Knowledge Management
   HR Policies: Employees can ask questions about company handbooks.
   Technical Manuals: Engineers can troubleshoot machinery by asking the manual for specific error codes or procedures.
   Efficiency: Reduces "information retrieval" time by up to 90%. This allows staff to focus on decision-making rather than searching.

### ⚠️ Note

This app uses allow_dangerous_deserialization=True for FAISS. It is safe for local use with your own generated files but should be handled carefully in shared production environments.
