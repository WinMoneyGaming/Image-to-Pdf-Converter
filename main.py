
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import customtkinter as ctk
import os


class ImageToPDFConverter:

    def __init__(self, root):
        self.root = root

        self.root.title("Image to PDF Converter")
        self.root.geometry("750x550")
        self.root.resizable(True, True)
        self.root.configure(fg_color="#87CEEB")

        self.image_paths = []

        self.create_widgets()

    # --------------------------------
    # CREATE GUI
    # --------------------------------

    def create_widgets(self):

        # Heading
        heading = ctk.CTkLabel(
            self.root,
            text="IMAGE TO PDF CONVERTER",
            font=("Comic Sans MS", 30, "bold"),
            fg_color="#7FFF00",
            text_color="#1F2937",
            corner_radius=3
        )
        heading.pack(pady=20, padx=20)

        # Subtitle
        subtitle = ctk.CTkLabel(
            self.root,
            text="Convert multiple images into a single PDF file",
            font=("Arial", 17),
            fg_color="#FFFFFF",
            text_color="#FF0000",
            corner_radius=8
        )
        subtitle.pack(pady=5)

        # Main Frame
        main_frame = ctk.CTkFrame(
            self.root,
            fg_color="white",
            border_width=1,
            border_color="#D1D5DB",
            corner_radius=15
        )

        main_frame.pack(
            padx=30,
            pady=20,
            fill="both",
            expand=True
        )

        # Listbox Heading
        ctk.CTkLabel(
            main_frame,
            text="Selected Images (Start To End):",
            font=("Arial", 15, "bold"),
            text_color="#1F2937"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        # Image List Frame
        list_frame = ctk.CTkFrame(
            main_frame,
            fg_color="white",
            corner_radius=8
        )

        list_frame.pack(
            fill="both",
            expand=True,
            padx=20
        )

        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        # Image Listbox
        self.image_listbox = tk.Listbox(
            list_frame,
            font=("Arial", 10),
            selectmode=tk.EXTENDED,
            height=12,
            yscrollcommand=scrollbar.set,
            bd=1,
            relief="solid",
            bg="#FFFFFF",
            fg="#1F2937",
            selectbackground="#2563EB",
            selectforeground="white"
        )

        self.image_listbox.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.config(
            command=self.image_listbox.yview
        )

        # --------------------------------
        # ROUNDED BUTTONS
        # --------------------------------

        button_frame = ctk.CTkFrame(
            main_frame,
            fg_color="white"
        )

        button_frame.pack(pady=18)

        # 1. ADD IMAGES BUTTON - BLUE
        ctk.CTkButton(
            button_frame,
            text="Add Images",
            command=self.add_images,
            width=100,
            height=40,
            corner_radius=20,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            text_color="white",
            font=("Arial", 15, "bold"),
            cursor="hand2"
        ).grid(
            row=0,
            column=0,
            padx=7
        )

        # 2. REMOVE SELECTED BUTTON - ORANGE
        ctk.CTkButton(
            button_frame,
            text="Remove Selected",
            command=self.remove_selected,
            width=100,
            height=40,
            corner_radius=20,
            fg_color="#EA580C",
            hover_color="#C2410C",
            text_color="white",
            font=("Arial", 15, "bold"),
            cursor="hand2"
        ).grid(
            row=0,
            column=1,
            padx=7
        )

        # 3. CLEAR ALL BUTTON - RED
        ctk.CTkButton(
            button_frame,
            text="Clear All",
            command=self.clear_all,
            width=100,
            height=40,
            corner_radius=20,
            fg_color="#DC2626",
            hover_color="#991B1B",
            text_color="white",
            font=("Arial", 15, "bold"),
            cursor="hand2"
        ).grid(
            row=0,
            column=2,
            padx=7
        )

        # --------------------------------
        # CONVERT TO PDF BUTTON - GREEN
        # --------------------------------

        ctk.CTkButton(
            main_frame,
            text="CONVERT TO PDF",
            command=self.convert_to_pdf,
            width=240,
            height=50,
            corner_radius=25,
            fg_color="#16A34A",
            hover_color="#15803D",
            text_color="white",
            font=("Arial", 25, "bold"),
            cursor="hand2"
        ).pack(pady=(0, 20))

        # Footer
        ctk.CTkLabel(
            self.root,
            text="Developed using Python | CustomTkinter | Pillow",
            font=("Arial", 10, 'bold'),
            text_color="#333333"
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

            # Preserve exact Listbox order
            # Do not sort the images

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

    ctk.set_appearance_mode("Light")
    ctk.set_default_color_theme("blue")

    root = ctk.CTk()

    app = ImageToPDFConverter(root)

    root.mainloop()
