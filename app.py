import streamlit as st
from PIL import Image
from io import BytesIO
import zipfile

st.title('Image Resizer- AI Automation')

uploaded_files = st.file_uploader("Upload Images", type=["jpg", "jpeg", "png", "webp"], accept_multiple_files=True)

col1, col2 = st.columns(2)

with col1:
    width = st.number_input("Enter the width for resizing (in pixels)", min_value=1, value=800)
    
with col2:
    height = st.number_input("Enter the height for resizing (in pixels)", min_value=1, value=600)
    
if uploaded_files and st.button("Resize Images"):
    
    zip_buffer = BytesIO()
    
    with zipfile.ZipFile(zip_buffer, "w") as zip_file:
        
        for file in uploaded_files:
            
            image = Image.open(file)
            
            resized = image.resize((width, height))
            
            img_buffer = BytesIO()
            
            image_format = image.format if image.format else "PNG"
            
            resized.save(img_buffer, format=image_format)
            
            zip_file.writestr(
                file.name,
                img_buffer.getvalue()
            )
            
    st.success(f"{len(uploaded_files)} images resized successfully!")

    st.download_button(
        label="Download Resized Images ZIP",
        data=zip_buffer.getvalue(),
        file_name="resized_images.zip",
        mime="application/zip"
    )