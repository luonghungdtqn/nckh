import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from googletrans import Translator
from gtts import gTTS
import os

translator = Translator()

def choose_image():
    file_path = filedialog.askopenfilename()

    if file_path:
        img = Image.open(file_path)
        img = img.resize((250, 250))
        img_tk = ImageTk.PhotoImage(img)

        panel.config(image=img_tk)
        panel.image = img_tk

        # ⚠️ cần có evaluate() từ notebook
        result = evaluate(file_path)
        words = result[0]

        caption_en = ' '.join([w for w in words if w not in ['<start>', '<end>']])
        caption_en = caption_en.capitalize()

        caption_vi = translator.translate(caption_en, dest='vi').text

        text_var.set("🧠 " + caption_vi)

        tts = gTTS(caption_vi, lang='vi')
        tts.save("demo_vi.mp3")
        os.system("start demo_vi.mp3")

root = tk.Tk()
root.title("AI Mô tả ảnh")
root.geometry("400x450")

title = tk.Label(root, text="📸 Image to Speech AI", font=("Arial", 16, "bold"))
title.pack(pady=10)

panel = tk.Label(root)
panel.pack(pady=10)

text_var = tk.StringVar()
caption_label = tk.Label(root, textvariable=text_var, wraplength=350)
caption_label.pack(pady=10)

btn = tk.Button(root, text="📂 Chọn ảnh", command=choose_image)
btn.pack(pady=20)

root.mainloop()

