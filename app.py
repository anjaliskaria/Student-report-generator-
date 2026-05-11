import streamlit as st
from student_db import conn, cursor

st.title("Student Report Generator")

name = st.text_input("Student Name")
roll = st.text_input("Roll Number")

maths=st.number_input("Maths",0, 100)
science = st.number_input("Science",0,100)
english =st.number_input("English",0,100)

if st.button("Generate report"):
    total = maths+science+english
    percentage = total/3

    if percentage >=90:
        grade= "A+"

    elif percentage >=75:
        grade="A"

    elif percentage >= 60:
        grade="B"

    else:
        grade ="C"

    cursor.execute("""
    INSERT INTO students
    (
    name,roll_no,maths,science,english,total,percentage,grade
    )
    VALUES(?,?,?,?,?,?,?,?)
    """,(
        name,
        roll,
        maths,
        science,
        english,
        total,
        percentage,
        grade
    ))

    conn.commit()

    st.success("Report Generated Successfully!")

    st.write("Total:", total)
    st.write("Percentage:", round(percentage,2))
    st.write("Grade:", grade)

