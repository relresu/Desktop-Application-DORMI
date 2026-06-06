from tkinter import *
from PIL import Image, ImageTk
from main import main
import sqlite3

def login_page():
      # Modernized color palette
      background_outside_frame = "#0F172A"  # Deep slate blue
      background = "#1E293B"                # Dark grey-blue for the card
      background_inside_frame = "#334155"   # Lighter slate for input fields
      text_light = "#F8FAFC"                # Clean white/off-white for text
      text_muted = "#94A3B8"                # Slate grey for subtitles
      accent_teal = "#0EA5E9"               # Vibrant cyan/teal for caret/buttons
      accent_hover = "#0284C7"              # Darker cyan for button hover

      root = Tk()
      root.title("Dormi Management System")
      root.geometry("1000x600")
      root.configure(bg=background_outside_frame)

      # ── Center frame ──────────────────────────────────────────────
      frame = LabelFrame(root, bg=background, highlightbackground="#475569", highlightthickness=1)
      frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=960, height=440)

      # ── Left: Image ───────────────────────────────────────────────
      img_raw = Image.open("Dormi.png")
      img_raw = img_raw.resize((600, 440))
      img = ImageTk.PhotoImage(img_raw)

      img_label = Label(frame, image=img, bd=0)
      img_label.pack(side=LEFT)

      # ── Right: Login form ─────────────────────────────────────────
      right = Frame(frame, bg=background)
      right.pack(side=LEFT, fill=BOTH, expand=True, padx=30)

      Label(right, text="🏠   Dormi", font=("Georgia", 20, "bold"),
            bg=background, fg=text_light).pack(anchor=W, pady=(60, 2))

      Label(right, text="Admin Login", font=("Arial", 10),
            bg=background, fg=text_muted).pack(anchor=W, pady=(0, 30))

      # Username
      Label(right, text="Username", font=("Arial", 10, "bold"),
            bg=background, fg=text_light).pack(anchor=W)

      username_entry = Entry(right, font=("Arial", 12),
                        bg=background_inside_frame, fg=text_light,
                        insertbackground=accent_teal,
                        relief=FLAT, bd=0)
      username_entry.pack(fill=X, ipady=8, pady=(4, 18))

      # Password
      Label(right, text="Password", font=("Arial", 10, "bold"),
            bg=background, fg=text_light).pack(anchor=W)

      password_entry = Entry(right, font=("Arial", 12),
                        bg=background_inside_frame, fg=text_light,
                        insertbackground=accent_teal,
                        relief=FLAT, bd=0, show="•")
      password_entry.pack(fill=X, ipady=8, pady=(4, 28))

      # Button
      btn = Button(right, text="Log In", font=("Arial", 11, "bold"),
                  bg=accent_teal, fg="#ffffff",
                  activebackground=accent_hover, activeforeground="#ffffff",
                  relief=FLAT, bd=0, cursor="hand2")
      btn.pack(fill=X, ipady=10)

      btn.bind("<Button-1>", lambda event: main())

      root.mainloop()

login_page()