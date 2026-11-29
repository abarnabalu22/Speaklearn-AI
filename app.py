import streamlit as st

st.set_page_config(
    page_title="SpeakLearn AI",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 SpeakLearn AI")
st.subheader("Your Voice-Based AI Learning Assistant")

st.write("Learn easily in Tamil and English!")

language = st.selectbox(
    "Choose your language",
    ["English", "Tamil", "Tamil + English"]
)

question = st.text_area(
    "Enter your question",
    placeholder="Type your learning question here..."
)

if st.button("Get Explanation"):
    if question.strip():
        st.success("Your question:")
        st.write(question)

        st.info(
            "Your AI explanation will appear here. "
            "AI integration will be added next."
        )
    else:
        st.warning("Please enter a question.")

st.divider()

st.subheader("📚 Learning Tools")

if st.button("Generate Summary"):
    st.write("Summary feature coming soon!")

if st.button("Take a Quiz"):
    st.write("Quiz feature coming soon!")