
import streamlit as st
from transformers import pipeline

st.set_page_config(
    page_title="AI Task Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Task Assistant")
st.write("Enter a task and let the AI handle it.")

@st.cache_resource
def load_model():
    return pipeline(
        "text2text-generation",
        model="google/flan-t5-small"
    )

task = st.text_area(
    "Enter your task:",
    placeholder="What would you like the AI to do?"
)

if st.button("Generate Response"):
    if task.strip():
        with st.spinner("AI is thinking..."):
            try:
                ai = load_model()
                result = ai(
                    task,
                    max_new_tokens=200
                )

                st.success("Task completed!")
                st.subheader("AI Response")
                st.write(result[0]["generated_text"])

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a task first.")

st.divider()
st.caption("Powered by Google FLAN-T5")
