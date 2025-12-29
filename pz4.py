import time
import logging
from functools import lru_cache


logging.basicConfig(level=logging.INFO, filename="py_log.log",filemode="w",
                    format="%(asctime)s %(levelname)s %(message)s")

def sum_list(l):
    sum = 0
    for i in l:
        if type(i) == int:
            sum += i
        else:
            sum += sum_list(i)
    return sum

li = [1, [2,3], [4, [5,6]], [-1, -5], 0]
print(sum_list(li))

def measure_time(func, *args):
    start_time = time.perf_counter()
    result = func(*args)
    end_time = time.perf_counter()
    elapsed_time = (end_time - start_time) * 1000
    logging.info(f"результат: {result}, время: {elapsed_time:.6f} мс")
    return result

def fib_it(n):
    l = [0, 1]
    if n <= 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, a + b
        l.append(b)
    return l[n]

@lru_cache(maxsize=None)
def fib_recursive(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    else:
        return fib_recursive(n - 1) + fib_recursive(n - 2)

print(measure_time(fib_recursive, 50))
print(measure_time(fib_recursive, 50))