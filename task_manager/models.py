class Task:
    def __init__(self, id: int, title: str, priority: int = 1, completed: bool = False) -> None:
        if not isinstance(priority, int) or priority < 1:
            raise ValueError("priority deve ser um inteiro >= 1")
        self.id: int = id
        self.title: str = title
        self.priority: int = priority
        self.completed: bool = completed

    def __repr__(self) -> str:
        status = "✓" if self.completed else "X"
        return f"[{status}] {self.title} (prioridade {self.priority})"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "completed": self.completed
        }