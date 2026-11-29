subject1 = input("Название первого предмета: ")
lessons1 = int(input("Количество занятий по первому предмету: "))
minutes1 = int(input("Продолжительность одного занятия (в минутах): "))

subject2 = input("Название второго предмета: ")
lessons2 = int(input("Количество занятий по второму предмету: "))
minutes2 = int(input("Продолжительность одного занятия (в минутах): "))
time_subject1 = lessons1 * minutes1
time_subject2 = lessons2 * minutes2
total_minutes = time_subject1 + time_subject2
total_hours = total_minutes / 60
available_hours = float(input("Доступное время на неделю (в часах): "))
if available_hours < total_hours:
    print("Ошибка: доступное время меньше суммарной нагрузки!")
    exit()
free_hours = available_hours - total_hours
print(f"Время по первому предмету: {time_subject1} минут")
print(f"Время по второму предмету: {time_subject2} минут")
print(f"Общая нагрузка: {total_minutes} минут ({total_hours:.2f} часов)")
print(f"Остаток свободного времени: {free_hours:.2f} часов")
print(f"Нагрузка за четыре недели: {total_hours * 4:.2f} часов")
