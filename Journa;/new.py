# print("Enter Todo: ")
# user_text=input()
# print(user_text)

# user_text=input("Enter the todo: ")
# print(user_text)

# user_text="Enter the TO-DO : "
# text=input(user_text)
# print(text)

# So we want to make multiple user inputs, one way to do this is :
# user_text="Enter todo: "
# todo1=input(user_text)
# todo2=input(user_text)
# todo3=input(user_text)
# todos=[todo1, todo2, todo3]
# print(todos)
# print(type(user_text))
# so we use Arrays for thsi purpose:

# user_text = "enter the todo: "
# while 2>1:
#      todo  =input(user_text)  # indentation: 4 times the space.
#      print(todo)
#      print("next>>>>")

# To Avoid Above we use True that it is always true:user_text = "enter the todo: "
# while True:
#      todo  =input(user_text)  # indentation: 4 times the space.
#      print(todo)
#      print("next>>>>")
todos = []
while True:
    user_action = input("Type Add ,Show,Edit,complete Or exit: ")
    match user_action:
        case 'add':
            with open('todos.txt', 'r') as file:
                todos = file.readlines()
            # file=open('todos.txt','r')
            # todos=file.readlines()
            # file.close()
            # We can

            todo = input("Enter a todo: ") + '\n'
            todos.append(
                todo)  # so we added the "\n" so that the data entered in the text get sto next line instead of overwriting it
            with open('todos.txt', 'w') as file:
                file.writelines(todos)
        case 'show':  # we use f string for removing teh spaces from the items
            #     print("Todo's: "len(todos))   this function tells you the length of the arrays we created like if we want to knwo how many items are in the array ,so we sue this to knwo lenght
            # And it does not even need any  for loop
            #     for index,item in enumerate(todos):
            #          row =f"{index+1}--{item}"
            #          print(row)

            # So all the above was showing simple stuff but we need to read these form the fiel so :
            file = open('todos.txt', 'r')
            todos = file.readlines()
            file.close()

            # new_todo=[]

            # for item in todos:
            #       new_item=item.strip('\n')
            #       new_todo.append(new_item)

            #  The above whole thing can be witten in a single line:
            new_todo = [item.strip('\n') for item in todos]

            print(todos)
            for index, item in enumerate(new_todo):
                item = item.strip('\n')
                row = f"{index + 1}--{item}"
                print(row)

        case 'edit':
            number = int(input("Enter the number of edit:"))
            number = number - 1
            new_todo = input("Enter :")
            todos[number] = new_todo
        case 'complete':
            number = int(input("Enter the number of Complete:"))
            todos.pop(number - 1)  # we can use clear(), remove(), pop() for removing

        case 'exit':
            print("bye! ")
            break

        # Now we want to improve user experiance by making the itens print by adding number lists :
# With the help of enumerate()??>>>>>which is a function
