def hanoi(n, source, target, auxiliary, state):
    if n == 1:
        # Переміщення одного диска
        disk = state[source].pop()
        state[target].append(disk)
        print(f"Перемістити диск з {source} на {target}: {disk}")
        print(f"Проміжний стан: {state}")
    else:
        # Перемістити n-1 дисків з source на auxiliary
        hanoi(n - 1, source, auxiliary, target, state)
        
        # Перемістити найбільший диск з source на target
        disk = state[source].pop()
        state[target].append(disk)
        print(f"Перемістити диск з {source} на {target}: {disk}")
        print(f"Проміжний стан: {state}")
        
        # Перемістити n-1 дисків з auxiliary на target
        hanoi(n - 1, auxiliary, target, source, state)

def main():
    try:
        n = int(input("Input number of disks: "))
        if n < 0:
            print("Number of disks cannot be negative.")
            return

        # Початковий стан: диски на стрижні A (від найбільшого до найменшого)
        # Наприклад, для n=3: [3, 2, 1]
        state = {
            'A': list(range(n, 0, -1)),
            'B': [],
            'C': []
        }

        print(f"Початковий стан: {state}")
        
        # Запуск рекурсивного алгоритму
        hanoi(n, 'A', 'C', 'B', state)
        
        print(f"Кінцевий стан: {state}")

    except ValueError:
        print("Please, input integer number.")

if __name__ == "__main__":
    main()
