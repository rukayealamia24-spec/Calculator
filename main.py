import tkinter as tk
from tkmacosx import Button
button_values=[
   ["AC", "+/-", "%", "/"],
   ["7", "8", "9", "x"],
   ["4", "5", "6", "-"],
   ["1", "2", "3", "+"],
   ["0", ".", "√", "="]
]

row_count = len(button_values)
col_count = len(button_values[0])

right_symbols=["/", "x", "-", "+", "="]
top_symbols=["AC", "+/-", "%"]

color_pink="#F6B6E5"
color_white="#FAFAE8"
color_blue="#C0EDF9"
color_yellow="#FAE7C2"
color_purple="#D2AFEF"
color_red="#E01735"
color_violet="#9142F8"
color_nice="#E01777"
color_maroon="#700919"

window=tk.Tk() #this gonna create the window(WOWW)
 #Better than Raylib!?

window.title("CALCULATOR_PINK")
window.resizable(False, False)

frame=tk.Frame(window)
label=tk.Label(frame, text="0", font=("Arial", 45), background=color_blue,
               foreground=color_maroon, anchor="e", width= col_count)

label.grid(row = 0, column=0, columnspan=col_count, sticky="we")

for row in range (row_count):
    for column in range(col_count):
        values = button_values[row][column]
        button = Button(frame, text=values, font=("Arial", 30),
                width=100, height=80,   # tkmacosx uses pixels, not characters
                command=lambda value=values: Buttonpressed(value))
        
        if values in right_symbols:
            button.configure(background=color_pink, foreground=color_nice)
        elif values in top_symbols:
            button.configure(background=color_pink, foreground=color_nice)
        else:
            button.configure(background=color_yellow, foreground=color_nice)    
        button.grid(row=row+1, column= column)
         
frame.pack()

A = "0"
B= None
operand = None

def clear_all():
    global A, B, operand
    A="0"
    B=None
    operand=None

def remove_unnecessary_zero(num):
    if num%1 == 0:
        return str(int(num))
    else:
        return str(num)
    
window.update()
window_height=window.winfo_height()
window_width=window.winfo_width()
screen_height = window.winfo_screenheight()
screen_width = window.winfo_screenwidth()

window_y= int((screen_height/2) - (window_height/2))
window_x=int((screen_width/2) - (window_width/2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

def Buttonpressed(value):
    global right_symbols, top_symbols, A, B, operand

    if value in right_symbols:
        if value=="=":
            if A is not None and operand is not None:
                B=label["text"]
                Aval = float(A)
                Bval = float(B)
                if operand =="+":
                    label["text"]=remove_unnecessary_zero(Aval + Bval)
                elif operand =="-":
                    label["text"]=remove_unnecessary_zero(Aval - Bval)
                elif operand =="x":
                    label["text"]=remove_unnecessary_zero(Aval*Bval)
                elif operand =="/":
                    label["text"]=remove_unnecessary_zero(Aval/Bval)           
                clear_all()

        elif value in "+-x/":
            if operand is None:
                A = label["text"]
                label["text"]="0"
                B = "0"       
            operand = value
    elif value in top_symbols:
        if value=="AC":
            clear_all()
            label["text"]=0
        elif value=="+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_unnecessary_zero(result)
        elif value=="%":
            result=float(label["text"])/100
            label["text"] = remove_unnecessary_zero(result)
                

    else:
        if value=="." :
            if value not in label["text"]:
                  label["text"]+=value
        

        elif value in "0123456789":
            if label["text"]=="0":
                label["text"]=value
            else:
                label["text"]+=value    

            
  
window.mainloop()