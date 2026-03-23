import streamlit as st
import requests
import sqlite3
import pandas as pd


st.title("Fake Job Posting Detector")
st.write("Paste any job description below and we will tell you if it is REAL or FAKE")


job_text = st.text_area(
    "Paste job description here",
    height=200,
    placeholder="Example: Urgent hiring! Work from home. Salary 60000/month..."
)

if st.button("Check this Job"):

    if job_text.strip() == "":
        
        st.warning("Please paste a job description first!")

    else:
        
        response = requests.post(
            "http://localhost:8000/check",
            json={"job_text": job_text}
        )

       
        result = response.json()

       
        if result['result'] == "FAKE":
            
            st.error(f"FAKE JOB DETECTED — {result['confidence_score']}% confidence")

        elif result['result'] == "SUSPICIOUS":
            
            st.warning(f"SUSPICIOUS JOB — {result['confidence_score']}% suspicious")

        else:
            
            st.success("This job looks REAL — No major red flags found")

        st.subheader("Reasons:")
        for reason in result['reasons'].split(','):
            st.write(f"- {reason.strip()}")


st.divider()
st.subheader("Past Checks History")


conn = sqlite3.connect('db.sqlite3')
df = pd.read_sql("SELECT result, confidence_score, reasons, checked_at FROM core_jobcheck", conn)

if len(df) == 0:
    st.write("No checks done yet. Paste a job above to start!")
else:
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Checked", len(df))
    col2.metric("Fake Jobs Found", len(df[df['result'] == 'FAKE']))
    col3.metric("Real Jobs", len(df[df['result'] == 'REAL']))

    
    st.bar_chart(df['result'].value_counts())

    
    st.dataframe(df)