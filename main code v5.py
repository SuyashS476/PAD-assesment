from tkinter import *
import re
from tkinter import messagebox
from PIL import Image, ImageTk
import random


def basic():
    questions = [
        {"question": "3*9", "answer": 27},
        {"question": "20*5", "answer": 100},
        {"question": "6*12", "answer": 72},
        {"question": "27+36", "answer": 63},
        {"question": "10+13", "answer": 23},
        {"question": "113+42", "answer": 155},
        {"question": "20-14", "answer": 6},
        {"question": "174-89", "answer": 85},
        {"question": "5-11", "answer": -6},
        {"question": "20-14", "answer": 6},
    ]

    max_questions = len(questions)
    quiz_win = Toplevel()
    quiz_win.title("Basic Math Quiz")
    quiz_win.geometry("400x350")
    quiz_win.configure(bg="#c3f79e")

    current_question = [0]
    score = [0]

    def show_question():
        question_label.config(text="Solve: " + questions[current_question[0]]["question"])
        answer_entry.delete(0, END)
        answer_label.config(text="")
        next_button.config(state=DISABLED)
        submit_button.pack(pady=5) 

    def check_answer():
        user_input = answer_entry.get()
        correct_answer = questions[current_question[0]]["answer"]

        if user_input.lstrip('-').isdigit() and int(user_input) == correct_answer:
            answer_label.config(text="Correct! Well done.", fg="blue", bg="#c3f79e")
            score[0] += 1
        else:
            answer_label.config(text=f"Incorrect. The correct answer is {correct_answer}.", fg="red", bg="#c3f79e")

        current_question[0] += 1
        submit_button.pack_forget() 

        if current_question[0] >= max_questions:
            show_score()
        else:
            next_button.config(state=NORMAL)

    def show_score():
        question_label.config(text=f"Quiz Complete! You scored {score[0]} out of {max_questions}.")
        answer_entry.pack_forget()
        next_button.pack_forget()
        submit_button.pack_forget()
        answer_label.pack_forget()

    def next_question():
        if current_question[0] < max_questions:
            show_question()
        next_button.config(state=DISABLED)

    question_label = Label(quiz_win, text="Solve " + questions[0]["question"], font=("Arial", 24), bg="#c3f79e")
    question_label.pack(pady=20)

    answer_entry = Entry(quiz_win, font=("Arial", 18))
    answer_entry.pack(pady=10)
    answer_entry.focus()

    button_frame = Frame(quiz_win, bg="#c3f79e")
    button_frame.pack()

    submit_button = Button(button_frame, text="Submit Answer", command=check_answer)
    submit_button.pack(pady=5)

    next_button = Button(button_frame, text="Next", command=next_question)
    next_button.pack(pady=5)
    next_button.config(state=DISABLED)

    answer_label = Label(button_frame, text="", font=("Arial", 14), bg="#c3f79e")
    answer_label.pack(pady=10)

    quit_button = Button(quiz_win, text="Quit", command=quiz_win.destroy, font=("Arial", 12), bg="red", fg="white")
    quit_button.pack(pady=10)

    submit_button.pack_forget() 

    show_question()






