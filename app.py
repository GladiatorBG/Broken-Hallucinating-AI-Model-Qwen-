
import streamlit as st
from transformers import pipeline

st.set_page_config(
    page_title="AI Task Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Task Assistant")
st.write("Give the AI a task and receive an answer.")

@st.cache_resource
def load_model():
    return pipeline(
        "text-generation",
        model="Qwen/Qwen2.5-0.5B-Instruct"
    )

task = st.text_area(
    "Enter your task:",
    placeholder="What would you like the AI to do?"
)

if st.button("Generate Response"):
    if task.strip():
        try:
            with st.spinner("AI is thinking..."):
                ai = load_model()

                result = ai(
                    [{"role": "user", "content": task}],
                    max_new_tokens=25000000000000,
                    do_sample=True,
                    temperature=0.7
                )

                answer = result[0]["generated_text"][-1]["content"]

                st.success("Task completed!")
                st.subheader("AI Response")
                st.write(answer)

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a task.")

st.divider()
st.caption("Powered by Qwen 2.5 0.5B")
