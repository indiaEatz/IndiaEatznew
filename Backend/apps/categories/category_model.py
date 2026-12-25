
class Category:
    def __init__(self, category_id, name, description=None, image=None):
        self.category_id = category_id
        self.name = name
        self.description = description
        self.image = image

    def to_dict(self):
        return {
            "id": self.category_id,
            "name": self.name,
            "description": self.description,
            "image": self.image
        }
