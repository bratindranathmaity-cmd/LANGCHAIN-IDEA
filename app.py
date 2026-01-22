import streamlit as st
from langchain_helper import generate_restaurant_name_and_items

st.set_page_config(
    page_title="AI Restaurant Idea Generator",
    page_icon="🍽️",
    layout="centered",
)

st.title("🍽️ AI Restaurant Idea Generator")
st.markdown(
    "Select a cuisine from the sidebar and generate a unique restaurant idea."
)

# -------------------------------------------------
# Sidebar
# -------------------------------------------------
st.sidebar.image(
    "https://static.vecteezy.com/system/resources/previews/009/291/628/original/restaurant-logo-design-vector.jpg",
    width="stretch"
)
st.sidebar.title("Configuration")

cuisine = st.sidebar.selectbox(
    "Choose a cuisine",
    [
        "Indian", "Italian", "Chinese", "Mexican", "Thai",
        "Japanese", "Korean", "French", "Spanish", "Greek",
        "American", "Mediterranean", "Turkish", "Lebanese", "Vietnamese"
    ]
)

generate = st.sidebar.button("Generate Idea")

# -------------------------------------------------
# Main logic
# -------------------------------------------------
if generate:
    with st.spinner(f"Creating a {cuisine} restaurant idea..."):
        try:
            response = generate_restaurant_name_and_items(cuisine)

            st.divider()

            st.markdown("### 🍽️ Recommended Name")
            st.success(response["restaurant_name"])

            st.markdown("### ⭐ Signature Menu")

            if isinstance(response["menu_items"], list) and response["menu_items"]:
                for item in response["menu_items"]:
                    st.write(f"- {item}")
            else:
                st.warning("No menu items generated. Please try again.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")