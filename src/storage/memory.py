from typing import List
from domain.model import Task

class MemoryStorage:
    def __init__(self):
        self.tasks: List[Task] = []
        self.last_id = 0

    def add_task(self, title: str) -> Task:
        self.last_id += 1
        task = Task(id=self.last_id, title=title)
        self.tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Task | None:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str) -> Task | None:
        task = self.get_task_by_id(task_id)
        if task:
            task.title = title
        return task

    def mark_task_as_complete(self, task_id: int) -> Task | None:
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
        return task

    def delete_task(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False
