import heapq
import timeit
import random
import copy

def min_connection_cost(cables):
    """
    Обчислює мінімальні витрати на з'єднання всіх кабелів. 
    На кожному кроці з'єднуються два найкоротші кабелі.
    
    :param cables: Список довжин кабелів
    :return: Мінімальна загальна вартість з'єднання
    """
    if not cables:
        return 0

    heapq.heapify(cables)  # Перетворюємо список на мін-купу
    total_cost = 0

    while len(cables) > 1:
        # Дістаємо два найкоротші кабелі
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        # Додаємо новий кабель назад у купу
        heapq.heappush(cables, cost)

    return total_cost

def min_connection_cost_with_sorting(cables):
    """
    Обчислює мінімальні витрати на з'єднання всіх кабелів, використовуючи сортування.
    
    :param cables: Список довжин кабелів
    :return: Мінімальна загальна вартість з'єднання
    """
    if not cables:
        return 0

    total_cost = 0

    while len(cables) > 1:
        # Сортуємо список кабелів
        cables.sort()

        # Дістаємо два найкоротші кабелі
        first = cables.pop(0)
        second = cables.pop(0)

        cost = first + second
        total_cost += cost

        # Додаємо новий кабель назад у список
        cables.append(cost)

    return total_cost


def benchmark():
    sizes = [100, 1000, 5000]
    for size in sizes:
        original = [random.randint(1, 1000) for _ in range(size)]

        heap_time = timeit.timeit(
            lambda: min_connection_cost(copy.deepcopy(original)),
            number=5
        )
        sort_time = timeit.timeit(
            lambda: min_connection_cost_with_sorting(copy.deepcopy(original)),
            number=5
        )

        print(f"📦 Кількість кабелів: {size}")
        print(f"⏱ Купа:     {heap_time:.4f} сек")
        print(f"⏱ Сортування: {sort_time:.4f} сек")
        print("-" * 40)


if __name__ == "__main__":
    benchmark()