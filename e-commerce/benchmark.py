import time
from sort import sort


def make_orders(n):
    orders = []
    for i in range(n):
        orders.append({"id": i, "price": n - i})
    return orders


sizes = [100, 500, 700]
algos = ["quick", "insert", "merge"]

for n in sizes:
    print(f"\nn = {n}:")
    for algo in algos:
        data = make_orders(n)
        start = time.time()
        sort(data, by="price", algo=algo)
        end = time.time()
        print(f"  {algo}: {(end - start) * 1000} ms")
