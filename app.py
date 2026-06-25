import streamlit as st
from PIL import Image

# Page Configuration
st.set_page_config(
    page_title="Cross-Modal Satellite Image Retrieval",
    page_icon="🛰️",
    layout="wide"
)

# Title
st.title("🛰️ Cross-Modal Satellite Image Retrieval System")

st.write(
    "Upload a satellite image (Optical, SAR, or Multispectral) "
    "to find similar images from the database."
)

# Sidebar
st.sidebar.title("Project Information")
st.sidebar.write("AI Based Satellite Image Retrieval")
st.sidebar.write("Supported Sensors:")
st.sidebar.write("• Optical")
st.sidebar.write("• SAR")
st.sidebar.write("• Multispectral")

# Upload Image
uploaded_file = st.file_uploader(
    "Choose a Satellite Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    st.subheader("Uploaded Image")
    st.image(image, caption="Input Image", use_container_width=True)

    if st.button("Search Similar Images"):
        st.success("Searching... (Functionality will be added in search.py)")