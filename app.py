import tkinter as tk

app = tk.Tk()
app.title("Chat App")
app.geometry("400x600")

chat = tk.Text(app, state="disabled")
chat.pack(expand=True, fill="both")

entry = tk.Entry(app)
entry.pack(fill="x")

def send():
    msg = entry.get()
    if msg.strip() == "":
        return

    chat.config(state="normal")
    chat.insert("end", "You: " + msg + "\n")
    chat.insert("end", "Bot: I received your message 👍\n\n")
    chat.config(state="disabled")

    entry.delete(0, "end")

button = tk.Button(app, text="Send", command=send)
button.pack()

app.mainloop()