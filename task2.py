import random


def get_ticket_numbers(min_num, max_num, quantity):
    if not all(type(value) is int for value in (min_num, max_num, quantity)):
        return []

    if not (1 <= min_num <= max_num <= 1000):
        return []

    if not (1 <= quantity <= max_num - min_num + 1):
        return []

    return sorted(random.sample(range(min_num, max_num + 1), quantity))