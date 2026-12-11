
import streamlit as st  # type: ignore
import pandas as pd  # type: ignore

# =========================================
# 1. PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Grade Manager | Student Dashboard",
    page_icon="🎓",
    layout="wide"
)


# =========================================
# 2. CUSTOM CSS
# =========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f5f3ff, #eef2ff);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(120deg, #312e81, #6366f1);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 8px;
}

.hero p {
    color: #e0e7ff;
    font-size: 16px;
}

.section-title {
    color: #312e81;
    font-size: 23px;
    font-weight: 700;
    margin: 15px 0 5px 0;
}

.section-subtitle {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 18px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e0e7ff;
    box-shadow: 0 4px 12px rgba(49,46,129,0.06);
}

div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #e0e7ff;
}

.stButton button,
.stFormSubmitButton button {
    background: #4f46e5;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
    padding: 10px 22px;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #3730a3;
    color: white;
}

.records-count {
    display: inline-block;
    background: #e0e7ff;
    color: #3730a3;
    padding: 7px 14px;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# 3. SESSION STATE
# =========================================

if "students" not in st.session_state:
    st.session_state.students = []


# =========================================
# 4. GRADE CALCULATION
# =========================================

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


# =========================================
# 5. DASHBOARD HEADER
# =========================================

st.markdown("""
<div class="hero">
    <h1>🎓 Student Grade Manager</h1>
    <p>
        Manage student records, track academic performance
        and monitor class statistics.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================
# 6. CLASS OVERVIEW
# =========================================

st.markdown(
    '<div class="section-title">📊 Class Overview</div>',
    unsafe_allow_html=True
)

students = st.session_state.students

if students:

    marks = [s["Mark"] for s in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

else:

    average = 0
    highest = 0
    lowest = 0


col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(students))
col2.metric("Class Average", f"{average:.2f}")
col3.metric("Highest Mark", f"{highest:g}")
col4.metric("Lowest Mark", f"{lowest:g}")


# =========================================
# 7. ADD NEW STUDENT
# =========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">➕ Add New Student</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Enter student details to add a new academic record.'
    '</div>',
    unsafe_allow_html=True
)


with st.form("student_form", clear_on_submit=True):

    col1, col2, col3 = st.columns(3)

    with col1:
        name = st.text_input(
            "Student Name",
            placeholder="Enter student name"
        )

    with col2:
        course = st.text_input(
            "Course",
            placeholder="e.g. Python, Java, Data Science"
        )

    with col3:
        mark = st.number_input(
            "Marks",
            min_value=0,
            max_value=100,
            value=0,
            step=1
        )

    submitted = st.form_submit_button(
        "➕ Add Student",
        use_container_width=True
    )

    if submitted:

        if not name.strip():
            st.error("Please enter the student name.")

        elif not course.strip():
            st.error("Please enter the course name.")

        elif not 0 <= mark <= 100:
            st.error("Marks must be between 0 and 100.")

        else:

            student = {
                "Name": name.strip(),
                "Course": course.strip(),
                "Mark": mark,
                "Grade": get_grade(mark)
            }

            st.session_state.students.append(student)

            st.success(
                f"Student {name.strip()} added successfully!"
            )


# =========================================
# 8. STUDENT RECORDS
# =========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">📋 Student Records</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'View and manage student academic performance.'
    '</div>',
    unsafe_allow_html=True
)


if st.session_state.students:

    # Search students
    search = st.text_input(
        "🔍 Search Students",
        placeholder="Search by name or course..."
    )

    # Convert list into DataFrame
    df = pd.DataFrame(st.session_state.students)

    # Filter records
    if search.strip():

        df = df[
            df["Name"].str.contains(
                search, case=False, na=False
            )
            |
            df["Course"].str.contains(
                search, case=False, na=False
            )
        ]

    # Display record count
    st.markdown(
        f'<span class="records-count">'
        f'Total Records: {len(df)}'
        f'</span>',
        unsafe_allow_html=True
    )

    # Grade cell colors
    def style_grade(value):

        colors = {
            "A": "background-color: #dcfce7; color: #15803d;",
            "B": "background-color: #dbeafe; color: #1d4ed8;",
            "C": "background-color: #fef3c7; color: #b45309;",
            "D": "background-color: #ffedd5; color: #c2410c;",
            "E": "background-color: #fee2e2; color: #b91c1c;"
        }

        return (
            colors.get(value, "")
            + "font-weight: bold;"
        )

    # Style table
    styled_df = (
        df.style
        .map(style_grade, subset=["Grade"])
        .format({"Mark": "{:.0f}"})
        .set_properties(**{
            "padding": "12px",
            "font-size": "14px",
            "border-bottom": "1px solid #e5e7eb"
        })
        .set_table_styles([
            {
                "selector": "th",
                "props": [
                    ("background-color", "#312e81"),
                    ("color", "white"),
                    ("font-weight", "bold"),
                    ("padding", "14px"),
                    ("text-align", "left")
                ]
            }
        ])
    )

    # Display table
    st.table(styled_df)

else:

    st.info(
        "No student records found. Add your first student!"
    )


# =========================================
# 9. GRADE DISTRIBUTION
# =========================================

if st.session_state.students:

    st.markdown("---")

    st.markdown(
        '<div class="section-title">🏆 Grade Distribution</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Overview of student grades across the class.'
        '</div>',
        unsafe_allow_html=True
    )

    grade_order = ["A", "B", "C", "D", "E"]

    grade_counts = {
        grade: sum(
            1 for student in st.session_state.students
            if student["Grade"] == grade
        )
        for grade in grade_order
    }

    chart_data = pd.DataFrame({
        "Grade": grade_order,
        "Students": [grade_counts[g] for g in grade_order]
    })

    # Compact centered chart
    left, center, right = st.columns([1, 2, 1])

    with center:

        st.bar_chart(
            chart_data,
            x="Grade",
            y="Students",
            height=220,
            color="#6366F1"
        )


# =========================================
# 10. FOOTER
# =========================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#6366f1;
        font-size:13px;
        padding:10px;">
        🎓 Student Grade Manager | Built with Python & Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
