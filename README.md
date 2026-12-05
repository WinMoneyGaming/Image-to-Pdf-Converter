# 🖼️ Image to PDF Converter

A simple, user-friendly **Python desktop application** that converts multiple images into a single PDF document.

This project was developed to provide a convenient offline solution for converting images into PDF files without depending on paid online converter websites or subscriptions.

## ✨ Features

- 📂 **Multiple Image Selection:** Select multiple images from your computer.
- 📄 **PDF Conversion:** Convert multiple images into one PDF document.
- 🔢 **Image Ordering:** Maintain the selected image order in the generated PDF.
- 🖥️ **Desktop GUI:** Easy-to-use graphical interface.
- 🎨 **Modern UI:** Attractive frontend with CustomTkinter.
- 🖼️ **Image Processing:** Uses Pillow to handle image files.
- 💾 **Save PDF:** Save the generated PDF to your preferred location.
- 🔒 **Offline Functionality:** Convert images locally without requiring an online converter subscription.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CustomTkinter | Modern graphical user interface |
| Tkinter | Desktop application functionality |
| Pillow (PIL) | Image processing and handling |

## 📂 Project Structure

```text
Image-to-Pdf-Converter/
│
├── main.py
├── requirements.txt
└── README.md
```

*Note: Adjust the Python filename and folder structure according to your actual repository.*

## ⚙️ Installation and Setup

Follow these steps to run the application on your Windows computer.

### 1. Clone the Repository

```bash
git clone https://github.com/WinMoneyGaming/Image-to-Pdf-Converter.git
```

### 2. Navigate to the Project Folder

```bash
cd Image-to-Pdf-Converter
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

```bash
venv\Scripts\activate
```

### 4. Install Required Libraries

```bash
pip install -r requirements.txt
```

Alternatively, install the libraries manually:

```bash
pip install customtkinter pillow
```

### 5. Run the Application

```bash
python main.py
```

Replace `main.py` with your actual Python filename if it is different.

## 🎮 How to Use

1. Launch the Image to PDF Converter application.
2. Click the **Select Images** button.
3. Browse your computer and select multiple images.
4. Check the selected images and their order.
5. Arrange the images in the required sequence if the application provides ordering controls.
6. Click the **Convert to PDF** button.
7. Choose the destination and filename for your PDF.
8. Your PDF document is ready!

## 📸 Supported Image Formats

The application can support common image formats handled by Pillow, depending on the implementation:

- JPG / JPEG
- PNG
- BMP
- GIF
- TIFF
- WEBP

## 🎯 Learning Outcomes

Through this project, I practised:

- Python GUI development.
- Object-oriented programming (OOP).
- Working with CustomTkinter.
- Image processing using Pillow.
- File handling and directory management.
- Handling multiple image files.
- PDF generation.
- Building practical Windows desktop applications.

## 🔮 Future Improvements

- Drag-and-drop image selection.
- Image rotation and preview.
- Page size selection (A4, A3, Letter).
- PDF compression options.
- Image reordering with drag-and-drop.
- Windows executable installer (`.exe`).
- Dark and light themes.

## 👨‍💻 Developer

**Ravinder Verma**

MCA – Artificial Intelligence and Machine Learning

- **GitHub:** https://github.com/WinMoneyGaming/
- **Project Repository:** https://github.com/WinMoneyGaming/Image-to-Pdf-Converter
- **LinkedIn:** https://www.linkedin.com/in/ravinder-verma-01854742a/

## ⭐ Support

If you find this project useful, please consider giving it a ⭐ on GitHub.

---

**Built with ❤️ using Python and CustomTkinter.**
