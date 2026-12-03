def max_dragon_power(n):
    if n <= 3:
        return n

    power = 1
    while n > 4:
        power *= 3
        n -= 3

    power *= n
    return power


if __name__ == "__main__":
    n = int(input("Введите общее количество голов драконьей стаи N (0 < N < 100): "))
    
    if 0 < n < 100:
        result = max_dragon_power(n)
        print(f"Максимально возможная сила стаи: {result}")
    else:
        print("Ошибка: число N должно быть в диапазоне от 1 до 99.")
