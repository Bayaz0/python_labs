"""
class Node — узел односвязного списка (только __init__)
функции над односвязным списком: ll_from_list, ll_to_list, ll_length, ll_prepend, ll_append, ll_insert, ll_remove, ll_reverse, ll_repr
"""

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_from_list(values: list) -> Node | None:
    """Собрать список из обычного list. ll_from_list([]) → None."""
    if not values:
        return None
    head = Node(values[0])
    cur = head
    for value in values[1:]:
        cur.next = Node(value)
        cur = cur.next
    return head


def ll_to_list(head) -> list:
    """Обратно: значения от головы к хвосту."""
    cur = head
    ls = []
    while cur is not None:
        ls.append(cur.value)
        cur = cur.next
    return ls

def ll_length(head) -> int:
    """Количество узлов, проходом от головы."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count

def ll_prepend(head, value) -> Node:
    """Добавить элемент в начало за O(1). Возвращает новую голову."""
    return Node(value, head)

def ll_append(head, value) -> Node:
    """Добавить элемент в конец. Допустимо O(n) проходом от head. Возвращает голову (для пустого списка — новую)."""
    if head is None:
        return Node(value)
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = Node(value)
    return head
    

def ll_insert(head, idx: int, value) -> Node:
    """
    Вставить элемент по индексу idx.
    Требования:
    допускается вставка в начало (idx == 0) и в конец (idx == ll_length(head));
    при индексе вне диапазона [0, len] — выбросить IndexError.
    """
    if idx == 0:
        return ll_prepend(head, value)

    if idx < 0:
        raise IndexError("Выход за пределы списка")
    
    cur_idx = 1
    prev = head
    while prev is not None and cur_idx < idx:
        prev = prev.next
        cur_idx += 1

    if cur_idx == idx and prev is not None:
        prev.next = Node(value, prev.next)
    else:
        raise IndexError("Выход за пределы списка")
    return head


def ll_remove(head, value) -> Node | None:
    """либо удалить первое вхождение значения value (если нет — ValueError, как у list.remove, либо ничего не делать, задокументировав поведение);"""
   
    if head == None:
        raise ValueError(f"Список пуст")
   
    if head.value == value:
        head = head.next
        return head
    
    prev = head
    cur = head.next
    while cur is not None:
        if cur.value == value:
            prev.next = cur.next
            cur.next = None
            return head
        prev = prev.next
        cur = cur.next
    raise ValueError(f"В списке нет значения {value}")

def ll_reverse(head) -> Node | None:
    """Развернуть список на месте, итеративно, тремя ссылками prev / cur / nxt. Копировать значения в list и собирать список заново — нельзя."""
    if head == None:
        return None
    prev = None
    cur = head
    next = head.next
    while next is not None:
        cur.next = prev
        prev = cur
        cur = next
        next = cur.next
    cur.next = prev
    return cur

def ll_repr(head) -> str:
    """
    Возвращает строковое представление, например:
    [1] -> [2] -> [3] -> None;
    для пустого списка — None.
    """
    values = ll_to_list(head)
    parts = [f"[{value}]" for value in values]
    parts.append("None")
    return " -> ".join(parts)

def ll_middle(head) -> Node | None:
    """средний узел за один проход двумя указателями (быстрый и медленный)"""
    pass

def ll_has_cycle(head) -> bool:
    """есть ли цикл, алгоритм Флойда, без множества посещённых"""
    pass

def rpn(expr: str) -> float:
    """калькулятор обратной польской записи на стеке: "3 4 + 2 *" → 14.0"""
    pass

if __name__ == "__main__":
    # Удаление из середины
    head = ll_from_list([10, 20, 30])
    head = ll_remove(head, 20)

    assert ll_to_list(head) == [10, 30]

    # Удаление первого элемента
    head = ll_remove(head, 10)

    assert ll_to_list(head) == [30]

    # Удаление последнего оставшегося элемента
    head = ll_remove(head, 30)

    assert head is None

    # Удаление последнего узла непустого списка
    head = ll_from_list([10, 20, 30])
    head = ll_remove(head, 30)

    assert ll_to_list(head) == [10, 20]

    # Удаление первого вхождения
    head = ll_from_list([1, 2, 3, 2])
    head = ll_remove(head, 2)

    assert ll_to_list(head) == [1, 3, 2]

    print("ll_remove: OK")