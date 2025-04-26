import functions
import FreeSimpleGUI as sg
label=sg.Text("Type i a To-do")
input_box= sg.InputText(tooltip="Enter the todo")
add_button=sg.Button("Add")
# add_button=ag.Button("show")

window =sg.Window('My To-Do App', layout=[[label],[input_box,add_button]])
window.read()
window.close()


# The above window =sg.Window('My To-Do App', layout=[[label,input_box]])
# DO this : when i put a [] bracket again it creates a input box also again under that liek this :
# window =sg.Window('My To-Do App', layout=[[label],[input_box]])