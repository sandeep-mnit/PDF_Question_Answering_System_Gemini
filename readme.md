# GenAI Project

PDF_Question_Answering_System_Gemini

## Dscription

User can upload mutilple PDF and perform Question Answering on the text present in the PDF.
Upload one or multiple PDF first then ask question based on them.

### Developer installation guide

Clone the files
Download and Install conda

Initialize conda in git bash -
conda init

Create venv -
conda create -p ./venv python=3.10

Activate venv -
conda activate venv/

Install all dependency using below command from base location (from app.js file location)
pip install -r requirement.txt

Create the Gemini API key from [create Gemini API key]{https://aistudio.google.com/app/api-keys}, if not available.
Use the Gemini API key in .env file

Run the app.py file using below command
streamlit run app.py
