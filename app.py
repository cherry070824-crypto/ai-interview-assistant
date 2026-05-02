import streamlit as st
from questions import questions
from utils import calculate_score, find_missing_keywords

st.title("AI Interview Preparation Assistant")

# Select Role
role = st.selectbox("Select Role", list(questions.keys()))

# Select Question
selected_q = st.selectbox(
    "Choose a Question",
    [q["question"] for q in questions[role]]
)

# Get keywords + sample answer
keywords = []
ideal_answer = ""

for q in questions[role]:
    if q["question"] == selected_q:
        keywords = q["keywords"]
        ideal_answer = q["ideal_answer"]

# User input
answer = st.text_area("Your Answer")

# Evaluate button
if st.button("Evaluate"):

    score = calculate_score(answer, keywords)
    missing = find_missing_keywords(answer, keywords)

    # Score
    st.metric("Score", f"{score}%")

    # Missing keywords (clean format)
    st.subheader("Missing Keywords")
    for word in missing:
        st.write(f"• {word}")

    # Feedback
    st.subheader("Feedback")
    if score < 30:
        st.error("Your answer is very weak. Try including basic concepts.")
    elif score < 70:
        st.warning("Your answer is partially correct but missing key concepts.")
    else:
        st.success("Good answer! You covered most key points.")

    # Sample answer
    st.subheader("Sample Answer")
    st.write(ideal_answer)