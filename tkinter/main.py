import tkinter as tk
import random

window = tk.Tk()
window.title('randomizer')
window.geometry('800x600')
window.resizable(False,False)
window.config(background='black')

label = tk.Label(window, text='random',
                    font=('Arial', 26),
                    bg='black',
                    fg='white')
label.pack()

def press():
    label.config(text='Кнопка нажата!')
    print('Кнопка нажата!')

def reset():
    label.config(text='Текст')
    print('Сброс')

def randomizer():
    number = random.randint(1, 200)
    color = ["black", "red", "pink", "blue", "yellow", "green", "purple"]
    color = random.choice(color)

    window.config(bg=color)
    label.config(text=str(number), bg=color)
    window.color(bg=color)
    buttons.connfig(bg=color)

    print('Число', number)
    print('Текст', color)

buttons = tk.Frame(window, bg='black')
buttons.pack(pady=26)

btn1 = tk.Button(buttons, text='Нажать', command=press)
btn1.pack(side='left',padx=10)

btn2 = tk.Button(buttons, text='Сброс', command=reset)
btn2.pack(side='left', padx=10)

btn3 = tk.Button(buttons, text='Рандомайзерр', command=randomizer)
btn3.pack(side='left', padx=10)

window.mainloop()