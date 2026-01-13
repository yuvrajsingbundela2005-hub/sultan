import streamlit as st
import random

# Initialize session state variables
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = ""

st.title("🎲 Number Guessing Game")

st.write("I'm thinking of a number between 1 and 100. Can you guess it?")

# Input box for user guess
guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

# Button to submit guess
if st.button("Submit Guess"):
    st.session_state.attempts += 1
    if guess < st.session_state.number:
        st.session_state.message = "Too low!"
    elif guess > st.session_state.number:
        st.session_state.message = "Too high!"
    else:
        st.session_state.message = f"🎉 You won in {st.session_state.attempts} attempts!"
        # Reset game
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempts = 0

# Display feedback
st.write(st.session_state.message)