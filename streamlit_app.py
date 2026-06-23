import streamlit as st

st.set_page_config(page_title="Community Hero", page_icon="🦸", layout="centered")

st.title("🦸 Community Hero")
st.subheader("Hyperlocal Problem Solver")

st.write(
    "Report local civic issues — potholes, water leaks, broken streetlights, "
    "garbage — and let AI help your community track and resolve them."
)

st.divider()

st.markdown("### 📸 Report an issue")
st.file_uploader("Upload a photo of the problem", type=["jpg", "jpeg", "png"])
st.text_input("Location (area / landmark)")
st.button("Submit report")

st.info("🚧 AI categorization and live tracking coming next.")
