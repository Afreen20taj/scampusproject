import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================
# PAGE SETTINGS
# ============================================

st.set_page_config(
    page_title="Smart Campus System",
    layout="wide"
)

# ============================================
# SESSION STATE
# ============================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "students" not in st.session_state:
    st.session_state.students = []

# ============================================
# HOME PAGE
# ============================================

if st.session_state.page == "home":

    st.markdown("""
    <h1 style='text-align:center;
    color:#4B9CD3;
    font-size:60px;'>

    🎓 SMART CAMPUS
    INFORMATION SYSTEM

    </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h3 style='text-align:center;
    color:gray;'>

    Welcome to the Dashboard

    </h3>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")
    st.write("")

    col1, col2, col3 = st.columns(3)

    with col2:

        if st.button(
            "Enter Dashboard",
            use_container_width=True
        ):

            st.session_state.page = "dashboard"
            st.rerun()

# ============================================
# DASHBOARD PAGE
# ============================================

elif st.session_state.page == "dashboard":

    st.sidebar.title("📚 MENU")

    menu = st.sidebar.radio(
        "Select Module",
        [
            "Student Registration",
            "Course Enrollment",
            "Student Records",
            "Sorting & Searching",
            "Fees Portal",
            "Academic Records",
            "Directory Scanner",
            "Performance Analysis"
        ]
    )

    # ========================================
    # STUDENT REGISTRATION
    # ========================================

    if menu == "Student Registration":

        st.title("📝 Student Registration")

        name = st.text_input(
            "Enter Student Name"
        )

        student_id = st.text_input(
            "Enter Student ID"
        )

        marks = st.number_input(
            "Enter Marks",
            min_value=0,
            max_value=100
        )

        if st.button(
            "Register Student"
        ):

            if (
                name.strip() == ""
                or
                student_id.strip() == ""
            ):

                st.error(
                    "Please enter all credentials"
                )

            else:

                if marks >= 90:

                    grade = "A+"

                elif marks >= 75:

                    grade = "A"

                elif marks >= 60:

                    grade = "B"

                else:

                    grade = "C"

                student_data = {
                    "Student Name": name,
                    "Student ID": student_id,
                    "Marks": marks,
                    "Grade": grade
                }

                st.session_state.students.append(
                    student_data
                )

                st.success(
                    f"""
                    Student Registered Successfully

                    Student Name: {name}

                    Student ID: {student_id}

                    Marks: {marks}

                    Grade: {grade}
                    """
                )

    # ========================================
    # COURSE ENROLLMENT
    # ========================================

    elif menu == "Course Enrollment":

        st.title("📘 Course Enrollment")

        course = st.text_input(
            "Enter Course Name"
        )

        credits = st.number_input(
            "Enter Course Credits",
            step=1
        )

        if st.button("Enroll Course"):

            if credits <= 0:

                st.error(
                    "Please enter a positive value"
                )

            else:

                st.success(
                    "Course Enrolled Successfully"
                )

    # ========================================
    # STUDENT RECORDS
    # ========================================

    elif menu == "Student Records":

        st.title("📂 Student Records")

        if len(st.session_state.students) == 0:

            st.warning(
                "No student records found."
            )

        else:

            data = pd.DataFrame(
                st.session_state.students
            )

            st.dataframe(data)

    # ========================================
    # SORTING & SEARCHING
    elif menu == "Sorting & Searching":

        st.title("🔍 Sorting & Searching")

        numbers = st.text_input(
            "Enter Numbers separated by commas"
        )

        search = st.number_input(
            "Enter Number to Search",
            step=1
        )

        if st.button(
            "Run Sorting & Searching"
        ):

            num_list = list(
                map(
                    int,
                    numbers.split(",")
                )
            )

            # ====================================
            # BUBBLE SORT
            # ====================================

            bubble = num_list.copy()

            for i in range(len(bubble)):

                for j in range(
                    0,
                    len(bubble)-i-1
                ):

                    if bubble[j] > bubble[j+1]:

                        bubble[j], bubble[j+1] = (
                            bubble[j+1],
                            bubble[j]
                        )

            st.subheader("Bubble Sort")

            st.text(
                f"{bubble}"
            )

            # ====================================
            # SELECTION SORT
            # ====================================

            selection = num_list.copy()

            for i in range(len(selection)):

                min_index = i

                for j in range(
                    i+1,
                    len(selection)
                ):

                    if (
                        selection[j]
                        < selection[min_index]
                    ):

                        min_index = j

                selection[i], selection[min_index] = (
                    selection[min_index],
                    selection[i]
                )

            st.subheader("Selection Sort")

            st.text(
                f"{selection}"
            )

            # ====================================
            # LINEAR SEARCH
            # ====================================

            found_linear = False

            for i in range(len(num_list)):

                if num_list[i] == search:

                    st.success(
                        f"""
                        Element Found using
                        Linear Search
                        at Index {i}
                        """
                    )

                    found_linear = True

                    break

            if found_linear == False:

                st.error(
                    "Element Not Found"
                )

            # ====================================
            # BINARY SEARCH
            # ====================================

            sorted_list = sorted(num_list)

            low = 0

            high = len(sorted_list)-1

            found_binary = False

            while low <= high:

                mid = (low + high)//2

                if sorted_list[mid] == search:

                    st.success(
                        f"""
                        Element Found using
                        Binary Search
                        at Index {mid}
                        """
                    )

                    found_binary = True

                    break

                elif sorted_list[mid] < search:

                    low = mid + 1

                else:

                    high = mid - 1

            if found_binary == False:

                st.error(
                    "Element Not Found"
                ) 

    
    # ========================================
    # FEES PORTAL
    # ========================================

    elif menu == "Fees Portal":

        st.title("💰 Fees Portal")

        tuition = st.number_input(
            "Enter Tuition Fees"
        )

        hostel = st.number_input(
            "Enter hostel Fees"
        )

        transport = st.number_input(
            "Enter Transport Fees"
        )

        if st.button(
            "Calculate Total Fees"
        ):

            total = tuition + hostel+ transport

            st.success(
                f"Total Fees = {total}"
            )

    # ========================================
    # ACADEMIC RECORDS
    # ========================================

    elif menu == "Academic Records":

        st.title("📚 Academic Records")

        student_id = st.text_input(
            "Enter Student ID"
        )

        student_name = st.text_input(
            "Enter Student Name"
        )

        marks = st.number_input(
            "Enter Marks",
            min_value=0,
            max_value=100
        )

        if st.button(
            "Save Academic Record"
        ):

            if (
                student_id.strip() == ""
                or
                student_name.strip() == ""
            ):

                st.error(
                    "Please enter all credentials"
                )

            else:

                file_exists = os.path.exists(
                    "student_records.txt"
                )

                with open(
                    "student_records.txt",
                    "a"
                ) as file:

                    if not file_exists:

                        file.write(
                            "ID,Name,Marks\n"
                        )

                    file.write(
                        f"""
                        {student_id},
                        {student_name},
                        {marks}
                        """.replace("\n", "")
                    )

                    file.write("\n")

                st.success(
                    "Academic Record Saved Successfully"
                )

        st.write("")

        if os.path.exists(
            "student_records.txt"
        ):

            st.subheader(
                "Stored Academic Records"
            )

            with open(
                "student_records.txt",
                "r"
            ) as file:

                records = file.readlines()

            for record in records:

                st.text(
                    record.strip()
                )

            total_students = 0

            total_marks = 0

            highest_marks = -1

            top_student = ""

            for record in records[1:]:

                parts = (
                    record.strip().split(",")
                )

                if len(parts) == 3:

                    sid = parts[0]

                    sname = parts[1]

                    smarks = int(parts[2])

                    total_students += 1

                    total_marks += smarks

                    if smarks > highest_marks:

                     highest_marks = smarks

                     top_students = [sname]

                    elif smarks == highest_marks:

                     top_students.append(sname)

            if total_students > 0:

                average_marks = (
                    total_marks
                    /
                    total_students
                )

                st.write("")

                st.subheader(
                    "Generated Report"
                )

                st.success(
                    f"""
                    Total Students:
                    {total_students}

                    Average Marks:
                    {average_marks}

                    Top Student(s):
                    {", ".join(top_students)}

                    Highest Marks:
                    {highest_marks}
                    """
                )
    # ========================================
    # DIRECTORY SCANNER
    # ========================================

    elif menu == "Directory Scanner":

        st.title("📁 Directory Scanner")

        folder_path = st.text_input(
            "Enter Folder Path"
        )

        if st.button("Scan Directory"):

            if os.path.exists(folder_path):

                files = os.listdir(folder_path)

                st.success(
                    "Directory Scanned Successfully"
                )

                for file in files:

                    st.write(file)

            else:

                st.error(
                    "Invalid Folder Path"
                )

    # ========================================
    # PERFORMANCE ANALYSIS
    # ========================================

    elif menu == "Performance Analysis":

        st.title("📊 Performance Analysis")

        student_name = st.text_input(
            "Enter Student Name"
        )

        math = st.number_input(
            "Math Marks",
            min_value=0,
            max_value=100
        )

        science = st.number_input(
            "Science Marks",
            min_value=0,
            max_value=100
        )

        english = st.number_input(
            "English Marks",
            min_value=0,
            max_value=100
        )

        if st.button(
            "Analyze Performance"
        ):

            scores = np.array(
                [
                    math,
                    science,
                    english
                ]
            )

            mean_score = np.mean(scores)

            median_score = np.median(scores)

            std_dev = np.std(scores)

            st.success(
                f"""
                Student Name:
                {student_name}

                Mean Score:
                {mean_score}

                Median Score:
                {median_score}

                Standard Deviation:
                {std_dev}
                """
            )

            subjects = [
                "Math",
                "Science",
                "English"
            ]

            fig, ax = plt.subplots()

            ax.bar(
                subjects,
                scores
            )

            ax.set_title(
                f"{student_name}'s Performance"
            )

            st.pyplot(fig)