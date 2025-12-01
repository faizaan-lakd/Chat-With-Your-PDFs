import streamlit as st
from utils.api import upload_pdfs_api

def render_uploader():
    st.sidebar.header("Upload PDF Documents")
    uploaded_files = st.sidebar.file_uploader("Upload multiple PDF files", type=["pdf"], accept_multiple_files=True)

    if st.sidebar.button("Upload to Database") and uploaded_files:
        response = upload_pdfs_api(uploaded_files)
        if response.status_code == 200:
            st.sidebar.success("Files uploaded successfully!")
        else:
            st.sidebar.error("Failed to upload files. Please try again.")