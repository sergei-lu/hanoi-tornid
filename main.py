# ==============================================================================
# PROJEKT: Matemaatilise seaduspärasuse uurimine Hanoi tornide näitel
# ==============================================================================

# --- Osa 1: Sergei (Симуляция пирамидки и проверка индукции) ---

def kysi_ketaste_arv():
    """Функция 1: Спрашивает у пользователя количество дисков (от 3 до 7)."""
    print("Исследование математической индукции на примере детской пирамидки")
    while True:
        vastus = input("Введите количество дисков (рекомендуется 5): ")
        if vastus.isascii() and vastus.isdigit() and len(vastus) <= 7:
            n = int(vastus)
            if 3 <= n <= 7:
                return n
            else:
                print("Ошибка: введите число от 3 до 7.")
        else:
            print("Ошибка: нужно ввести именно целое число.")


def lahenda_torn(n):
    """Функция 2: Пошагово перекладывает диски с помощью цикла."""
    algus_punkt = "A"
    sihtpunkt = "C"
    vahepunkt = "B"

    # Создаем словарь dict - три колышка пирамидки (torni_pulgad) и список list - это стопка дисков пирамидки
    pulgad = {
        algus_punkt: [],
        vahepunkt: [],
        sihtpunkt: []
    }
    
    # Надеваем диски на первый колышек (от самого большого к маленькому)
    for ketas in range(n, 0, -1):
        pulgad[algus_punkt].append(ketas)

    # Определяем порядок колышков для цикла - проверка на чётность
    # Если дисков нечётное количество, то первый ход маленького диска нужно делать на sihtpunkt 
    # Иначе башня соберётся не на том шпиле
    # Здесь строгое математическое свойство: если чередовать разрешенные ходы между 
    # тремя парами колышков строго по кругу, то башня гарантированно соберется сама собой без ошибок
    if n % 2 != 0:
        jarjekord = [algus_punkt, sihtpunkt, vahepunkt]
    else:
        jarjekord = [algus_punkt, vahepunkt, sihtpunkt]

    kokku_samme = 2**n - 1
    keskmine_samm = 2**(n - 1)  # Момент, когда двигаем самый большой диск

    # Счетчики шагов для трех этапов (для проверки индукции)
    sammud_alguses = 0
    sammud_keskel = 0
    sammud_lopus = 0

    print("\n--- Начинаем перекладывать диски ---")

    # Главный цикл по всем шагам
    for samm in range(1, kokku_samme + 1):
        # Выбираем два колышка для текущего хода
        if samm % 3 == 1:
            kust, kuhu = jarjekord[0], jarjekord[1]
        elif samm % 3 == 2:
            kust, kuhu = jarjekord[0], jarjekord[2]
        else:
            kust, kuhu = jarjekord[1], jarjekord[2]

        # Проверяем правило: нельзя класть большой диск на маленький
        if len(pulgad[kust]) == 0:
            kust, kuhu = kuhu, kust
        elif len(pulgad[kuhu]) > 0 and pulgad[kust][-1] > pulgad[kuhu][-1]:
            kust, kuhu = kuhu, kust

        # Перекладываем диск - добавить диски сверху командой .append() и снять самый верхний диск командой .pop()
        ketas = pulgad[kust].pop()
        pulgad[kuhu].append(ketas)

        # Считаем, к какому этапу относится этот ход
        if samm < keskmine_samm:
            sammud_alguses = sammud_alguses + 1
            etapp = "Этап 1 (до середины)"
        elif samm == keskmine_samm:
            sammud_keskel = sammud_keskel + 1
            etapp = "Этап 2 (главный диск)"
        else:
            sammud_lopus = sammud_lopus + 1
            etapp = "Этап 3 (после середины)"

        print(f"Шаг {samm} [{etapp}]: Диск {ketas} с {kust} на {kuhu}")

    if len(pulgad[sihtpunkt]) == n:
        print("\nВсе диски успешно перемещены.")
    else:
        print("\nОшибка: башня не собрана.")

    return sammud_alguses, sammud_keskel, sammud_lopus, kokku_samme

# --- Osa 2: German (Анализ функции и экспоненциального роста) ---

def kontrolli_induktsiooni(n, algus, kesk, lopp, kokku):
    # Считаем количество ходов для n-1 дисков
    eelmine = 0
    for i in range(n - 1):
        eelmine = 2 * eelmine + 1

    valem = 2**n - 1
    tulemus = algus + kesk + lopp

    print("\n--- Проверка математической закономерности ---")
    print("Количество дисков:", n)
    print("Первый этап:", algus)
    print("Второй этап:", kesk)
    print("Третий этап:", lopp)
    print("Ходов для n-1 дисков:", eelmine)
    print("Всего ходов:", tulemus)
    print("По формуле:", valem)

    if algus == eelmine and kesk == 1 and lopp == eelmine:
        print("Количество ходов на этапах совпадает с расчетом.")
    else:
        print("Количество ходов на этапах не совпадает.")

    if tulemus == valem and tulemus == kokku:
        print("Общее количество ходов совпадает с формулой.")
    else:
        print("Результаты не совпадают.")


def kuva_tabel():
    # Считаем количество ходов для разного количества дисков
    sammud = 0

    print("\n--- Таблица роста количества ходов ---")
    print("Диски | Расчет | Формула")

    for n in range(1, 8):
        sammud = 2 * sammud + 1
        valem = 2**n - 1
        print(n, "    |", sammud, "     |", valem)

    print("\nПри добавлении диска число ходов удваивается")
    print("и увеличивается еще на один ход.")


def leia_ketaste_arv():
    print("\n--- Расчет количества дисков по лимиту ходов ---")

    while True:
        vastus = input("Введите максимальное количество ходов (1-1000000): ")
        if vastus.isascii() and vastus.isdigit() and len(vastus) <= 7:
            piir = int(vastus)
            if 1 <= piir <= 1000000:
                break
        print("Введите целое число от 1 до 1000000.")

    n = 0
    sammud = 0
    jargmine = 2 * sammud + 1

    while jargmine <= piir:
        n = n + 1
        sammud = jargmine
        jargmine = 2 * sammud + 1

    jaak = piir - sammud
    puudu = jargmine - piir

    print("Максимальное количество дисков:", n)
    print("Необходимое количество ходов:", sammud)
    print("Оставшиеся ходы:", jaak)
    print("Для", n + 1, "дисков нужно ходов:", jargmine)
    print("Для следующего диска не хватает ходов:", puudu)


def main():
    n = kysi_ketaste_arv()
    algus, kesk, lopp, kokku = lahenda_torn(n)
    kontrolli_induktsiooni(n, algus, kesk, lopp, kokku)
    kuva_tabel()
    leia_ketaste_arv()


if __name__ == "__main__":
    main()
