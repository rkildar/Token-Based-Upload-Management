import reflex as rx


class AdminState(rx.State):
    users: list[str] = ["user1@example.com", "user2@example.com"]
    tokens: list[str] = ["tok_abc123", "tok_def456", "tok_xyz789"]
    departments: list[str] = ["HR", "Finance", "Engineering"]
    categories: list[str] = ["General", "Invoices", "Reports", "Images"]
    new_user: str = ""
    new_token: str = ""
    new_department: str = ""
    new_category: str = ""

    def add_item(self, item_type: str):
        if item_type == "user" and self.new_user:
            self.users.append(self.new_user)
            self.new_user = ""
        elif item_type == "token" and self.new_token:
            self.tokens.append(self.new_token)
            self.new_token = ""
        elif item_type == "department" and self.new_department:
            self.departments.append(self.new_department)
            self.new_department = ""
        elif item_type == "category" and self.new_category:
            self.categories.append(self.new_category)
            self.new_category = ""

    def remove_item(self, item_type: str, item: str):
        if item_type == "user":
            self.users.remove(item)
        elif item_type == "token":
            self.tokens.remove(item)
        elif item_type == "department":
            self.departments.remove(item)
        elif item_type == "category":
            self.categories.remove(item)