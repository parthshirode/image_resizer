# 🖼️ AI Image Resizer Automation

A simple AI-powered image processing automation built using **Python**, **Streamlit**, and **Pillow** that allows users to upload multiple images, resize them to custom dimensions, and download the processed images as a ZIP file.

## 🚀 Live Demo:
https://image-resizer-parth.streamlit.app

---

## 📌 Features

- Drag & Drop image upload
- Upload multiple images at once
- Supports JPG, JPEG, PNG, and WEBP formats
- Custom width and height selection
- Batch image resizing
- Download all resized images as a ZIP file
- User-friendly Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pillow (PIL)
- ZipFile
- BytesIO

---

## 📂 Project Structure

```text
image_resizer/
│
├── app.py
├── requirements.txt
├── README.md
└── assets/
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/image_resizer.git
cd image_resizer
```

### Create Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

---

## 📖 How It Works

1. Upload one or more images.
2. Enter desired width and height.
3. Click **Resize Images**.
4. Images are processed using Pillow.
5. Download the ZIP file containing all resized images.

---

## 🔄 Workflow

```text
Upload Images
       │
       ▼
Select Width & Height
       │
       ▼
Resize Images using Pillow
       │
       ▼
Create ZIP Archive
       │
       ▼
Download Resized Images
```

---

## 📸 Supported Formats

| Format | Supported |
|----------|----------|
| JPG | ✅ |
| JPEG | ✅ |
| PNG | ✅ |
| WEBP | ✅ |

---

## 🎯 Use Cases

- Social Media Content Preparation
- Website Image Optimization
- Dataset Preprocessing for AI/ML Projects
- Bulk Image Resizing
- Content Management Systems

---

## 🔮 Future Enhancements

- AI-based Image Enhancement
- Automatic Background Removal
- OCR Text Extraction
- Image Classification
- Object Detection
- Image Compression Options
- Aspect Ratio Lock

---

## 📦 Requirements

```txt
streamlit
pillow
```

---

## 🎥 Project Demonstration

For the assignment submission:

1. Upload multiple images.
2. Set custom dimensions.
3. Resize images.
4. Download ZIP file.
5. Show the generated output images.

---

## 👨‍💻 Author

**Parth Shirode**

- GitHub: https://github.com/parthshirode
- LinkedIn: Add your LinkedIn URL: https://linkedin.com/in/parth-shirode
---

## 📄 License

This project is developed for educational and assignment purposes.
