
import streamlit as st
import requests

# -----------------------------
# Configuration
# -----------------------------
API_URL = "http://127.0.0.1:8000"
BASE_PATH = "/api/v1"

st.set_page_config(
    page_title=" Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓  User Management")
st.caption("Streamlit frontend connected to FastAPI REST API")

# -----------------------------
# Helper function
# -----------------------------
def api_request(method, endpoint, **kwargs):
    try:
        response = requests.request(
            method,
            f"{API_URL}{endpoint}",
            **kwargs
        )

        if response.ok:
            if response.content:
                return response.json()
            return {"message": "Operation successful"}

        try:
            error = response.json()
        except ValueError:
            error = response.text

        st.error(f"API Error ({response.status_code}): {error}")
        return None

    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to FastAPI. Start the backend first.")
        return None


# -----------------------------
# Sidebar Navigation
# -----------------------------
menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Courses",
        "Search Course",
        "View Users",
        "Create User",
        "Update User",
        "Delete User"
    ]
)

# -----------------------------
# HOME
# -----------------------------
if menu == "Home":

    st.header("Welcome Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Welcome Message", use_container_width=True):
            result = api_request("GET", "/welcome")
            if result:
                st.success(result.get("message", result))

    with col2:
        if st.button("Greeting Message", use_container_width=True):
            result = api_request("GET", "/greet")
            if result:
                st.success(result.get("message", result))


# -----------------------------
# COURSES
# -----------------------------
elif menu == "Courses":

    st.header("📚 All Courses")

    if st.button("Load Courses"):
        result = api_request("GET", "/courses")

        if result is not None:
            st.json(result)


# -----------------------------
# SEARCH COURSE
# -----------------------------
elif menu == "Search Course":

    st.header("🔍 Search Course")

    course_id = st.number_input(
        "Enter Course ID",
        min_value=1,
        step=1
    )

    if st.button("Search Course"):

        result = api_request(
            "GET",
            f"/course",
            params={"course_id": int(course_id)}
        )

        if result is not None:
            st.success("Course Found")
            st.json(result)


# -----------------------------
# VIEW USERS
# -----------------------------
elif menu == "View Users":

    st.header("👨‍🎓 Student Details")

    if st.button("Get All Users"):

        result = api_request(
            "GET",
            f"{BASE_PATH}/users"
        )

        if result is not None:
            st.json(result)


# -----------------------------
# CREATE USER
# -----------------------------
elif menu == "Create User":

    st.header("➕ Create New User")

    with st.form("create_user_form"):

        username = st.text_input("Username")
        email = st.text_input("Email")

        submitted = st.form_submit_button("Create User")

        if submitted:

            if not username or not email:
                st.warning("Please enter username and email.")

            else:
                user_data = {
                    "username": username,
                    "email": email
                }

                result = api_request(
                    "POST",
                    f"{BASE_PATH}/insertUser",
                    json=user_data
                )

                if result is not None:
                    st.success("User created successfully!")
                    st.json(result)


# -----------------------------
# UPDATE USER
# -----------------------------
elif menu == "Update User":

    st.header("✏️ Update User")

    with st.form("update_user_form"):

        user_id = st.number_input(
            "User ID",
            min_value=1,
            step=1
        )

        username = st.text_input("New Username")
        email = st.text_input("New Email")

        submitted = st.form_submit_button("Update User")

        if submitted:

            if not username or not email:
                st.warning("Please enter username and email.")

            else:
                user_data = {
                    "username": username,
                    "email": email
                }

                result = api_request(
                    "PUT",
                    f"{BASE_PATH}/user/{int(user_id)}/updateUser",
                    json=user_data
                )

                if result is not None:
                    st.success("User updated successfully!")
                    st.json(result)


# -----------------------------
# DELETE USER
# -----------------------------
elif menu == "Delete User":

    st.header("🗑️ Delete User")

    user_id = st.number_input(
        "Enter User ID",
        min_value=1,
        step=1
    )

    confirm = st.checkbox("I confirm that I want to delete this user")

    if st.button("Delete User", type="primary"):

        if confirm:

            result = api_request(
                "DELETE",
                f"{BASE_PATH}/user/{int(user_id)}/deleteUser"
            )

            if result is not None:
                st.success("User deleted successfully!")
                st.json(result)

        else:
            st.warning("Please confirm before deleting.")
