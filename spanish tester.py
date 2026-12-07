#Uses 1920x1080 display
import tkinter as tk
import tkinter.ttk as ttk
import random, time, keyboard
from words import questions

root = tk.Tk()
root.geometry('1920x1080')
root.configure(bg='white')
style = ttk.Style()  #used to specify fonts and font sizes
start = tk.IntVar()
direction = ''  #i.e. Spanish to English or English to Spanish
no_of_completed_questions = 0
run = True


def remove_punctuation(j):
    if type(j) == str:
        k = ''
        for i in range(len(j)):
            if j[i].upper() in 'ABCDEFGHIJKLMNOPQRSTUVWXYZÁÉÍÓÚ ':
                k += j[i].upper()
        return k
    else:  #some are words and some are lists. the lists are
        #the multiple acceptable answers
        k = []
        for word in j:
            k.append(remove_punctuation(word))
        return k


def set_direction(w):
    global direction
    direction = w
    start.set(1)


span_to_eng_button = tk.Button(root, text='Spanish to English',
                               font=('Arial', 50), command=lambda:
                               set_direction('span_to_eng'))
eng_to_span_button = tk.Button(root, text='English to Spanish',
                               font=('Arial', 50), command=lambda:
                               set_direction('eng_to_span'))
span_to_eng_button.place(x=1000, y=375)
eng_to_span_button.place(x=320, y=375)

root.wait_variable(start)
eng_to_span_button.destroy()
span_to_eng_button.destroy()

random.shuffle(questions)

question_text = str()  #text to display for the question label
question_label = ttk.Label(root, text=question_text, foreground='#0000C0',
                           background='white', font=('Arial', 50))
question_label.place(x=200, y=120)

answer_guess = tk.StringVar()
answer_input = ttk.Entry(root, textvariable=answer_guess,
                         font=('Arial', 50), width=30)
answer_input.place(x=200, y=390)

prompt = ttk.Label(root, text='Type your answer, then hit Enter to check it.',
                   foreground='#606060', background='white', font=('Arial', 50))
prompt.place(x=200, y=500)

feedback = ttk.Label(root, text='', background='white', font=('Arial', 50))
#A tick or a cross, depending on whether the answer was right
feedback.place(x=100, y=390)

score = [0, 0]
score_counter = ttk.Label(root, text='0/0', font=('Arial', 50),
                          width=10, anchor='n', background='#EEEEEE')
score_counter.pack(padx=1, pady=1)
score_counter.place(x=200, y=620)

result = ttk.Label(root, text='', background='white',
                   font=('Arial', 50), foreground='#C00000')
#The correct answer, if necessary
result.place(x=200, y=250)


'''def snq(event=None):  #submit, next question
    submit()
    time.sleep(2)
    answer_input.delete(0, 'end')
    new_question()'''


def display_correct_answer():
    if type(current_answer) == str:
        result.config(text=current_answer)
    else:
        display_text = ''
        for i in range(len(current_answer)):
            display_text += current_answer[i]
            if i != len(current_answer) - 1:
                display_text += ', '
        result.config(text=display_text)


def submit(event=None):
    score[1] += 1
    if remove_punctuation(answer_guess.get()) == remove_punctuation(current_answer):
        #checks if the strings are the same excluding punctuation
        feedback.config(text='✔', foreground='#008000')
        score[0] += 1
    else:
        display_correct_answer()
        feedback.config(text='❌', foreground='#C00000')

    score_counter.config(text=str(score[0]) + '/' + str(score[1]))
    root.update()


def new_question():
    global current_question, current_answer, result, feedback, direction, no_of_completed_questions
    no_of_completed_questions += 1
    if no_of_completed_questions >= len(questions):
        no_of_completed_questions = 0
        random.shuffle(questions)
        #ensures that every question is asked once before any is asked twice
    feedback.config(text='')
    result.config(text='')

    if direction == 'eng_to_span':
        current_question, current_answer = questions[no_of_completed_questions]
    elif direction == 'span_to_eng':
        current_answer, current_question = questions[no_of_completed_questions]

    if type(current_question) == str:
        question_label.config(text=current_question)
    else:  #if the question is a list, write out all of the items
        question_text = ''
        for i in range(len(current_question)):
            question_text += current_question[i]
            if i != len(current_question) - 1:
                question_text += ', '
        question_label.config(text=question_text)


new_question()
while run:
    root.update_idletasks()
    root.update()
    if keyboard.is_pressed('enter'):
        submit()
        time.sleep(2)
        answer_input.delete(0, 'end')
        new_question()
    if keyboard.is_pressed('esc'): run = False
root.destroy()
