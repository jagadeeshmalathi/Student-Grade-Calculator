import streamlit as st

# Page settings
st.set_page_config(
    page_title="Student Grade Calculator",
    page_icon="🎓",
    layout="centered"
)

# App title
st.title("🎓 Student Grade Calculator")
st.write("Enter a mark between 0 and 100 to calculate the grade.")

# Mark input
mark = st.number_input(
    "Enter your mark:",
    min_value=0,
    max_value=100,
    step=1,
    value=None,
    placeholder="Example: 85"
)

# Calculate button
if st.button("Calculate Grade", use_container_width=True):

    if mark is None:
        st.warning("Please enter a mark before calculating.")

    else:
        # Grade calculation
        if mark >= 90:
            grade = "A"
            message = "Excellent performance!"
        elif mark >= 80:
            grade = "B"
            message = "Very good performance!"
        elif mark >= 70:
            grade = "C"
            message = "Good performance!"
        elif mark >= 60:
            grade = "D"
            message = "You passed, but there is room for improvement."
        else:
            grade = "E"
            message = "You need more practice. Keep trying!"

        # Display result
        st.success("Grade calculated successfully!")

        st.subheader("Result")
        st.write(f"**Entered Mark:** {mark}")
        st.write(f"**Grade:** {grade}")
        st.info(message)

# Footer
st.divider()
st.caption("Built using Python and Streamlit")