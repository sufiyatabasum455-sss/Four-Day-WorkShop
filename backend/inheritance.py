class parent:
    def __init__(self):
        self.value = "Parent class value"

    def display(self):
        print(self.value)

class child(parent):
    def __init__(self):
        super().__init__()
        self.child_value = "Child class value"

    def display_child(self):
        print(self.child_value)

object = child()
object.display()  # Output: Parent class value
object.display_child()  # Output: Child class value