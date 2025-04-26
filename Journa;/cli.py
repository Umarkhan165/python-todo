from functions import get_todos, write_todos
import time
now =time.strftime("%b %d %Y %H:%M:%S")
print("It is : " ,now)
# import functions

while True:
    user_action = input("Type Add, Show, Edit, Complete or Exit: ")
    user_action=user_action.strip()
    if 'add' in user_action:
        todo= user_action[4:] # it is also called as row splitting which is used to do user_action after add (yu can do it in console)
        todos = get_todos()

        todos.append(todo + '\n')
        write_todos(todos, 'todos.txt')

    elif 'show' in user_action:
        todos = get_todos()
        new_todo = [item.strip('\n') for item in todos]
        for index, item in enumerate(new_todo):
            row = f"{index + 1}-{item}"
            print(row)

    elif 'edit' in user_action:
        number=int(user_action[5:])
        print(number)
        number= number - 1
        todos= get_todos()
        new_todo = input("Enter new todo: ") + '\n'
        todos[number] = new_todo
        write_todos(todos, 'todos.txt')

    elif 'complete' in user_action:
        number=int(user_action[9:])

        todos= get_todos()
        index=number-1
        todo_to_remove=todos[index].strip('\n')
        todos.pop(index)
        write_todos(todos, 'todos.txt')
        message=f"Todo {todo_to_remove} was removed from the list"
        print(message)

    elif 'exit' in user_action:
        break
    else:
        print("Command is not valid ! ")

print("bye!")

# Lecture Day 13:
# Decoupling Every programmer should Know:

# Day 16 3 Important Module
# Module index on Google for Python
# One is Globe
