def is_prime(n: int) -> bool:
    """Проверяет, является  ли число n простым."""
    if n <= 1:
        return False
    # Перебираем делители от 2 до квадратного корня из n включительно
    return all( n % x != 0 for x in range(2,int(n**0.5)+1) )

print("Проверка на простоту чисел из отрезка [1, 20]:")
for num in range(1, 21):
    if is_prime(num):
        print(f"Число {num} - простое.")
    else:
        print(f"Число {num} - не простое.")