def intermediate():
    shapes = [
        {"shape": "triangle", "base": 9, "height": 6, "image": "triangle1.png"},
        {"shape": "triangle", "base": 7, "height": 4, "image": "triangle2.png"},
        {"shape": "triangle", "base": 20, "height": 4, "image": "triangle3.png"},
        {"shape": "triangle", "base": 18, "height": 20, "image": "triangle4.png"},
        {"shape": "triangle", "base": 6, "height": 16, "image": "triangle5.png"},
        {"shape": "square", "length":7,"width": 4, "image": "rectangle1.png"},
        {"shape": "square", "length":15,"width": 3, "image": "rectangle2.png"},
        {"shape": "square", "length":65,"width": 9, "image": "rectangle3.png"},
        {"shape": "square", "length":20,"width": 20, "image": "rectangle4.png"},
        {"shape": "square", "length":1.2,"width": 90, "image": "rectangle5.png"},
    ]

    score = 0
    question_count = 0
    max_questions = 10

    def update_title():
        root.title(f"Shape Area Quiz - Question {question_count + 1} of {max_questions}")

    def display_shape(shape):
        img = Image.open(shape["image"])
        img = ImageTk.PhotoImage(img)
        image_label.config(image=img)
        image_label.image = img

    def ask_question():
        nonlocal current_shape, question_count
        update_title()
        current_shape = random.choice(shapes)
        display_shape(current_shape)
        entry.delete(0, END)
        answer_label.config(text="")

    def check_answer():
        nonlocal score, question_count
        user_input = entry.get()
        if current_shape['shape'] == "triangle":
            correct_area = (current_shape['base'] * current_shape['height']) // 2
        elif current_shape['shape'] == "square":
            correct_area = (current_shape['length'] * current_shape['width'])

        if user_input.isdigit() and int(user_input) == correct_area:
            answer_label.config(text="Correct! Well done.", fg="blue", bg="#c3f79e")
            score += 1
        else:
            answer_label.config(text=f"Incorrect. The correct answer is {correct_area}.", fg="red", bg="#c3f79e")

        question_count += 1
        submit_button.pack_forget()       

        if question_count >= max_questions:
            show_score()
        else:
            next_button.config(state=NORMAL)

    def show_score():
        question_label.config(text=f"Quiz Complete!\nYou scored {score} out of {max_questions}.", bg="#c3f79e")
        entry.pack_forget()
        submit_button.pack_forget()
        next_button.pack_forget()
        final_score_label = Label(root, text=f"Total Correct Answers: {score}", font=("Arial", 14), bg="#c3f79e")
        final_score_label.pack()

    def next_question():
        if question_count < max_questions:
            ask_question()
            submit_button.pack(before=next_button)
        next_button.config(state=DISABLED)

    root = Toplevel()
    update_title()

    root.configure(bg="#c3f79e")
    root.geometry("400x350")

    image_label = Label(root)
    image_label.pack()

    question_label = Label(root, text="Find the Area of the Shape", font=("Arial", 14))
    question_label.pack()

    entry = Entry(root, font=("Arial", 14))
    entry.pack()

    submit_button = Button(root, text="Submit Answer", command=check_answer)
    submit_button.pack()

    answer_label = Label(root, text="", font=("Arial", 14))
    answer_label.pack()

    next_button = Button(root, text="Next", command=next_question)
    next_button.pack()

    quit_button = Button(root, text="Quit", command=root.destroy, font=("Arial", 12), bg="red", fg="white")
    quit_button.pack(pady=10)

    current_shape = None
    ask_question()




