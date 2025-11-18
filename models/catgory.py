class Category:
    def __init__(self, name: str, tags: list[str]):
        self.name = name
        self.tags = tags

    def matches(self, note: str) -> bool:
        return any(tag in note.lower() for tag in self.tags)
