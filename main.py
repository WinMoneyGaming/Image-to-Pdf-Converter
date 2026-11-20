import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import os

class ImageToPDFConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Image to PDF Converter")
        self.root.geometry("750x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#f2f4f7")

        self.image_paths = []
        self.create_widgets()
    # --------------------------------
    # CREATE GUI
    # --------------------------------
    def create_widgets(self):
        heading = tk.Label(
            self.root,
            text="IMAGE TO PDF CONVERTER",
            font=("Arial", 22, "bold"),
            bg="#f2f4f7",
            fg="#1f2937"
        )
        heading.pack(pady=20)
        subtitle = tk.Label(
            self.root,
            text="Convert multiple images into a single PDF file",
            font=("Arial", 11),
            bg="#f2f4f7",
            fg="#555555"
        )
        subtitle.pack(pady=5)
        main_frame = tk.Frame(
            self.root,
            bg="white",
            bd=1,
            relief="solid"
        )
        main_frame.pack(
            padx=30,
            pady=20,
            fill="both",
            expand=True
        )
        tk.Label(
            main_frame,
            text="Selected Images (Top to Bottom):",
            font=("Arial", 12, "bold"),
            bg="white"
        ).pack(anchor="w", padx=20, pady=(15, 5))
        # Image Listbox
        list_frame = tk.Frame(main_frame, bg="white")
        list_frame.pack(
            fill="both",
            expand=True,
            padx=20
        )
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.image_listbox = tk.Listbox(
            list_frame,
            font=("Arial", 10),
            selectmode=tk.EXTENDED,
            height=12,
            yscrollcommand=scrollbar.set,
            bd=1,
            relief="solid"
        )
        self.image_listbox.pack(
            side="left",
            fill="both",
            expand=True
        )
        scrollbar.config(
            command=self.image_listbox.yview
        )
        # Buttons
        button_frame = tk.Frame(
            main_frame,
            bg="white"
        )
        button_frame.pack(pady=15)
        tk.Button(
            button_frame,
            text="Add Images",
            command=self.add_images,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            relief="flat",
            cursor="hand2"
        ).grid(row=0, column=0, padx=5)
        tk.Button(
            button_frame,
            text="Remove Selected",
            command=self.remove_selected,
            bg="#ea580c",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            relief="flat",
            cursor="hand2"
        ).grid(row=0, column=1, padx=5)
        tk.Button(
            button_frame,
            text="Clear All",
            command=self.clear_all,
            bg="#dc2626",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12,
            relief="flat",
            cursor="hand2"
        ).grid(row=0, column=2, padx=5)
        # Convert Button
        tk.Button(
            main_frame,
            text="CONVERT TO PDF",
            command=self.convert_to_pdf,
            bg="#16a34a",
            fg="white",
            font=("Arial", 13, "bold"),
            width=25,
            height=2,
            relief="flat",
            cursor="hand2"
        ).pack(pady=(0, 20))
        # Footer
        tk.Label(
            self.root,
            text="Developed using Python | Tkinter | Pillow",
            font=("Arial", 9),
            bg="#f2f4f7",
            fg="#777777"
        ).pack(pady=8)
    # --------------------------------
    # ADD IMAGES
    # --------------------------------
    def add_images(self):
        files = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=[
                (
                    "Image Files",
                    "*.jpg *.jpeg *.png *.bmp *.tiff *.tif"
                ),
                ("All Files", "*.*")
            ]
        )
        # Preserve the order returned by the file dialog
        for file in files:
            if file not in self.image_paths:
                self.image_paths.append(file)
                self.image_listbox.insert(
                    tk.END,
                    os.path.basename(file)
                )
    # --------------------------------
    # REMOVE SELECTED IMAGES
    # --------------------------------
    def remove_selected(self):
        selected = self.image_listbox.curselection()
        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select an image to remove."
            )
            return
        for index in reversed(selected):
            self.image_listbox.delete(index)
            del self.image_paths[index]
    # --------------------------------
    # CLEAR ALL IMAGES
    # --------------------------------
    def clear_all(self):
        if not self.image_paths:
            return
        self.image_paths.clear()
        self.image_listbox.delete(0, tk.END)
    # --------------------------------
    # CONVERT IMAGES INTO PDF
    # --------------------------------
    def convert_to_pdf(self):
        if not self.image_paths:
            messagebox.showwarning(
                "No Images",
                "Please add images before converting."
            )
            return
        output_path = filedialog.asksaveasfilename(
            title="Save PDF File",
            defaultextension=".pdf",
            filetypes=[
                ("PDF Files", "*.pdf")
            ],
            initialfile="converted_images.pdf"
        )
        if not output_path:
            return

        converted_images = []
        try:
            # IMPORTANT:
            # Use image_paths directly.
            # Do not sort the images.
            # This preserves the exact top-to-bottom
            # order displayed in the Listbox.
            for image_path in self.image_paths:
                with Image.open(image_path) as img:
                    img = img.convert("RGB")
                    converted_images.append(
                        img.copy()
                    )
            if not converted_images:
                raise ValueError(
                    "No valid images found."
                )
            # First Listbox image = First PDF page
            converted_images[0].save(
                output_path,
                "PDF",
                save_all=True,
                append_images=converted_images[1:]
            )
            messagebox.showinfo(
                "Success",
                f"PDF created successfully!\n\n"
                f"Total Images: {len(converted_images)}\n\n"
                f"PDF pages follow the exact software list order.\n\n"
                f"Saved Location:\n{output_path}"
            )
        except Exception as e:
            messagebox.showerror(
                "Conversion Error",
                f"Unable to convert images.\n\n"
                f"Error: {str(e)}"
            )
        finally:
            for img in converted_images:
                img.close()
# --------------------------------
# RUN APPLICATION
# --------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageToPDFConverter(root)
    root.mainloop()
