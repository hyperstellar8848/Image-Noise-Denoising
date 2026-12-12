import tkinter as tk
from tkinter import filedialog, ttk, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
import os

class ImageDenoiseApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Noise and Denoising GUI")
        self.root.geometry("1100x750")
        
        self.image_path = None
        self.original_image = None
        self.noisy_image = None
        self.processed_image = None
        self.current_noise_type = "Gaussian"

        # --- پنل بالا: بارگذاری تصویر ---
        self.btn_load = tk.Button(root, text="Load Image / بارگذاری تصویر", command=self.load_image, font=("Arial", 11), bg="#e0e0e0")
        self.btn_load.pack(pady=10)

        # --- پنل میانی: نمایش ۳ تصویر (اصلی، نویزی، دی‌نویز شده) ---
        frame_images = tk.Frame(root)
        frame_images.pack(pady=5)

        self.panel_original = tk.Label(frame_images, text="Original Image", compound=tk.BOTTOM, font=("Arial", 10, "bold"))
        self.panel_original.grid(row=0, column=0, padx=10)

        self.panel_noisy = tk.Label(frame_images, text="Noisy Image", compound=tk.BOTTOM, font=("Arial", 10, "bold"))
        self.panel_noisy.grid(row=0, column=1, padx=10)

        self.panel_processed = tk.Label(frame_images, text="Denoised Image (Known Noise)", compound=tk.BOTTOM, font=("Arial", 10, "bold"))
        self.panel_processed.grid(row=0, column=2, padx=10)

        # --- پنل پایین: کنترل‌ها ---
        frame_controls = tk.LabelFrame(root, text="Noise & Denoising Controls / کنترل‌های تمرین", font=("Arial", 11), padx=10, pady=10)
        frame_controls.pack(fill="both", expand=True, padx=20, pady=10)

        # انتخاب نوع نویز (۶ نوع استاندارد تمرین)
        tk.Label(frame_controls, text="Select Noise Type:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w", pady=10)
        self.noise_combobox = ttk.Combobox(frame_controls, values=[
            "Gaussian", "Rayleigh", "Gamma", "Exponential", "Uniform", "Impulse (Salt & Pepper)"
        ], state="readonly", width=25)
        self.noise_combobox.grid(row=0, column=1, padx=10, pady=10)
        self.noise_combobox.set("Gaussian")

        # دکمه اعمال نویز
        self.btn_add_noise = tk.Button(frame_controls, text="1. Add Noise / اعمال نویز", command=self.apply_noise, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.btn_add_noise.grid(row=0, column=2, padx=10, pady=10)

        # دکمه دی‌نویز هوشمند (متناسب با نوع نویز)
        self.btn_denoise = tk.Button(frame_controls, text="2. Denoise (Based on Noise Type) / دی‌نویز هوشمند", command=self.apply_denoise, bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
        self.btn_denoise.grid(row=1, column=1, padx=10, pady=10)

        # دکمه ذخیره نتایج
        self.btn_save = tk.Button(frame_controls, text="3. Save Results / ذخیره نتایج با نام‌گذاری خودکار", command=self.save_images, bg="#FF9800", fg="white", font=("Arial", 10, "bold"))
        self.btn_save.grid(row=2, column=1, pady=15)

    def load_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif")])
        if file_path:
            img = cv2.imread(file_path)
            if img is None:
                messagebox.showerror("Error", "The selected file could not be opened as an image.")
                return
            self.image_path = file_path
            self.original_image = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            self.show_image(self.original_image, self.panel_original)
            self.panel_noisy.configure(image='', text="Noisy Image")
            self.panel_processed.configure(image='', text="Denoised Image (Known Noise)")
            self.noisy_image = None
            self.processed_image = None

    def show_image(self, img_array, panel):
        img_pil = Image.fromarray(img_array)
        img_pil = img_pil.resize((300, 300), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img_pil)
        panel.configure(image=img_tk)
        panel.image = img_tk

    def apply_noise(self):
        if self.original_image is None:
            messagebox.showerror("خطا", "لطفاً ابتدا یک تصویر بارگذاری کنید!")
            return

        self.current_noise_type = self.noise_combobox.get()
        img_float = self.original_image.astype(np.float32) / 255.0
        row, col, ch = img_float.shape

        if self.current_noise_type == "Gaussian":
            noisy = img_float + np.random.normal(0, 0.1, (row, col, ch))
        elif self.current_noise_type == "Rayleigh":
            scale = 0.1
            n1, n2 = np.random.normal(0, scale, (row, col, ch)), np.random.normal(0, scale, (row, col, ch))
            noisy = img_float + np.sqrt(n1**2 + n2**2)
        elif self.current_noise_type == "Gamma":
            noisy = img_float + np.random.gamma(2.0, 1.0/20.0, (row, col, ch))
        elif self.current_noise_type == "Exponential":
            noisy = img_float + np.random.exponential(1.0/15.0, (row, col, ch))
        elif self.current_noise_type == "Uniform":
            noisy = img_float + np.random.uniform(-0.1, 0.1, (row, col, ch))
        elif self.current_noise_type == "Impulse (Salt & Pepper)":
            noisy = img_float.copy()
            amount = 0.05
            num_pixels = row * col
            num_noisy = int(amount * num_pixels)
            pixel_indices = np.random.choice(num_pixels, num_noisy, replace=False)
            num_salt = num_noisy // 2
            flat_noisy = noisy.reshape(-1, ch)
            flat_noisy[pixel_indices[:num_salt]] = 1.0
            flat_noisy[pixel_indices[num_salt:]] = 0.0

        noisy = np.clip(noisy, 0, 1)
        self.noisy_image = (noisy * 255).astype(np.uint8)
        self.show_image(self.noisy_image, self.panel_noisy)

    def apply_denoise(self):
        if self.noisy_image is None:
            messagebox.showerror("خطا", "لطفاً ابتدا نویز را روی تصویر اعمال کنید!")
            return

        img_bgr = cv2.cvtColor(self.noisy_image, cv2.COLOR_RGB2BGR)

        # انتخاب فیلتر تخصصی بر اساس نوع نویز شناخته‌شده
        if self.current_noise_type == "Impulse (Salt & Pepper)":
            # بهترین گزینه برای نویز ضربه‌ای فیلتر میانه است
            processed = cv2.medianBlur(img_bgr, 3)
        elif self.current_noise_type == "Gaussian":
            # برای نویز گاوسی فیلتر گوسی یا بلور تعادلی
            processed = cv2.GaussianBlur(img_bgr, (5, 5), 0)
        else:
            # برای سایر نویزها (Rayleigh, Gamma, Exponential, Uniform) از فیلتر حفظ لبه یا میان‌گین پیشرفته استفاده می‌شود
            processed = cv2.bilateralFilter(img_bgr, 9, 75, 75)

        self.processed_image = cv2.cvtColor(processed, cv2.COLOR_BGR2RGB)
        self.show_image(self.processed_image, self.panel_processed)

    def save_images(self):
        if self.noisy_image is None or self.processed_image is None:
            messagebox.showerror("خطا", "تصویر نویزی یا دی‌نویز شده‌ای برای ذخیره وجود ندارد!")
            return
        
        dir_path = filedialog.askdirectory(title="Select Folder to Save Images / انتخاب پوشه برای ذخیره تصاویر")
        if dir_path:
            noise_tag = self.current_noise_type.split()[0].lower()
            
            noisy_filename = os.path.join(dir_path, f"noise_{noise_tag}.png")
            denoised_filename = os.path.join(dir_path, f"denoised_{noise_tag}.png")
            
            noisy_bgr = cv2.cvtColor(self.noisy_image, cv2.COLOR_RGB2BGR)
            cv2.imwrite(noisy_filename, noisy_bgr)
            
            processed_bgr = cv2.cvtColor(self.processed_image, cv2.COLOR_RGB2BGR)
            cv2.imwrite(denoised_filename, processed_bgr)
            
            messagebox.showinfo("موفقیت", f"فایل‌ها با نام‌های زیر ذخیره شدند:\n- {os.path.basename(noisy_filename)}\n- {os.path.basename(denoised_filename)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageDenoiseApp(root)
    root.mainloop()
