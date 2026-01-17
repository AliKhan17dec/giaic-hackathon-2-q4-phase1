import dataclasses

@dataclasses.dataclass
class Task:
    id: int
    title: str
    completed: bool = False
