from functools import partial
from tkinter import*
from tkinter import messagebox

window = Tk()

window['bg'] = '#fafafa'
window.title('Welcome menu')
"window.wm_attributes('-alpha', 0.5)" # команда для прозрачного фона, ы
window.geometry('1200x600')

title_welcome_menu = Label(window, text='Создано GoBasta', fg='black', bg='white', justify='left', font=('Arial', 20))
title_welcome_menu.pack()

current_screen = None

# ----------------------------------------------------------------------------------------------------------------------------------------------
# блок обработки ответов (мне не нравится это решение, по хорошему надо было использовать классы и вызывать вопросы просто с нужными атрибутами)
# ----------------------------------------------------------------------------------------------------------------------------------------------

current_screen_number = 0

total_points = 0         # создаю переменную для расчёта получения оценки:
                         # за ответы которые гипотетически могут положительно повлиять на оценку будут начислены баллы
                         # за ответы которые не могут повлиять на оценку баллы не будут начислены
                         # за овтеты которые могут повлиять негативно баллы будут сняты

def change_choice_points(points = 0):                       # функция для добавления или вычитания баллов к общему счёту в количестве {points}
    global total_points                                     # на входе получает количество баллов которое нужно добавить или уменьшить
    total_points += points                                  # пример: partial(change_choice_points, -3) - вычитает 3 балла из общей суммы
    change_screen()                                         # фукция передачи управления в change_screen для смены страницы вопроса на следующую (переключатель вопросов)
    print(f'Сумма баллов: {total_points}, изменение: {points}')     # временный вывод для отслеживания изменения баллов



def change_screen():                                        # функция смены страницы
    match current_screen_number:                            # читает значение current_screen_number и вызывает следующую страницу после открытой
        case 1:                                             # пидорас кто придумал эти case а их мать ебал
            question_screen_2()
        case 2:
            question_screen_3()
        case 3:
            question_screen_4()
        case 4:
            question_screen_5()
        case 5:
            question_screen_6()
        case 6:
            question_screen_7()
        case 7:
            question_screen_8()
        case 8:
            question_screen_9()
        case 9:
            question_screen_10()
        case 10:
            final_assessment_screen()

def test_result():                                              # функция финального подсчёта баллов и выставления оценки
    global total_points
    max_points = 45

    rate_5 = 0.9 * max_points                                 # блок счёта коэффициентов и конечных баллов для каждой оценки
    rate_4 = 0.75 * max_points
    rate_3 = 0.6 * max_points
    rate_2 = 0.4 * max_points
    rate_1 = 0.2 * max_points

    if total_points >= rate_5:                                  # блок сравнения баллов, набраных пользователем с эталонными баллами для оценок, а также блок вывода сообщения
        return "Ваша оценка вероятнее всего составит 5"
    elif total_points >= rate_4:
        return "Ваша оценка вероятнее всего составит 4, рекомендуем подготовиться лучше"
    elif total_points >= rate_3:
        return "Ваша оценка вероятнее всего составит 3, настоятельно рекомендуем изучить материал подробнее"
    elif total_points >= rate_2:
        return "Ваша оценка вероятнее всего составит 2, СРОЧНО НАЧИНАЙТЕ УЧИТЬ, ШАНСОВ ЭКСТРИМАЛЬНО МАЛО!!!"
    elif total_points >= rate_1:
        return "Ваша оценка вероятнее всего составит 1, укажите номер телефона для связи с родственниками, мы передадим им соболезнования за покойного"
    else:
        return "Шанс сдать экзамен мал, но никогда не равен нулю..."



def start_welcome_screen():
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='red', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen,
                  text='Это приложение создано для проверки вероятности сдачи твоего экзамена.\n'
                       'Вам будут заданы 10 вопросов о преподе.\n'
                       'В конце наш lowtab.AI подсчитает вероятность успеха на экзамене.',
                  fg='white',
                  bg='red',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center')
    title.pack()
    btn_start_menu = Button(current_screen, text='Вопросы по преподу', bg='white', width=40, height=5, bd=0, command=question_screen_1)
    btn_start_menu.pack()

