import tkinter as tk
from PIL import Image, ImageTk
import random
import string
import threading
import os
import platform
import subprocess
import time


def generate_variant2():
    blocks = []
    for _ in range(4):
        letters = random.choices(string.ascii_uppercase, k=3)
        digit = random.choice(string.digits)
        block_chars = letters + [digit]
        random.shuffle(block_chars)
        blocks.append("".join(block_chars))
    return "-".join(blocks)


def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(*rgb)


def fade_color(start, end, step, total_steps):
    return tuple(
        int(start[i] + (end[i] - start[i]) * step / total_steps) for i in range(3)
    )


class ZeldaKeyGen(tk.Tk):
    """Tkinter UI for Zelda-themed key generator with animations & WAV music."""

    def __init__(self, background_path="zelda.jpg", foreground_path="zelda_logo.png",
                 music_path="zelda_8bit.wav"):
        super().__init__()
        self.title("Zelda Key Generator")
        self.geometry("650x450")
        self.resizable(False, False)

        self.bg_img = None
        self.fg_img = None
        self.fg_original = None
        self.music_path = music_path

        self.logo_size = 120
        self.logo_direction = 1  

        self.base_color = "#1e3d2f"
        self.hover_color = "#2a5c44"

        # Load background
        try:
            image = Image.open(background_path).resize((650, 450))
            self.bg_img = ImageTk.PhotoImage(image)
            bg_label = tk.Label(self, image=self.bg_img)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as err:
            print(f"Could not load background: {err}")

        # Semi-transparent frame
        frame = tk.Frame(self, bg="black", bd=8)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        self.title_label = tk.Label(
            frame,
            text="Legend of Zelda Keygen",
            font=("Arial", 18, "bold"),
            fg="gold",
            bg="black",
        )
        self.title_label.pack(pady=5)

        # Key field
        self.key_var = tk.StringVar()
        self.key_entry = tk.Entry(
            frame,
            textvariable=self.key_var,
            font=("Courier", 18, "bold"),
            width=28,
            justify="center",
            bg="black",
            fg="lime",
        )
        self.key_entry.pack(pady=15)

        try:
            self.fg_original = Image.open(foreground_path)
            resized = self.fg_original.resize((self.logo_size, self.logo_size))
            self.fg_img = ImageTk.PhotoImage(resized)
            self.fg_label = tk.Label(frame, image=self.fg_img, bg="black")
            self.fg_label.pack(pady=10)
        except Exception as err:
            print(f"Could not load foreground image: {err}")
            self.fg_label = None

        self.gen_btn = tk.Button(
            frame,
            text="Generate Key",
            font=("Arial", 14, "bold"),
            command=self.generate_key,
            bg=self.base_color,
            fg="white",
            relief="flat",
            bd=0,
            padx=20,
            pady=10,
            cursor="hand2",
        )
        self.gen_btn.pack(pady=10)

        self.gen_btn.bind("<Enter>", self.start_fade_in)
        self.gen_btn.bind("<Leave>", self.start_fade_out)

        self.animate_title()
        if self.fg_label:
            self.animate_logo()

  
        self._init_music()

    def _init_music(self):
    
        if not os.path.exists(self.music_path):
            print("No music file found (place 'zelda_8bit.wav' in folder).")
            return

        def play_loop():
            while True:
                try:
                    if platform.system() == "Windows":
                        import winsound
                        winsound.PlaySound(self.music_path, winsound.SND_FILENAME | winsound.SND_SYNC)
                    elif platform.system() == "Darwin":
                        subprocess.call(["afplay", self.music_path])
                    else: 
                        subprocess.call(["aplay", self.music_path])
                except Exception as err:
                    print(f"Music error: {err}")
                    break

        threading.Thread(target=play_loop, daemon=True).start()

    def animate_title(self):
        current = self.title_label.cget("fg")
        self.title_label.config(fg="white" if current == "gold" else "gold")
        self.after(500, self.animate_title)

    def animate_logo(self):
        if not self.fg_original:
            return
        self.logo_size += self.logo_direction * 2
        if self.logo_size >= 140:
            self.logo_direction = -1
        elif self.logo_size <= 110:
            self.logo_direction = 1
        resized = self.fg_original.resize((self.logo_size, self.logo_size))
        self.fg_img = ImageTk.PhotoImage(resized)
        self.fg_label.config(image=self.fg_img)
        self.after(100, self.animate_logo)

    def fade_button(self, start_hex, end_hex, steps=10, delay=30):
        start_rgb = hex_to_rgb(start_hex)
        end_rgb = hex_to_rgb(end_hex)

        def step_animation(step=0):
            if step > steps:
                return
            color = fade_color(start_rgb, end_rgb, step, steps)
            self.gen_btn.config(bg=rgb_to_hex(color))
            self.after(delay, step_animation, step + 1)

        step_animation()

    def start_fade_in(self, event):
        self.fade_button(self.base_color, self.hover_color)

    def start_fade_out(self, event):
        self.fade_button(self.hover_color, self.base_color)

    def generate_key(self):
        
        self.key_var.set(generate_variant2())


if __name__ == "__main__":
    app = ZeldaKeyGen("zelda.jpg", "zelda_logo.png", "zelda_8bit.wav")
    app.mainloop()







