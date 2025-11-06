import pathlib

#Оголошення функції для обчислення загальної і середньої суми заробітної плати
def total_salary(path):
    try:
        with open(path, 'r', encoding='utf-8') as file: # Відкриття файлу і читання всіх рядків
            lines=file.readlines()
       
        total_salary=0 # Змінна для загальної суми заробітної плати
        count_developers=0 #Зміння для підрахунку кількості розробників

        for line in lines: # По кожному рядку файлу
            parts=line.strip().split(',') # Видалення зайвих знаків та поділ рядка на частини за комою
            if len(parts)==2: # Перевірка наявності 2-х частин в рядку
                try:
                    salary_person=float(parts[1]) # Приведення 2-ї частини рядка до типу дійсного числа
                    total_salary+=salary_person # Додавання зарплати кожного розробника до загальної суми
                    count_developers+=1 # Збільшення лічильника розробників на 1
                except ValueError: # Обробка випадку, якщо зарплата не є числом
                    continue
        if count_developers==0: # Перевірка на випадок, якщо розробників немає 
             return (0,0) 
        
        average_salary = total_salary/count_developers # Обчислення середньої заробітної плати
        return (total_salary, average_salary) #Повернення сум загальної та середньої заробітної плати

    except FileNotFoundError: # Обробка випадку, якщо файл не знайдено
        print(f"Файл за шляхом {path} не знайдено.")
        return (0, 0)

# Використання функції - виклик з вказанням шляху до файлу
total, average = total_salary(r'C:\Users\tulen\salary.txt') 
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")