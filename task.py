class Task:
    def __init__(self, id, title, description, priority, status="todo"):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority


    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority
        }

    @staticmethod
    def from_dict(data):
        if "priority" not in data:
            data["priority"] = "low"

        return Task(
            data["id"],
            data["title"],
            data["description"],
            data["priority"],
            data["status"]
        )