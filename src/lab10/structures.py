"""
стек — набор функций над list: stack_push, stack_pop, stack_peek, stack_is_empty
очередь — набор функций над collections.deque: queue_enqueue, queue_dequeue, queue_peek, queue_is_empty
is_balanced(s: str) -> bool — проверка скобочной последовательности через стек

Стек
обычный list;
вершина стека — последний элемент списка (st[-1])
Создание стека — st = []

Очередь
Структура данных «очередь» (FIFO) на базе collections.deque.
deque; голова очереди — левый край, queue_dequeue берёт элементы слева. Создание очереди — q = deque()
"""


from typing import Any
from collections import deque

def stack_push(st: list, item) -> None:
    """
    Добавить элемент на вершину стека.
    """
    st.append(item)

def stack_pop(st: list) -> Any:
    """
    Снять верхний элемент стека и вернуть его.
    Если стек пуст — выбросить понятное исключение (IndexError с вменяемым сообщением, а не голое pop from empty list)
    """
    if stack_is_empty(st):
        raise IndexError("Стек пуст, удаление невозможно")
    return st.pop()

def stack_peek(st: list) -> Any | None:
    """
    Вернуть верхний элемент без удаления.
    Если стек пуст — вернуть None (или тоже бросать исключение, но тогда это нужно описать в README).
    """
    if stack_is_empty(st):
            return None
    return st[-1]

def stack_is_empty(st: list) -> bool:
    """Вернуть True, если стек пуст, иначе False."""
    return not st

def is_balanced(s: str) -> bool:
    """
    Правильная ли скобочная последовательность для скобок (), [], {}.
    Остальные символы игнорируются. "([]{})" → True, "([)]" → False, "((" → False, "" → True. 
    Решение — одним проходом со стеком; без стека (удалять пары, пока удаляются) — не засчитывается.
    """
    stack = []
    brackets = {'{': '}', '[': ']', '(': ')'}
    for token in s:
        if token in brackets:
            stack_push(stack, token)
        elif token in brackets.values():
            last_token = stack_peek(stack)
            if brackets.get(last_token, None) == token:
                stack_pop(stack)
            else:
                return False
    return stack_is_empty(stack)
            

def queue_enqueue(q: deque, item) -> None:
    """Добавить элемент в конец очереди."""
    q.append(item)

def queue_dequeue(q: deque) -> Any:
    """
    Взять элемент из начала очереди и вернуть его.
    Если очередь пустая — выбросить понятное исключение (IndexError)
    """
    if queue_is_empty(q):
        raise IndexError("Попытка взять элемент: очередь пустая")
    return q.popleft()

def queue_peek(q: deque) -> Any | None:
    """
    Вернуть первый элемент без удаления.
    Если очередь пустая — вернуть None (или бросить исключение, но это нужно явно описать).
    """
    if queue_is_empty(q):
        return None
    return q[0]

def queue_is_empty(q: deque) -> bool:
    """Вернуть True, если очередь пуста."""
    return not q



if __name__ == "__main__":
    pass