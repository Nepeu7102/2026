import random
from tkinter import *

root = Tk()
root.geometry("500x300")
root.title("Математический тренажер")
icon = root.iconbitmap(default=r'C:\Users\Huawei\new_file_VS 06.05.26\Снимок.ico')




# Глобальные переменные состояния
correct = 0
mistakes = 0
current_answer = 0
level = 'Easy'
allowed_signs = ['+']
WIN_THRESHOLD = 100  # Порог победы (можно менять)
def hard_level():
    global allowed_signs, level
    level = "Hard"
    text_level.config(text=f'Уровень {level}', bg="red")
    allowed_signs = ['+','*']

    generate_question()
def easy_level():
    global allowed_signs, level
    level = 'Easy'
    text_level.config(text=f"Уровень {level}", bg="green")
    allowed_signs = ["+"]
    generate_question()



def generate_question():
    global current_answer
    a = random.randint(10, 100)
    b = random.randint(10, 100)
    sign = random.choice(allowed_signs)
    if sign == '+':
        current_answer = a + b
    else:
        current_answer = a * b
 



  
   
    
    question_label.config(text=f"Сколько будет {a} {sign} {b} ?")
    entry.delete(0, END)
    feedback_label.config(text="")
    entry.focus_set()  # Возвращаем фокус в поле ввода

def check_answer():
    global correct, mistakes
    
    # Если игра уже завершена, игнорируем нажатия
    if entry.cget("state") == "disabled":
        return

    try:
        user_ans = int(entry.get())
    except ValueError:
        feedback_label.config(text="Введите целое число!", fg="red")
        entry.focus_set()
        return

    if user_ans == current_answer:
        correct += 1
        feedback_label.config(text="✅ Молодец!", fg="green")
    else:
        feedback_label.config(text=f"❌ Неверно. Правильный ответ: {current_answer}", fg="red")
        mistakes += 1

    score_label.config(text=f"Очки: {correct} | Ошибки: {mistakes}")

    if correct >= WIN_THRESHOLD:
        feedback_label.config(text="🎉 ВЫ ВЫИГРАЛИ!", fg="blue", font=("Arial", 16, "bold"))
        entry.config(state="disabled")
        submit_btn.config(state="disabled")
        return

    generate_question()

def reset_game():
    global correct, mistakes
    correct = 0
    mistakes = 0
    score_label.config(text="Очки: 0 | Ошибки: 0")
    feedback_label.config(text="")
    entry.config(state="normal")
    submit_btn.config(state="normal")
    generate_question()

# ──────────── Интерфейс ────────────
question_label = Label(root, text="", font=("Arial", 16))
question_label.pack(pady=10)

entry = Entry(root, font=("Arial", 14), width=10, justify="center")
entry.pack(pady=5)

submit_btn = Button(root, text="Проверить", command=check_answer, font=("Arial", 12))
submit_btn.pack(pady=5)

change_the_level_easy = Button(root, text='Easy level', font=("Arial", 14), width=10, command=easy_level)
change_the_level_easy.place(x=10, y=100)
change_the_level_hard = Button(root, text='Hard level' ,font=("Arial", 14), width=10, command=hard_level)
change_the_level_hard.place(x=10, y=150)

feedback_label = Label(root, text="", font=("Arial", 14))
feedback_label.pack(pady=5)
text_level = Label(root, text=f'Уровень {level}', font=("Arial", 14), bg="green")
text_level.place(x= 10, y=50)

score_label = Label(root, text="Очки: 0 | Ошибки: 0", font=("Arial", 12))
score_label.pack(pady=5)

reset_btn = Button(root, text="Начать заново", command=reset_game, font=("Arial", 12))
reset_btn.pack(pady=5)


# Отправка по Enter
entry.bind("<Return>", lambda event: check_answer())

# Запуск первого вопроса
generate_question()
root.mainloop()