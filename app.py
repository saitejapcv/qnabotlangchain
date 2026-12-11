# Q&A ChatBot

from langchain_groq import ChatGroq

# import gradio as gr
import streamlit as st

from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.6)

def get_llm_response(question: str):
    responses = llm.invoke(question)
    return responses.content

# Initializing the streamlit app

# demo = gr.Interface(
#     fn = get_llm_response,
#     inputs = gr.Textbox(label="Input", placeholder="Type the question here"),
#     outputs= gr.Textbox(label="The response is"),
#     title= "Langchain Application",
#     submit_btn= "Ask the question",
# )

st.set_page_config(page_title="Q&A Chatbot")

st.header("Langchain Application")

input = st.text_input("Input", key="input")

submit = st.button("Ask the question")

if submit:
    response = get_llm_response(input)
    st.subheader("The response is")
    st.write(response.content)

# if __name__ == "__main__":
#     demo.launch()