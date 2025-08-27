from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES
def change(text="type", src="English", dest="Select Language"):
    trans = Translator()
    trans1 = trans.translate(text, src=src, dest=dest)
    return trans1.text
def data():
    try:
        s = comb_sor.get()
        d = comb_des.get()
        msg = sor_txt.get(1.0, END)
        if msg.strip() == "":
            return
        text = change(text=msg, src=s, dest=d)
        des_txt.delete(1.0, END)
        des_txt.insert(END, text)
    except Exception as e:
        print(f"An error occurred: {e}")
root = Tk()
root.title("Google Translator")
root.geometry("1000x800")
root.config(bg="lightblue")
lab_txt = Label(root, text="Google Translator", font=("Arial", 40, "bold"), bg="lightblue", fg="black")
lab_txt.place(x=250, y=20)
frame = Frame(root, bg="lightblue")
frame.pack(side=BOTTOM, fill=BOTH, expand=True)
sor_txt = Text(frame, font=("Arial", 20), bg="white", fg="black", wrap=WORD)
sor_txt.place(x=20, y=50, width=450, height=250)
des_txt = Text(frame, font=("Arial", 20), bg="white", fg="black", wrap=WORD)
des_txt.place(x=520, y=50, width=450, height=250)
list_text = list(LANGUAGES.values())
comb_sor = ttk.Combobox(frame, values=list_text, font=("Arial", 14), state="readonly")
comb_sor.place(x=20, y=10, width=200)
comb_sor.set("Select Language")
comb_des = ttk.Combobox(frame, values=list_text, font=("Arial", 14), state="readonly")
comb_des.place(x=520, y=10, width=200)
comb_des.set("Select Language")
button = Button(frame, text="Translate", relief=RAISED, command=data, font=("Arial", 20, "bold"), bg="blue", fg="white")
button.place(x=400, y=320)
root.mainloop()