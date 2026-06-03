class Stack:
    def __init__ (self, some_element=None):
        self.some_element = some_element


    """проверка стека на пустоту. Метод возвращает True или False"""
    def is_empty(self):
        if not self.some_element:
            return True
        return False

    """добавляет новый элемент на вершину стека. Метод ничего не возвращает"""
    def push(self, new_element):
        self.some_element.append(new_element)

    """удаляет верхний элемент стека. Стек изменяется. Метод возвращает верхний элемент стека"""
    def pop(self):
        return self.some_element.pop()

    """возвращает верхний элемент стека, но не удаляет его. Стек не меняется"""
    def peek(self):
        return self.some_element[-1]

    """возвращает количество элементов в стеке"""
    def size(self):
        return len(self.some_element)