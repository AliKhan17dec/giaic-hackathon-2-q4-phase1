from storage.memory import MemoryStorage
from domain.model import Task
from typing import List

class TaskService:
    def __init__(self, storage: MemoryStorage):
        self.storage = storage

    def add_task(self, title: str) -> Task:
        if not title:
            raise ValueError("Task title cannot be empty.")
        return self.storage.add_task(title)

    def get_all_tasks(self) -> List[Task]:
        return self.storage.get_all_tasks()

    def update_task(self, task_id: int, title: str) -> Task | None:
        if not title:
            raise ValueError("Task title cannot be empty.")
        return self.storage.update_task(task_id, title)

    def mark_task_as_complete(self, task_id: int) -> Task | None:
        return self.storage.mark_task_as_complete(task_id)

    def delete_task(self, task_id: int) -> bool:
        return self.storage.delete_task(task_id)
