import json
import app.repository as fm
import app.sytems as tm
tasks= fm.read_file()
def main():
    while True:
        choice= tm.show_menu()
        # print(choice)
        if choice == "1":
            new= tm.add_task()
            new["id"]= tasks[-1]["id"] + 1 if tasks else 1
            new["done"]= False
            tasks.append(new)
            
            fm.rewrite(tasks)
        
        elif choice == "2":
            tm.show_all_tasks(tasks)
        
        elif choice == "3":
            tm.complete_task(tasks)
            fm.rewrite(tasks)

        elif choice == "4":
            tm.delet_task(tasks)
            fm.rewrite(tasks)

        elif choice == "5":
            tm.show_statistics(tasks)

        elif choice == "6":
            print("Goodbye!")
            print("See you next time.")
            break
        else:
            print("invalide input")