"""
Бенчмарки на timeit:
очередь на list против deque, вставка в начало list против ll_prepend. Результат — таблицей в консоль и в data/lab10/bench.csv
"""

import timeit
from random import randint
from collections import deque
from src.lab10.linked_list import ll_prepend
from src.lab04.io_txt_csv import write_csv

def bench_queue(n):
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_dq = timeit.timeit(lambda: dq.popleft(), number=n)
    return (t_list, t_dq)


def bench_ll(n):
    lst = []
    head = None

    def prepend():
        nonlocal head
        head = ll_prepend(head, 0)

    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)
    t_ll = timeit.timeit(lambda: prepend, number=n)
    return (t_list, t_ll)

if __name__ == "__main__":
    res = []
    for n in [10_000, 100_000]:
        t_list, t_dq = bench_queue(n)
        res.append(["Удаление", n, t_list, t_dq, t_list / t_dq])
    for n in [10_000, 100_000]:
        t_list, t_ll = bench_ll(n)
        res.append(["Вставка", n, t_list, t_ll, t_list / t_ll])
    header = ("operation", "n", "list", "deque", "во сколько раз")
    write_csv(res,"data/lab10/bench.csv", header)

    #Вывод в консоль
    print(f"{'Операция':<12} {'n':>8} {'list':>12} "
      f"{'deque/ll':>12} {'Во сколько раз':>16}")

    for operation, n, t_list, t_other, ratio in res:
        print(f"{operation:<12} {n:>8} {t_list:>12.6f} "
          f"{t_other:>12.6f} {ratio:>16.2f}")