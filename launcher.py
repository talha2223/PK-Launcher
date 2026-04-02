"""
PK LAUNCHER - Pakistan's #1 Minecraft Launcher
Simple, Lightweight, Fast
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import webbrowser
import os
import json
import subprocess
import threading
import requests

class PKLauncher:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("PK Launcher v1.0")
        self.root.geometry("900x700")
        self.root.configure(bg="#0f0f23")
        self.root.resizable(False, False)
        
        self.versions = ["1.21.1", "1.20.4", "1.19.4", "1.18.2", "1.16.5", "1.12.2", "1.8.9"]
        self.download_link = "https://download1349.mediafire.com/oqhcogznubvgvKtQK4PXb3bY9omHetMcq7AJusMC2ID_e_UAA9QUetMQ6ksm6tz6esZtkxSgWLnzOgD6k0Uc8-QE7mY5D-DqmaTOAO8b5FiasThjSeoobsvvT7xTxWqZ4d-VFBWhkgpeolSt3vQeb1mPuqKSGBQ1QhZRTEDc2t-bQJw/lf697f3ffjj6d9u/PKlauncher-1.1.0.exe"
        self.username = tk.StringVar(value="PK_Player")
        self.ram = tk.IntVar(value=2048)
        self.version = tk.StringVar(value="1.20.4")
        self.java_path = tk.StringVar(value="")
        self.status = tk.StringVar(value="Ready")
        self.progress = tk.IntVar(value=0)
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg="#0f0f23", height=100)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="🎮 PK LAUNCHER", font=("Arial", 36, "bold"),
                fg="#00d4ff", bg="#0f0f23").place(relx=0.5, rely=0.35, anchor="center")
        tk.Label(title_frame, text="Pakistan's #1 Minecraft Launcher",
                font=("Arial", 14), fg="#888", bg="#0f0f23").place(relx=0.5, rely=0.7, anchor="center")
        
        # Main Frame
        main_frame = tk.Frame(self.root, bg="#16213e", padx=50, pady=30)
        main_frame.pack(fill="both", expand=True, pady=20, padx=20)
        
        # Username
        tk.Label(main_frame, text="👤 Username:", font=("Arial", 14), fg="#fff", bg="#16213e").grid(row=0, column=0, sticky="w", pady=15)
        tk.Entry(main_frame, textvariable=self.username, font=("Arial", 14), bg="#1a1a2e", fg="#fff", 
                insertbackground="#fff", width=30).grid(row=0, column=1, pady=15, padx=10)
        
        # Version
        tk.Label(main_frame, text="📦 Version:", font=("Arial", 14), fg="#fff", bg="#16213e").grid(row=1, column=0, sticky="w", pady=15)
        version_combo = ttk.Combobox(main_frame, textvariable=self.version, values=self.versions, font=("Arial", 14), width=28)
        version_combo.grid(row=1, column=1, pady=15, padx=10)
        
        # RAM
        tk.Label(main_frame, text="💾 RAM (MB):", font=("Arial", 14), fg="#fff", bg="#16213e").grid(row=2, column=0, sticky="w", pady=15)
        ram_slider = tk.Scale(main_frame, from_=1024, to=8192, orient="horizontal", variable=self.ram,
                             font=("Arial", 10), bg="#16213e", fg="#00d4ff", length=250, troughcolor="#333")
        ram_slider.grid(row=2, column=1, pady=15, padx=10, sticky="w")
        tk.Label(main_frame, text="", font=("Arial", 12), fg="#00d4ff", bg="#16213e").grid(row=2, column=2, sticky="w")
        
        # Java Path
        tk.Label(main_frame, text="☕ Java Path:", font=("Arial", 14), fg="#fff", bg="#16213e").grid(row=3, column=0, sticky="w", pady=15)
        tk.Entry(main_frame, textvariable=self.java_path, font=("Arial", 12), bg="#1a1a2e", fg="#fff",
                insertbackground="#fff", width=30).grid(row=3, column=1, pady=15, padx=10, sticky="w")
        tk.Button(main_frame, text="📁 Browse", command=self.browse_java, bg="#00d4ff", fg="#000", 
                 font=("Arial", 10), cursor="hand2").grid(row=3, column=2, pady=15)
        
        # Progress Bar
        tk.Label(main_frame, text="📊 Status:", font=("Arial", 12), fg="#fff", bg="#16213e").grid(row=4, column=0, sticky="w", pady=10)
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress, maximum=100, length=300)
        self.progress_bar.grid(row=4, column=1, pady=10, padx=10, sticky="w")
        tk.Label(main_frame, textvariable=self.status, font=("Arial", 10), fg="#888", bg="#16213e").grid(row=4, column=2, sticky="w")
        
        # Buttons
        btn_frame = tk.Frame(main_frame, bg="#16213e")
        btn_frame.grid(row=5, column=0, columnspan=3, pady=30)
        
        tk.Button(btn_frame, text="▶  PLAY", command=self.play, font=("Arial", 18, "bold"),
                 bg="#00d4ff", fg="#000", padx=50, pady=15, cursor="hand2", borderwidth=0).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="⬇  DOWNLOAD LAUNCHER", command=self.download, font=("Arial", 12, "bold"),
                 bg="#ff6b35", fg="#fff", padx=20, pady=15, cursor="hand2", borderwidth=0).grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="💬 DISCORD", command=self.discord, font=("Arial", 12),
                 bg="#5865F2", fg="#fff", padx=20, pady=15, cursor="hand2", borderwidth=0).grid(row=0, column=2, padx=10)
        
        # Footer
        footer = tk.Frame(self.root, bg="#0a0a15", height=40)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)
        tk.Label(footer, text="© 2026 Team RealHackers | pk-lancher.web.app | discord.gg/8k2XDk8Z6q",
                font=("Arial", 10), fg="#555", bg="#0a0a15").place(relx=0.5, rely=0.5, anchor="center")
        
        self.root.mainloop()
    
    def browse_java(self):
        path = filedialog.askopenfilename(title="Select Java", filetypes=[("Java", "java.exe")])
        if path:
            self.java_path.set(path)
    
    def play(self):
        version = self.version.get()
        user = self.username.get() or "Player"
        ram = self.ram.get()
        self.status.set(f"Starting Minecraft {version}...")
        self.progress.set(50)
        messagebox.showinfo("PK Launcher", f"✅ Ready to play!\n\nVersion: {version}\nUser: {user}\nRAM: {ram} MB\n\nFull launcher coming soon!")
        self.progress.set(100)
        self.status.set("Ready")
    
    def download(self):
        self.status.set("Opening download page...")
        webbrowser.open(self.download_link)
        self.status.set("Ready")
    
    def discord(self):
        self.status.set("Opening Discord...")
        webbrowser.open("https://discord.gg/8k2XDk8Z6q")
        self.status.set("Ready")

if __name__ == "__main__":
    PKLauncher()
