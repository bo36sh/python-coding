import tkinter

window = tkinter.Tk()
window.title("My first GUI program")

window.minsize(width=500, height=300)


label = tkinter.Label(window, text="I am a label widget", font="Arial 24 bold", fg="blue",bg="red")
label.pack()

button = tkinter.Button(window, text="I am a button")
button.pack()


myTextEntry = tkinter.Entry(window, width = 30).pack()

checkButton = tkinter.Checkbutton(window, text ="yes", bg = "orange", bd =1)

checkButton.pack()

options_list = ["UK", "JAPAN", "SINGAPORE", "MADAGASCAR"]
tkvar = tkinter.StringVar(window)
tkvar.set("Select a country")
tkinter.OptionMenu(window, tkvar, *options_list ).pack()

Radiobutton1 = tkinter.Radiobutton(window,text="male",padx = 20,variable="house", value=1).pack()
Radiobutton2 = tkinter.Radiobutton(window,text="female",padx = 20,variable="house", value=2).pack()

scrollbar = tkinter.Scrollbar(orient=tkinter.VERTICAL, command=tkinter.Scrollbar.set)
scrollbar.pack()
scrollbar = tkinter.Scrollbar(orient=tkinter.HORIZONTAL, command=tkinter.Scrollbar.set)
scrollbar.pack()

frame = tkinter.Frame(window)
frame.pack()

bottomframe = tkinter.Frame(window)
bottomframe.pack( side = tkinter.BOTTOM )

redbutton = tkinter.Button(frame, text="Red", fg="red")
redbutton.pack( side = tkinter.LEFT)


bluebutton = tkinter.Button(frame, text="Blue", fg="blue")
bluebutton.pack( side = tkinter.RIGHT )

blackbutton = tkinter.Button(bottomframe, text="Black", fg="black")
blackbutton.pack( side = tkinter.BOTTOM)
# import tkinter

# window = tkinter.Tk()
# window.title("My first GUI program")

# window.minsize(width=500, height=300)
# labelname = tkinter.Label(window, text="name", font="Arial 18 bold", fg="white",bg="orange")
# labelname.pack()
# myTextEntry = tkinter.Entry(window, width = 30).pack()
# labelnumber = tkinter.Label(window, text="number", font="Arial 18 bold", fg="white",bg="orange")
# labelnumber.pack()
# myTextEntry = tkinter.Entry(window, width = 30).pack()

window.mainloop()

import tkinter as tk

root = tk.Tk()
window_colour= "#0c035f"
root.config(bg=window_colour)
root.geometry('400x200')
root.resizable(10,10)
label = tk.Label(root, text="I am a label widget")
button = tk.Button(root, text="I am a button")
label.pack()
button.pack()
root.title("TextBox Input")

# inputFrame = tk.LabelFrame(root, bg="blue")
# inputFrame.pack()
# inputFrame.pack(pady=10)

frame_colour= "#abc123"
inputFrame=tk.LabelFrame(root,bg=frame_colour)
inputFrame.pack()
inputFrame.pack(pady=10)#to add padding vertically
name =tkinter.Entry(inputFrame,text="Enter your",width=20).pack()
def printInput():
    print("button click")
printButton = tk.Button(root, text = "Print", command = printInput)
printButton.pack()
frame = tk.Frame(root)
tk.Label(frame, text="Pack Demo of side and fill").pack()
tk.Button(frame, text="A").pack(side=tk.LEFT, fill=tk.Y)
tk.Button(frame, text="B").pack(side=tk.TOP, fill=tk.X)
tk.Button(frame, text="C").pack(side=tk.RIGHT,fill=tk.NONE)
tk.Button(frame, text="D").pack(side=tk.TOP, fill=tk.BOTH)
frame.pack()



root.mainloop()
