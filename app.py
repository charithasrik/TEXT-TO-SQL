from dotenv import load_dotenv
import streamlit as st
import os
import sqlite3
from google import genai


load_dotenv() 

## configure our API
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

##function to load google gemini model and provide query as response 

def get_gemini_response(question,prompt):
    response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=[prompt, question],
    config={
        "temperature": 0,
        "top_p": 0.95,
        "top_k": 20,
    }
)


    return response.text


##function to retrive query from sql db
def read_sql_query(sql,db):
    conn=sqlite3.connect(db)
    cur=conn.cursor()
    cur.execute(sql)
    rows=cur.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows 

#define ur prompt

prompt=[
    """
    
    You are an expert in converting English questions to SQL query!
    The SQL database has the name STUDENT and has the following columns - NAME, CLASS, 
    SECTION and MARKS \n\nFor example,\nExample 1 - How many entries of records are present?, 
    the SQL command will be something like this SELECT COUNT(*) FROM STUDENT ;
    \nExample 2 - Tell me all the students studying in Data Science class?, 
    the SQL command will be something like this SELECT * FROM STUDENT 
    where CLASS="Data Science"; 
    also the sql code should not have ``` in beginning or end and sql word in output

    """
]

##streamlit app

st.set_page_config(page_title="I can retrive any SQL query")
st.header("Gemini App To Retrive SQL Data")

question=st.text_input("Input: ",key="input")
submit=st.button("Ask the question")

##if submit is clicked
if submit:
    response=get_gemini_response(question,prompt)
    print(response)
    data=read_sql_query(response,"student.db")
    st.subheader("The Response is")
    for row in data:
        print(row)
        st.header(row)