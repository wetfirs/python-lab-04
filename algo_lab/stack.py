class EmptyStackError(Exception):
    pass


class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise EmptyStackError("Нельзя извлечь элемент из пустого стека")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise EmptyStackError("Нельзя посмотреть вершину пустого стека")
        return self._items[-1]

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return len(self._items) > 0

    