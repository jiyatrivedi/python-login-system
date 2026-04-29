import tkinter as tk
from tkinter import messagebox
import sqlite3


# window
root = tk.Tk()
root.title("Login System")
root.state("zoomed")


# gradient background
bg = tk.Canvas(root, width=1920, height=1080)
bg.pack(fill="both", expand=True)

for i in range(0,1080):
    color = "#%02x%02x%02x" % (235-i//8, 242-i//10, 255)
    bg.create_line(0,i,1920,i, fill=color)



# database
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
username TEXT,
password TEXT
)
""")
conn.commit()



# functions
def register():

    username = user_entry.get()
    password = pass_entry.get()

    if username=="" or password=="":
        messagebox.showerror("Error","Fill all fields")
        return

    cursor.execute("INSERT INTO users VALUES (?,?)",(username,password))
    conn.commit()

    messagebox.showinfo("Success","Account Created Successfully")



def login():

    username = user_entry.get()
    password = pass_entry.get()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?",(username,password))
    result = cursor.fetchone()

    if result:
        open_dashboard(username)
    else:
        messagebox.showerror("Error","Invalid Username or Password")



# show hide password
show_pass = False

def toggle_password():

    global show_pass

    if show_pass:
        pass_entry.config(show="*")
        eye_btn.config(image=eye_open)
        show_pass = False
    else:
        pass_entry.config(show="")
        eye_btn.config(image=eye_close)
        show_pass = True




# DASHBOARD
def open_dashboard(username):

    dash = tk.Toplevel()
    dash.title("Dashboard")
    dash.state("zoomed")
    dash.configure(bg="#f1f5f9")



    # SIDEBAR
    sidebar = tk.Frame(dash, bg="#1e293b", width=220)
    sidebar.pack(side="left", fill="y")



    tk.Label(
        sidebar,
        text="My App",
        bg="#1e293b",
        fg="white",
        font=("Segoe UI",16,"bold")
    ).pack(pady=20)



    content = tk.Frame(dash, bg="#f1f5f9")
    content.pack(expand=True, fill="both")



    # DARK MODE
    dark_mode = False

    def toggle_dark_mode():
        nonlocal dark_mode

        if dark_mode:

            dash.configure(bg="#f1f5f9")
            sidebar.configure(bg="#1e293b")
            content.configure(bg="#f1f5f9")

            dark_btn.config(text="🌙 Dark Mode")

            dark_mode = False

        else:

            dash.configure(bg="#0f172a")
            sidebar.configure(bg="#020617")
            content.configure(bg="#0f172a")

            dark_btn.config(text="☀ Light Mode")

            dark_mode = True




    def clear():

        for widget in content.winfo_children():
            widget.destroy()



    def show_home():

        clear()

        card = tk.Frame(content, bg="white")
        card.place(relx=0.5, rely=0.4, anchor="center")

        card.config(padx=60,pady=40)

        tk.Label(
            card,
            text="Welcome 👋",
            font=("Segoe UI",24,"bold"),
            bg="white"
        ).pack(pady=10)

        tk.Label(
            card,
            text="You are successfully logged in",
            font=("Segoe UI",12),
            bg="white",
            fg="gray"
        ).pack()



    def show_profile():

        clear()

        card = tk.Frame(content, bg="white")
        card.place(relx=0.5, rely=0.4, anchor="center")

        card.config(padx=60,pady=40)


        # profile icon
        profile_img = tk.PhotoImage(file="profile.png")
        profile_img = profile_img.subsample(3,3)

        tk.Label(
            card,
            image=profile_img,
            bg="white"
        ).pack(pady=10)

        card.image = profile_img


        tk.Label(
            card,
            text="Profile",
            font=("Segoe UI",22,"bold"),
            bg="white"
        ).pack(pady=5)

        tk.Label(
            card,
            text="Username",
            font=("Segoe UI",11),
            bg="white"
        ).pack()

        tk.Label(
            card,
            text=username,
            font=("Segoe UI",13,"bold"),
            bg="white"
        ).pack(pady=10)



    def delete_account():

        confirm = messagebox.askyesno("Confirm","Delete Account?")

        if confirm:

            cursor.execute("DELETE FROM users WHERE username=?",(username,))
            conn.commit()

            messagebox.showinfo("Deleted","Account Deleted")

            dash.destroy()



    def logout():

        dash.destroy()



    def menu_button(text, command):

        tk.Button(
            sidebar,
            text=text,
            font=("Segoe UI",11),
            bg="#1e293b",
            fg="white",
            bd=0,
            anchor="w",
            padx=20,
            pady=12,
            activebackground="#334155",
            cursor="hand2",
            command=command
        ).pack(fill="x")



    menu_button("🏠 Home", show_home)
    menu_button("👤 Profile", show_profile)
    menu_button("🗑 Delete Account", delete_account)



    dark_btn = tk.Button(
        sidebar,
        text="🌙 Dark Mode",
        font=("Segoe UI",11),
        bg="#1e293b",
        fg="white",
        bd=0,
        anchor="w",
        padx=20,
        pady=12,
        activebackground="#334155",
        cursor="hand2",
        command=toggle_dark_mode
    )

    dark_btn.pack(fill="x")



    menu_button("🚪 Logout", logout)



    show_home()




# login card
frame = tk.Frame(root, bg="white")
frame.place(relx=0.5, rely=0.5, anchor="center")

frame.config(
    padx=70,
    pady=60,
    highlightbackground="#d9e2ef",
    highlightthickness=1
)



tk.Label(
    frame,
    text="Login",
    font=("Segoe UI",28,"bold"),
    bg="white",
    fg="#2c3e50"
).pack(pady=(0,5))


tk.Label(
    frame,
    text="Access your dashboard",
    font=("Segoe UI",11),
    bg="white",
    fg="#7f8c8d"
).pack(pady=(0,25))



tk.Label(
    frame,
    text="Username",
    font=("Segoe UI",10),
    bg="white",
    fg="#374151"
).pack(anchor="w")



user_frame = tk.Frame(frame, bg="#f1f5fb")
user_frame.pack(pady=10)


user_entry = tk.Entry(
    user_frame,
    font=("Segoe UI",12),
    bd=0,
    width=30
)

user_entry.pack(ipady=10, ipadx=8)




tk.Label(
    frame,
    text="Password",
    font=("Segoe UI",10),
    bg="white",
    fg="#374151"
).pack(anchor="w")



pass_frame = tk.Frame(frame, bg="#f1f5fb")
pass_frame.pack(pady=10)



pass_entry = tk.Entry(
    pass_frame,
    show="*",
    font=("Segoe UI",12),
    bd=0,
    width=28
)

pass_entry.pack(side="left", ipady=10, ipadx=8)



eye_open = tk.PhotoImage(file="eye_open.png")
eye_close = tk.PhotoImage(file="eye_close.png")

eye_open = eye_open.subsample(18,18)
eye_close = eye_close.subsample(18,18)



eye_btn = tk.Button(
    pass_frame,
    image=eye_open,
    bg="#f1f5fb",
    bd=0,
    cursor="hand2",
    command=toggle_password
)

eye_btn.pack(side="left", padx=6)




login_btn = tk.Button(
    frame,
    text="Login",
    font=("Segoe UI",12,"bold"),
    bg="#2563eb",
    fg="white",
    bd=0,
    width=28,
    cursor="hand2",
    activebackground="#1e40af",
    command=login
)

login_btn.pack(pady=15, ipady=8)



register_btn = tk.Button(
    frame,
    text="Create Account",
    font=("Segoe UI",12,"bold"),
    bg="#10b981",
    fg="white",
    bd=0,
    width=28,
    cursor="hand2",
    activebackground="#059669",
    command=register
)

register_btn.pack(ipady=8)



root.mainloop()