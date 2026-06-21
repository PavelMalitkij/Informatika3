# TODO Напишите функцию find_common_participants
def find_common_participants(participants1, participants2, separator=','):
    list1=[name.strip() for name in participants1.split(separator)]#разбиваем строки на списки имен по заданному разделению
    list2 = [name.strip() for name in participants2.split(separator)]
    common_set=set(list1) & set(list2)#преобразуем списки во мн-ва и находим пересечения
    sorted_common= sorted(list(common_set))#преобразуем мн-во обратно в список и сортируем по алфавиту
    return sorted_common#возвращаем итоговый список

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# TODO Провеьте работу функции с разделителем отличным от запятой
result=find_common_participants(participants_first_group, participants_second_group,'|')
print("Общие учасьники:", result)