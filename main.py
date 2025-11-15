from task_manager.models import Task
from task_manager.storage import load_data, save_data, add_tasks, edit_task, complete_task, delete_task, list_tasks

tasks = load_data()

def show_menu():
    print("\n=== Gerenciador de Tarefas ===")
    print("1. Adiconar tarefa")
    print("2. Listar tarefas")
    print("3. Marcar como concluida")
    print("4. Editar tarefa")
    print("5. Remover tarefa")
    print("6. Sair")

def main():
    while True:
        show_menu()
        option = int(input("Escolha uma opção: "))
        if option == 1:
            add_tasks(tasks)
        elif option == 2:
            list_tasks(tasks)
        elif option == 3:
            complete_task(tasks)
        elif option == 4:
            edit_task(tasks)
        elif option == 5:
            delete_task(tasks)
        elif option == 6:
            save_data
            print("Fechando... Até mais!")
            break
        else:
            print("Opção inválida!")
if __name__ == "__main__":
    main()