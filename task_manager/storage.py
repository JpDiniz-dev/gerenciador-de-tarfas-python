import json
import os
from task_manager.models import Task

DATA_FILE = "data/tasks.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            data = json.loads(content)
            return [Task(**t) for t in data]
    except json.JSONDecodeError:
        print("Arquivo corrompido ou inválido. Usando lista vazia.")
        return []

def save_data(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in tasks], f, indent=4, ensure_ascii=False)
def add_tasks(tasks):
    title = input("Titulo da tarefa: ")
    priority = input("Prioridade (1-5): ")

    try:
        priority= int(priority)
    except: 
        priority = 1
    new_id = max([t.id for t in tasks], default=0) + 1
    new_task = Task(new_id, title, priority)
    tasks.append(new_task)
    print("Tarefa adicionada!")

def list_tasks(tasks):
    if not tasks:
        print("Nenhuma tarefa encontrada.")
        return

    print("\n--- Tarefas ---")
    for t in tasks:
        status = "✓" if t.completed else "X"
        print(f"{t.id}. [{status}] {t.title} (Prioridade {t.priority})")

def complete_task(tasks):
    task_id = input("ID da tarefa a concluir: ")
    try:
        task_id = int(task_id)
    except:
        print("ID inválido!")
        return

    for t in tasks:
        if t.id == task_id:
            t.completed = True
            save_data(tasks)
            print("Tarefa concluida!")

        else:
            print("Tarefa não encontrada")

def edit_task(tasks):
    task_id = input("ID da tarefa a editar: ")
    try:
        task_id = int(task_id)
    except:
        print("ID inválido")
        return
    
    for t in tasks:
        if t.id == task_id:
            print(f"Editando: {t.title}")
            new_title = input("Novo título (deixe vazio para manter título atual): ")
            new_prio = input("Nova prioridade (1-5, deixe vazio para manter prioridade atual):")

            if new_title.strip():
                t.title = new_title

            if new_prio.strip():
                try:
                    t.priority = int(new_prio)
                except:
                    pass
        
            print("Tarefa atualizada!")
    
        else:
            print("Tarefa não encontrada")

def delete_task(tasks):
    task_id = input("ID da terefa a remover: ")
    try:
        task_id = int(task_id)
    except:
        print("ID inválido!")
        return

    for t in tasks:
        if t.id == task_id:
            tasks.remove(t)
            print("Tarefa removida!")
            return

        else:
            print("Tarefa não encontrada")