def question_screen_1():
    global current_screen_number
    current_screen_number = 1
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='blue', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Вас били в дестве?',
                  fg='white',
                  bg='blue',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center')
    title.pack()

    btn_1 = Button(current_screen, text='Да', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, -3))
    btn_2 = Button(current_screen, text='Нет', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 5))
    btn_3 = Button(current_screen, text='Я всех пиздил', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 2))
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_2():
    global current_screen_number
    current_screen_number = 2
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='orange', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Ваш преподаватель лысый?',
                  fg='white',
                  bg='orange',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()

    btn_1 = Button(current_screen, text='Да',  bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, -3))
    btn_2 = Button(current_screen, text='Нет',  bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 5))
    btn_3 = Button(current_screen, text='Он Джонни Синс',  bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, -3))
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_3():
    global current_screen_number
    current_screen_number = 3
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='yellow', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Вы в школе любили математику?',
                  fg='white',
                  bg='yellow',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()

    btn_1 = Button(current_screen, text='Да', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 5))
    btn_2 = Button(current_screen,text='Нет(?', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 0))
    btn_3 = Button(current_screen, text='Ты че базаскуф?', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 0))
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_4():
    global current_screen_number
    current_screen_number = 4
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='green', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Вам лектор рассказывает истории из жини на лекции?',
                  fg='white',
                  bg='green',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()
    btn_1 = Button(current_screen, text='Да', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 3))
    btn_2 = Button(current_screen, text='Нет', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 0))
    btn_3 = Button(current_screen, text='Он рассказывает как будет \n высасывать из нас душу на экзамене',
                   bg='white',
                   width=40,
                   height=5,
                   bd=0,
                   command=partial(change_choice_points, -5)
                   )
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_5():
    global current_screen_number
    current_screen_number = 5
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='blue', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='На семинарах вам объясняют темы?',
                  fg='white',
                  bg='blue',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()
    btn_1 = Button(current_screen, text='Да', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 5))
    btn_2 = Button(current_screen, text='Нет', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, 3))
    btn_3 = Button(current_screen, text='Мне сказал что я еблан', bg='white', width=40, height=5, bd=0, command=partial(change_choice_points, -5))
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_6():
    global current_screen_number
    current_screen_number = 6
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='violet', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Во время пары, в вас засовывали какие-то предметы?',
                  fg='white',
                  bg='violet',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()

    btn_1 = Button(current_screen, text='Да', bg='white', width=40, height=4, bd=0, command=partial(change_choice_points, -5))
    btn_2 = Button(current_screen, text='Нет',bg='white', width=40, height=4, bd=0, command=partial(change_choice_points, 3))
    btn_3 = Button(current_screen, text='Я сам просил',
                   bg='white',
                   width=40,
                   height=4,
                   bd=0,
                   command=partial(change_choice_points, 5)
                   )
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_7():
    global current_screen_number
    current_screen_number = 7
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='brown', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Вы начинаете готовиться к контрольным или тестом, хотя бы за 1 неделю',
                  fg='white',
                  bg='brown',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()

    btn_1 = Button(current_screen, text='Да', bg='white', width=40, height=4, bd=0,
                   command=partial(change_choice_points, 5))
    btn_2 = Button(current_screen, text='Нет', bg='white', width=40, height=4, bd=0,
                   command=partial(change_choice_points, 0))
    btn_3 = Button(current_screen, text='Я че ботан?',
                   bg='white',
                   width=40,
                   height=4,
                   bd=0,
                   command=partial(change_choice_points, -5)
                   )
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_8():
    global current_screen_number
    current_screen_number = 8
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='grey', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Вы помните имя препода?',
                  fg='white',
                  bg='grey',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()

    btn_1 = Button(current_screen, text='Да', bg='white', width=40, height=4, bd=0,
                   command=partial(change_choice_points, 3))
    btn_2 = Button(current_screen, text='Нет', bg='white', width=40, height=4, bd=0,
                   command=partial(change_choice_points, -5))
    btn_3 = Button(current_screen, text='ИзВиНиТе! МоЖнО сПрОсИтЬ?',
                   bg='white',
                   width=40,
                   height=4,
                   bd=0,
                   command=partial(change_choice_points, 5)
                   )
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_9():
    global current_screen_number
    current_screen_number = 9
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='black', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Как часто вы ходили к нему на пару?',
                  fg='white',
                  bg='black',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()

    btn_1 = Button(current_screen, text='Больше 10 раз', bg='white', width=40, height=4, bd=0,
                   command=partial(change_choice_points, 5))
    btn_2 = Button(current_screen, text='Меньше 10 раз', bg='white', width=40, height=4, bd=0,
                   command=partial(change_choice_points, 0))
    btn_3 = Button(current_screen, text='У нас были пары?',
                   bg='white',
                   width=40,
                   height=4,
                   bd=0,
                   command=partial(change_choice_points, -5)
                   )
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def question_screen_10():
    global current_screen_number
    current_screen_number = 10
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='black', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Важный вопрос..',
                  fg='white',
                  bg='black',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()

    btn_1 = Button(current_screen, text='Я женщина', bg='white', width=40, height=4, bd=0,
                   command=partial(change_choice_points, 99))
    btn_2 = Button(current_screen, text='Я мужчина', bg='white', width=40, height=4, bd=0,
                   command=partial(change_choice_points, 3))
    btn_3 = Button(current_screen, text='И так и сяк проебу',
                   bg='white',
                   width=40,
                   height=4,
                   bd=0,
                   command=partial(change_choice_points, 0)
                   )
    btn_1.pack(pady=5)
    btn_2.pack(pady=5)
    btn_3.pack(pady=5)

def final_assessment_screen():
    global current_screen
    if current_screen is not None:
        current_screen.destroy()
    current_screen = Frame(window, bg='red', width=1100, height=500)
    current_screen.pack_propagate(False)
    current_screen.place(relx=0.5, rely=0.5, anchor='center')

    title = Label(current_screen, text='Твой результат',
                  fg='white',
                  bg='red',
                  font=('Arial', 30),
                  wraplength=1000,
                  justify='center'
                  )
    title.pack()

    result_pustoe_ochko = Label(current_screen,
                         text='',
                         fg='white',
                         bg='red',
                         font=('Arial', 25),
                         wraplength=1000,
                         justify='center')
    result_pustoe_ochko.pack(pady=20)

    btn_final_result = Button(current_screen,
                      text='Точно хочешь?',
                      bg='white',
                      width=40,
                      height=4,
                      bd=0,
                      command=lambda: result_pustoe_ochko.config(text=test_result())) # пришлось у ии спросить, как сделать норм вывод на экран теперь я знаю нахуя нужна lambda
    btn_final_result.pack(pady=5)


start_welcome_screen()
window.mainloop()