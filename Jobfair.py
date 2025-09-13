import streamlit as st

# App Title
st.set_page_config(page_title="Job Fair Candidate Form", page_icon="💼")
st.title("💼 Candidate Walk-In Interview Form")
st.markdown("Please fill in your details so potential employers can reach out to you.")

# --- Candidate Basic Info ---
st.header("Personal Information")
name = st.text_input("Full Name")
email = st.text_input("Email Address")
age = st.slider("Age", min_value=18, max_value=65, value=25)

# --- Education ---
st.header("Education")
education_level = st.radio(
    "Highest Qualification",
    ["Bachelors", "Masters", "PhD"]
)

# --- Skills ---
st.header("Skill Sets")
skills = st.multiselect(
    "Select your skills (you can choose multiple)",
    ["Python", "Java", "C++", "JavaScript", "SQL", "Data Analysis", 
     "Machine Learning", "DevOps", "UI/UX", "Project Management", "Other"]
)

# --- Role and Experience ---
st.header("Career Details")
desired_role = st.text_input("Role you are seeking")
current_company = st.text_input("Current Employer (if any)")
notice_period = st.slider("Notice Period (in weeks)", min_value=0, max_value=12, value=4)
salary_expectation = st.slider("Expected Salary ($k per year)", min_value=20, max_value=500, value=60)
availability_to_start = st.date_input("Available to start from")

# --- Submit Form ---
if st.button("Submit"):
    if not name or not email or not desired_role:
        st.warning("Please fill in all required fields: Name, Email, and Role.")
    else:
        st.success(f"Thank you {name}! Your information has been submitted successfully.")
        st.write("### Summary of your details:")
        st.write(f"- **Name:** {name}")
        st.write(f"- **Email:** {email}")
        st.write(f"- **Age:** {age}")
        st.write(f"- **Education:** {education_level}")
        st.write(f"- **Skills:** {', '.join(skills) if skills else 'Not specified'}")
        st.write(f"- **Desired Role:** {desired_role}")
        st.write(f"- **Current Employer:** {current_company if current_company else 'Not working currently'}")
        st.write(f"- **Notice Period:** {notice_period} weeks")
        st.write(f"- **Salary Expectation:** ${salary_expectation}k/year")
        st.write(f"- **Availability to Start:** {availability_to_start}")
