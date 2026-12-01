#Мини-проект: викторина из 5 вопросов, в конце — счёт и оценка («отлично / хорошо / попробуй ещё»). 

score = 0
max_score = 2
average_score = 1
min_score = 0

question_1 = int(input("Что лучше, Виндовс, Мак или Линукс? \n 1. Виндовс \n 2. Мак \n 3. Линукс \nВведите ваш ответ (Цифру 1-3): "))
if question_1 == 3:
    score += max_score
elif question_1 == 2:
    score += average_score
elif question_1 == 1:
    score += min_score
else:
    score += 0

question_2 = int(input("Какая из перечисленных игр является игрой для программирования? \n 1. The Farmer Was Replaced \n 2. Factorio \n 3. CodeMasters \nВведите ваш ответ (Цифру 1-3): "))
if question_2 == 3:
    score += average_score
elif question_2 == 2:
    score += min_score
elif question_2 == 1:
    score += max_score
else:
    score += 0

question_3 = int(input("Сможем ли мы включить ноутбук если убрать из него батарейку и подключить к розетке? \n 1. Нет \n 2. Да \n 3. Не знаю \nВведите ваш ответ (Цифру 1-3): "))
if question_3 == 3:
    score += average_score
elif question_3 == 2:
    score += max_score
elif question_3 == 1:
    score += min_score
else:
    score += 0

question_4 = int(input("Какая система установлена на ноутбуке Салима? \n 1. Nobara Linux \n 2. CachyOS \n 3. Windows 11 \nВведите ваш ответ (Цифру 1-3): "))
if question_4 == 3:
    score += min_score
elif question_4 == 2:
    score += average_score
elif question_4 == 1:
    score += max_score
else:
    score += 0

question_5 = int(input("Какой Обитель зла самый лучший? \n 1. RE 4 \n 2. RE 9 \n 3. RE 2  \nВведите ваш ответ (Цифру 1-3): "))
if question_5 == 3:
    score += max_score
elif question_5 == 2:
    score += max_score
elif question_5 == 1:
    score += max_score
else:
    score += 0


if 0 <= score < 6:
    print(f"вы набрали: {score} \nВы дебил")
elif 6 <= score <= 8:
    print(f"вы набрали: {score} \nВы Ниче такая пацаучик")
else:
    print(f" вы набрали: {score} \nВы пипец какой дебил")