import streamlit as st

# Page Configuration
st.set_page_config(page_title="Profile Card Generator", page_icon="👤")

# Title
st.title("👤 Profile Card Generator")

# Form (Frontend Input)
with st.form("profile_form"):
    name = st.text_input("Enter Your Name")
    bio = st.text_area("Enter Your Bio")
    image_url = st.text_input("Enter Image URL")

    submit = st.form_submit_button("Generate Profile Card")

# Backend Processing + Frontend Output
if submit:
    if name and bio and image_url:
        st.success("Profile Created Successfully!")

        # Profile Card
        st.markdown("---")
        st.markdown("## Profile Card")

        col1, col2 = st.columns([1, 2])

        with col1:
            st.image(image_url, width=200)

        with col2:
            st.markdown(f"### {name}")
            st.write(bio)

        st.markdown("---")

    else:
        st.error("Please fill all fields.")