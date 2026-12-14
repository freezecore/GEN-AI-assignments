"""
Week 1 · Day 4 — Student Grade Manager in Streamlit.

    streamlit run grade_app.py

Streamlit reruns this whole file on every click, so a plain `students = []`
would be emptied each time. The list lives in st.session_state instead,
which Streamlit keeps between reruns for as long as the browser tab is open.
"""

import streamlit as st


# Same grading scale as Day 2, unchanged.
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


st.title("Student Grade Manager")

# Created once per browser session; later reruns skip this and keep the list.
if "students" not in st.session_state:
    st.session_state.students = []

# Add student
with st.form("add", clear_on_submit=True):
    name = st.text_input("Name")
    # value=None leaves the box empty, so a forgotten mark is not saved as 0.
    # min_value / max_value make the box itself refuse anything outside 0-100.
    mark = st.number_input("Mark (0-100)", min_value=0, max_value=100, value=None, step=1)
    submitted = st.form_submit_button("Add")

if submitted:
    name = name.strip()
    if name == "":
        st.error("Name cannot be empty!")
    elif mark is None or mark < 0 or mark > 100:
        # The box already blocks out-of-range marks with its own message; this catches an empty one.
        st.error("Mark must be a number between 0 and 100.")
    else:
        st.session_state.students.append({"name": name, "mark": int(mark)})
        st.success(f"{name} added successfully!")

# Show results
students = st.session_state.students

if len(students) == 0:
    st.info("No student records found! Add a student above.")
else:
    marks = [student["mark"] for student in students]
    average = sum(marks) / len(marks)

    col1, col2, col3 = st.columns(3)
    col1.metric("Average", f"{average:.1f}")
    col2.metric("Highest", max(marks))
    col3.metric("Lowest", min(marks))

    st.table(
        [
            {"Name": student["name"], "Mark": student["mark"], "Grade": get_grade(student["mark"])}
            for student in students
        ]
    )
