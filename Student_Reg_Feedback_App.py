import streamlit as st
import time
import datetime


def app_header():  

    Page_Title = st.set_page_config(page_title="Student Registration & Feedback", page_icon="🎓", layout="centered")
    st.title("🎓 Student Registration & Feedback App")
    st.subheader("""Welcome!""")
    st.markdown("""Please register by filling in your details below | Selecting a Program | Providing Feedback""")

    st.divider()


def calculate_age(dob):
    today = datetime.date.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return age


def registration_form():
    st.subheader("📝 Registration Form")

    surname = st.text_input("Surname")
    other_names = st.text_input("Other Names")
    dob = st.date_input(
            "Date of Birth",
            min_value=datetime.date(1990, 1, 1),
            max_value=datetime.date.today()
        )  
    # Age auto-detected from DOB
    age = calculate_age(dob)
    st.info(f"Age: **{age} years**")

    contact = st.text_input("Contact Information (Email / Phone)")

    transcript = st.file_uploader("Upload Transcript / ID", type=["pdf", "jpg", "png"])

    # Photo input (camera OR upload)
    st.markdown("📷 Student Photo")
    photo_option = st.radio(
        "Choose how you want to provide your photo:",
        ["Upload a photo", "Take a photo"],
        horizontal=True
    )

    photo = None
    if photo_option == "Upload a photo":
        photo = st.file_uploader("Upload a student photo", type=["jpg", "jpeg", "png"])
    else:
        photo = st.camera_input("Take a student photo")

    if photo:
        st.image(photo, caption="📸 Your photo", use_container_width=True)

    return {
        "surname": surname,
        "other_names": other_names,
        "age": age,
        "dob": dob,
        "contact": contact,
        "transcript": transcript,
        "photo": photo,
    }
   

def program_selection():
    st.subheader("📚 Program Selection")

    programs = [
        "Artificial Intelligence",
        "Blockchain Technology",
        "Cloud Computing",
        "Cybersecurity",
        "Data Science",
        "Internet of Things (IoT)",
        "Mobile App Development", 
        "Robotics",
        "Software Engineering",
        "Web Development",
    ]
    program = st.selectbox("Choose your program:", programs)
    agree = st.checkbox("I agree to the terms and conditions")

    return {"program": program, "agreed": agree}


def feedback_section():
    st.subheader("💬 Feedback")
    comments = st.text_area("Your comments")
    feedback = st.radio("How do you rate this app?", ["👍", "👎"])

    return {"comments": comments, "feedback": feedback}


def submit_section(all_data):
    total_steps = 5

    if st.button("Submit"):
        # Find missing fields (empty or None values)
        missing_fields = [field for field, value in all_data.items() if not value]

        st.markdown("---")

        if agree := all_data.get("agreed") is False:
            st.warning("⚠️ You must agree to the terms and conditions to proceed.")

        if missing_fields:
            st.warning("⚠️ Please fill in all required fields before submitting.")
            st.error("Missing fields: " + ", ".join(missing_fields))
        else:
            # Start progress
            for step in range(1, total_steps + 1):
                percent_complete = int((step / total_steps) * 100)
                st.progress(percent_complete)

            # Success message
            st.success("✅ Submission completed successfully!")

            # Display submitted info
            st.subheader("📋 Submitted Information")
            st.write(all_data)


def main():
    app_header()
    reg_data = registration_form()
    prog_data = program_selection()
    feed_data = feedback_section()

    all_data = {**reg_data, **prog_data, **feed_data}
    submit_section(all_data)


if __name__ == "__main__":
    main()
