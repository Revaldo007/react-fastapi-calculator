import tkinter

button_values =[
    ["AC","+/-","%","+"],
    ["7","8","9","x"],
    ["4","5","6","-"],
    ["3","2","1","+"],
    ["0",".","^","="]
]
right_symbols =["+","x","-","+","="]
top_symbols = ["AC","+/-","%"]

row_count =len(button_values)  #this give 5 rows
coloum_count =len(button_values[0]) #4

color_light_green="green"
color_blue="blue"
color_reay="gray"

#create a window 
window =tkinter.Tk()
window.title("calculator")
window.resizable(False,False) # can't resize the window

frame = tkinter.Frame(window)  #for creating the window
label = tkinter.Label(frame,text="0",font=("Arial",45),background=color_blue,
                      foreground=color_light_green,anchor="e")
label.grid(row=0,column=0,columnspan=coloum_count,sticky="we")
for row in range(row_count):
    for column in range(coloum_count):
        value =button_values[row][column]
        button = tkinter.Button(frame, text=value,font=("Arial",30),
                                width=coloum_count-1,height=1,
                                command =lambda value=value:button_click(value))
        button.grid(row=row+1,column=column)
frame.pack()
def button_click(value):
    pass
window.mainloop() # for window continue running


