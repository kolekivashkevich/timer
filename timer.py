import time

def stopwatch():
    print("Секундомер запущен. Нажмите Ctrl+C для остановки.")
    start = time.time()
    try:
        while True:
            elapsed = time.time() - start
            print(f"\rПрошло: {int(elapsed)} сек", end="")
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\nСекундомер остановлен. Итог: {int(time.time() - start)} сек.")


def timer(seconds):
    print(f"Таймер на {seconds} секунд запущен.")
    for remaining in range(seconds, 0, -1):
        print(f"\rОсталось: {remaining} сек", end="")
        time.sleep(1)
    print("\nВремя вышло! ⏰")


def main():
    print("Выберите режим:")
    print("1 - Секундомер")
    print("2 - Таймер")

    choice = input("Введите номер режима: ")

    if choice == "1":
        stopwatch()
    elif choice == "2":
        try:
            seconds = int(input("Введите количество секунд: "))
            timer(seconds)
        except ValueError:
            print("Ошибка: нужно ввести число.")
    else:
        print("Неверный выбор.")


if __name__ == "__main__":
    main()
