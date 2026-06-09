# 🗄️ LLM-Based Text-to-SQL Database Query Assistant

A natural language to SQL converter that lets you interact with 
databases using plain English — no SQL knowledge required.

## 🛠️ Tech Stack
- Python
- SQLite3
- Google Gemini LLM API
- Streamlit
- Prompt Engineering

## ✨ Features
- Converts natural language questions into SQL queries using Gemini LLM
- Automated SQL query generation, execution, and data retrieval
- Error handling and query validation using prompt engineering techniques
- Interactive Streamlit interface to display results and debug queries
- No SQL expertise needed — just type your question

## 🚀 How to Run Locally

1. Clone the repository
   git clone https://github.com/charithasrik/TEXT-TO-SQL.git
   cd TEXT-TO-SQL

2. Install dependencies
   pip install -r requirements.txt

3. Set up your Gemini API key
   Create a .env file and add:
   GOOGLE_API_KEY=your_api_key_here

4. Run the app
   streamlit run app.py

