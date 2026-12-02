
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="AI Task Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Task Assistant")
st.write("Powered by Google Gemini")

# Connect to Gemini
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# Task input
task = st.text_area(
    "Enter your task:",
    height=150,
    placeholder="Describe what you want the AI to do..."
)

if st.button("Execute Task", type="primary"):
    if task.strip():

        with st.spinner("Gemini is processing your task..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=task,
                    config=types.GenerateContentConfig(
                        system_instruction=(
                            "You are an intelligent AI assistant. "
                            "Follow instructions carefully. "
                            "Give accurate, detailed answers. "
                            "If you are unsure about something, "
                            "admit that you don't know. "
                            "Never invent facts."
                        ),
                        max_output_tokens=2000
                    )
                )

                st.success("Task completed!")

                st.subheader("AI Response")
                st.markdown(response.text)

            except Exception as e:
                st.error(f"An error occurred: {e}")

    else:
        st.warning("Please enter a task.")

st.divider()
st.caption("AI Engine: Google Gemini 3.8 Flash")
