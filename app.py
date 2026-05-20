import streamlit as st
from content_gate import app

st.title("Content Quality Gate")

name = st.text_input("Your Name")
platform = st.selectbox("Platform", ["YouTube", "Instagram", "TikTok"])
strategy = st.text_area("Content Strategy")
script = st.text_area("Script")

if st.button("Analyze"):
    with st.spinner("Analyzing..."):
        result = app.invoke({
            "name": name,
            "platform": platform,
            "strategy": strategy,
            "script": script
        })

    if result["score"] >= 7:
        st.success(f"Approved! Score: {result['score']}/10")
    else:
        st.error(f"Rejected. Score: {result['score']}/10")
    
    st.write(result["report"])