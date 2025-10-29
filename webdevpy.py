# student_app.py

import streamlit as st

# 🎓 Define Student class using OOP
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "D"

# 🖥️ Streamlit UI
st.title("🎓 Student Grade Calculator")

name = st.text_input("Enter student name")
marks = st.number_input("Enter marks", min_value=0, max_value=100)

if st.button("Calculate Grade"):
    student = Student(name, marks)
    st.success(f"{student.name} got grade: {student.grade()}")