import json
import tkinter as tk
from tkinter import messagebox

FILE_NAME = "videos.txt"

# ---------- LOAD ----------
def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

# ---------- SAVE ----------
def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(videos, file, indent=4)

# ---------- REFRESH ----------
def refresh_list():
    listbox.delete(0, tk.END)
    for video in videos:
        listbox.insert(tk.END, f"🎬 {video['name']}   ⏱ {video['time']}")

# ---------- ADD ----------
def add_video():
    name = entry_name.get()
    time = entry_time.get()

    if not name or not time:
        messagebox.showerror("Error", "Fill all fields")
        return

    videos.append({"name": name, "time": time})
    save_data()
    refresh_list()

    entry_name.delete(0, tk.END)
    entry_time.delete(0, tk.END)

# ---------- DELETE ----------
def delete_video():
    try:
        selected = listbox.curselection()[0]
        videos.pop(selected)
        save_data()
        refresh_list()
    except:
        messagebox.showerror("Error", "Select a video")

# ---------- UPDATE ----------
def update_video():
    try:
        selected = listbox.curselection()[0]

        name = entry_name.get()
        time = entry_time.get()

        if not name or not time:
            messagebox.showerror("Error", "Fill all fields")
            return

        videos[selected] = {"name": name, "time": time}
        save_data()
        refresh_list()
    except:
        messagebox.showerror("Error", "Select a video")

# ---------- SEARCH ----------
def search_video():
    keyword = entry_search.get().lower()

    listbox.delete(0, tk.END)

    for video in videos:
        if keyword in video["name"].lower():
            listbox.insert(tk.END, f"🎬 {video['name']}   ⏱ {video['time']}")

# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("YouTube Manager 🎬")
root.geometry("600x550")
root.config(bg="#1e1e2f")   # dark bg

videos = load_data()

# ---------- TITLE ----------
title = tk.Label(root, text="YouTube Manager", font=("Arial", 20, "bold"),
                 bg="#1e1e2f", fg="#ffffff")
title.pack(pady=10)

# ---------- INPUT FRAME ----------
frame_input = tk.Frame(root, bg="#1e1e2f")
frame_input.pack(pady=10)

entry_name = tk.Entry(frame_input, width=25, font=("Arial", 12))
entry_name.grid(row=0, column=0, padx=10, pady=5)

entry_time = tk.Entry(frame_input, width=15, font=("Arial", 12))
entry_time.grid(row=0, column=1, padx=10, pady=5)

# ---------- BUTTON FRAME ----------
frame_buttons = tk.Frame(root, bg="#1e1e2f")
frame_buttons.pack(pady=10)

btn_style = {"font": ("Arial", 10, "bold"), "bd": 0, "width": 12}

tk.Button(frame_buttons, text="Add", bg="#4CAF50", fg="white",
          command=add_video, **btn_style).grid(row=0, column=0, padx=5)

tk.Button(frame_buttons, text="Update", bg="#2196F3", fg="white",
          command=update_video, **btn_style).grid(row=0, column=1, padx=5)

tk.Button(frame_buttons, text="Delete", bg="#f44336", fg="white",
          command=delete_video, **btn_style).grid(row=0, column=2, padx=5)

# ---------- SEARCH FRAME ----------
frame_search = tk.Frame(root, bg="#1e1e2f")
frame_search.pack(pady=10)

entry_search = tk.Entry(frame_search, width=30, font=("Arial", 12))
entry_search.grid(row=0, column=0, padx=10)

tk.Button(frame_search, text="Search 🔍", bg="#9C27B0", fg="white",
          command=search_video, **btn_style).grid(row=0, column=1, padx=5)

tk.Button(frame_search, text="Show All", bg="#607D8B", fg="white",
          command=refresh_list, **btn_style).grid(row=0, column=2, padx=5)

# ---------- LISTBOX ----------
frame_list = tk.Frame(root)
frame_list.pack(pady=10)

listbox = tk.Listbox(frame_list, width=65, height=15,
                     bg="#2b2b3c", fg="white",
                     font=("Arial", 11), selectbackground="#00adb5")

listbox.pack(side=tk.LEFT, fill=tk.BOTH)

scrollbar = tk.Scrollbar(frame_list)
scrollbar.pack(side=tk.RIGHT, fill=tk.BOTH)

listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

refresh_list()

# ---------- RUN ----------
root.mainloop()
