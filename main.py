import json
import tkinter
from tkinter import messagebox
import random
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_list += [random.choice(symbols) for _ in range(random.randint(2, 4))]
    password_list += [random.choice(numbers) for _ in range(random.randint(2, 4))]

    random.shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_to_file():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {website:{
        "email": email,
        "password": password,
    }}
    if len(website) == 0 or len(password) == 0:
        messagebox.showerror(title="Empty line", message="Please write all information.")
    else:
        is_ok = messagebox.askokcancel(title="Website", message=f"There are the details that you entered: \n"
                                                                f"Website: {website} \nEmail: {email} "
                                                                f"\nPassword: {password}")
        if is_ok:
            try:
                with open("data.json", "r") as file:
                    data = json.load(file)
            except FileNotFoundError:
                with open("data.json", "w") as file:
                    json.dump(new_data, file, indent=4)
            else:
                data.update(new_data)
                with open("data.json", "w") as file:
                    json.dump(data, file, indent=4)
            finally:
                website_entry.delete(0,"end")
                website_entry.focus()
                password_entry.delete(0,"end")
# ---------------------------- SEARCH LOGIN ------------------------------- #
def find_password():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showerror("Error", message="No Data File Found")
    else:
        website = website_entry.get()
        if website in data:
            website_login = data[website]
            messagebox.showinfo(title="Your login information", message=f"Email:{website_login["email"]}\n"
                                                                        f"Password:{website_login["password"]}")
        else:
            messagebox.showinfo(title="Your login information", message="No details for the website exists.")
# ---------------------------- UI SETUP ------------------------------- #
window = tkinter.Tk()
window.title("Password_manager")
window.config(padx=50, pady=50)

canvas = tkinter.Canvas(width=200, height=200)
logo_img =tkinter.PhotoImage(file="logo.png")
canvas.create_image(100, 100, image= logo_img)
canvas.grid(column=1, row=0)
#Labels
website_label = tkinter.Label(text="Website:" )
website_label.grid(column=0, row=1)
email_username_label = tkinter.Label(text="Email/Username:")
email_username_label.grid(column=0, row=2)
password_label = tkinter.Label(text="Password:")
password_label.grid(column=0, row=3)
#Entrys
website_entry = tkinter.Entry(width=35)
website_entry.grid(column=1, row=1)
website_entry.focus()
email_entry = tkinter.Entry(width=35)
email_entry.grid(column=1, row=2 )
email_entry.insert(0, "test@gmail.com")
password_entry = tkinter.Entry(width=35)
password_entry.grid(column=1, row=3)
#Buttons
generate_pass_buton = tkinter.Button(text="Generate password", command=generate_password,width= 15)
generate_pass_buton.grid(column=2, row=3)
add_button = tkinter.Button(text="Add", width=36, command=save_to_file)
add_button.grid(column=1, row=4, columnspan=2)
search_button = tkinter.Button(text="Search", command=find_password, width= 15)
search_button.grid(column=2, row=1)

window.mainloop()