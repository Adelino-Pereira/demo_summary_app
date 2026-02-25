import streamlit as st
import vertexai
from vertexai.generative_models import GenerativeModel

# 1. Setup Page
st.set_page_config(page_title="Meeting Summarizer")
st.title("📝 Meeting Transcript Summarizer")

# 2. Upload File
uploaded_file = st.file_uploader("Upload your transcript (.txt)", type=("txt"))

if uploaded_file is not None:
    # Read the file
    transcript = uploaded_file.read().decode("utf-8")
    
    if st.button("Generate Summary"):
        with st.spinner('Gemini is reading...'):
            # Initialize Vertex AI
            vertexai.init(project="project-77f01937-ae17-446e-acf", location="us-central1")
            model = GenerativeModel("gemini-1.5-flash")
            
            # Request Summary
            response = model.generate_content(f"Summarize this meeting transcript into Markdown: {transcript}")
            summary_md = response.text
            
            # 3. Display and Download
            st.markdown("### Summary")
            st.markdown(summary_md)
            
            st.download_button(
                label="Download Summary as Markdown",
                data=summary_md,
                file_name="summary.md",
                mime="text/markdown"
            )


