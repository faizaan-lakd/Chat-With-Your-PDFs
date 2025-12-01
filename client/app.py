import streamlit as st
from components.upload import render_uploader
from components.historyDownload import render_history_download
from components.chatUI import render_chat

st.set_page_config(
    page_title="Chat with your PDF",
    layout="wide"
)
st.title("Chat with your PDF")

render_uploader()
render_chat()
render_history_download()