def advanced ():
    algebra = [
        {"algebra": "2(x+3) = 16", "answer": 5},
        {"algebra": "4x - 5 = 3x + 2", "answer": 7},
        {"algebra": "5(x-2) = 3(x+4)", "answer": 7},
        {"algebra": "2x + 1 = 1/2(4x-2)", "answer": 2},
        {"algebra": "3(x-1) = 2x + 5", "answer": 8},
        {"algebra": "6-2(x+1) = 2x", "answer": 1},
        {"algebra": "7x - 4  = 3x + 12", "answer": 4},
        {"algebra": "4(x+2) = 3(x+5)", "answer": 7},
        {"algebra": "3(x+2) - 4 = 2x +5)", "answer": 5},
        {"algebra": "6x + 3 = 2(x+6)", "answer": 1},
    ]

    total_questions = 10

    quiz_win = Toplevel()
    quiz_win.title("Advanced Math Quiz")
    quiz_win.geometry("400x350")
    quiz_win.configure(bg="#c3f79e")

    current_question = [0]
    score = [0]
    total_questions = len(algebra)

    def show_question():
        question_label.config(text="Solve for x: " + algebra[current_question[0]]["algebra"])
        answer_entry.delete(0, END)
        result_label.config(text="")
        next_button.config(state=DISABLED)
        submit_button.pack(pady=5)  # show submit button inside button_frame

    def check_answer():
        user_input = answer_entry.get()
        correct = algebra[current_question[0]]["answer"]

        if user_input.lstrip('-').isdigit() and int(user_input) == correct:
            result_label.config(text="Correct! Well done.", fg="blue", bg="#c3f79e")
            score[0] += 1
        else:
            result_label.config(text=f"Incorrect! Correct answer: {correct}", fg="red", bg="#c3f79e")

        current_question[0] += 1
        submit_button.pack_forget()  # hide submit button inside button_frame

        if current_question[0] >= total_questions:
            show_score()
        else:
            next_button.config(state=NORMAL)

    def show_score():
        question_label.config(text=f"Quiz Complete! You scored {score[0]} out of {total_questions}.")
        answer_entry.pack_forget()
        submit_button.pack_forget()
        next_button.pack_forget()
        result_label.pack_forget()

    def next_question():
        if current_question[0] < total_questions:
            show_question()
        next_button.config(state=DISABLED)

    question_label = Label(quiz_win, text="Solve for x: " + algebra[0]["algebra"], font=("Arial", 20), bg="#c3f79e")
    question_label.pack(pady=20)

    answer_entry = Entry(quiz_win, font=("Arial", 18))
    answer_entry.pack(pady=10)
    answer_entry.focus()

    button_frame = Frame(quiz_win, bg="#c3f79e")
    button_frame.pack()

    submit_button = Button(button_frame, text="Submit Answer", command=check_answer, font=("Arial", 14))
    submit_button.pack(pady=5)

    next_button = Button(button_frame, text="Next", command=next_question, font=("Arial", 14))
    next_button.pack(pady=5)
    next_button.config(state=DISABLED)

    result_label = Label(button_frame, text="", font=("Arial", 14), bg="#c3f79e")
    result_label.pack(pady=10)

    quit_button = Button(quiz_win, text="Quit", command=quiz_win.destroy, font=("Arial", 12), bg="red", fg="white")
    quit_button.pack(pady=10)

    submit_button.pack_forget()

    show_question()


def start_level(selected_level):
    student_name = name_entry.get().strip()

    if not re.match("^[A-Za-z ]{2,20}$", student_name):
        result_label.config(text="Enter a valid name (letters onssly, min 2 chars, should not exceed 20 characters).", fg="red")
    else:
        result_label.config(text=f"{student_name} selected: {selected_level}", fg="black")
        window.withdraw()
        if selected_level == "Intermediate":
            intermediate()
        if selected_level == "Basic":
            basic()
        if selected_level == "Advanced":
            advanced()


# === Main window ===
window = Tk()
window.title("Select Skill Level")
window.geometry("400x400")
window.configure(bg="#c3f79e")

# === Title Label ===
Label(window, text="Mathz Quiz", font=("Forte", 24, "bold"), bg="#c3f79e").pack(pady=10)

# === Name Entry Selection ===
Label(window, text="Student Name:", font=("Arial", 12), bg="#c3f79e").pack(pady=(10, 0))
name_entry = Entry(window, font=("Arial", 12))
name_entry.pack(pady=(0, 10))

# === Level Selection ===
Label(window, text="Choose your level:", font=("Arial", 12, "bold"), bg="#c3f79e").pack(pady=10)

# === Buttons ===
button_frame = Frame(window, bg="#c3f79e")
button_frame.pack(pady=10)

Button(button_frame, text="Basic", width=15, bg="#e0ffe0", font=("Arial", 11), command=lambda: start_level("Basic")).pack(pady=5)
Button(button_frame, text="Intermediate", width=15, bg="#b3d9ff", font=("Arial", 11), command=lambda: start_level("Intermediate")).pack(pady=5)
Button(button_frame, text="Advanced", width=15, bg="#ffcccc", font=("Arial", 11), command=lambda: start_level("Advanced")).pack(pady=5)

result_label = Label(window, text="", font=("Arial", 12), bg="#c3f79e")
result_label.pack(pady=10)

window.mainloop()
