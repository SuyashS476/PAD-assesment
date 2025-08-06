from tkinter import *
from PIL import Image, ImageTk
import re

import random  # Make sure to import random for shape selection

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
            answer_label.config(text="Correct! Well done.")
            score += 1
        else:
            answer_label.config(text=f"Incorrect. The correct answer is {correct_area}.")

        question_count += 1
        if question_count >= max_questions:
            show_score()
        else:
            next_button.config(state=NORMAL)

    def show_score():
        question_label.config(text=f"Quiz Complete!\nYou scored {score} out of {max_questions}.")
        entry.pack_forget()
        submit_button.pack_forget()
        next_button.pack_forget()
        final_score_label = Label(root, text=f"Total Correct Answers: {score}", font=("Arial", 14))
        final_score_label.pack()

    def next_question():
        if question_count < max_questions:
            ask_question()
        next_button.config(state=DISABLED)

    nxt_question = Tk()
    update_title()

    root.configure(bg="#c3f79e")

    image_label = Label(nxt_question)
    image_label.pack()

    question_label = Label(nxt_question, text="Find the Area of the Shape", font=("Arial", 14))
    question_label.pack()

    entry = Entry(nxt_question, font=("Arial", 14))
    entry.pack()

    submit_button = Button(nxt_question, text="Submit Answer", command=check_answer)
    submit_button.pack()

    answer_label = Label(nxt_question, text="", font=("Arial", 14))
    answer_label.pack()

    next_button = Button(nxt_question, text="Next", command=next_question)
    next_button.pack()

    quit_button = Button(nxt_question, text="Quit", command=root.destroy, font=("Arial", 12), bg="red", fg="white")
    quit_button.pack(pady=10)

    current_shape = None
    ask_question()


def start_level(selected_level):
    student_name = name_entry.get().strip()

    if not re.match("^[A-Za-z ]{2,20}$", student_name):
        result_label.config(text="Enter a valid name (letters only, min 2 chars, should not exceed 20 characters).", fg="red")
    else:
        result_label.config(text=f"{student_name} selected: {selected_level}", fg="black")
        if selected_level == "Intermediate":
            window.destroy()
            intermediate()
        if selected_level == "Basic":
            window.destroy
            basic()


# === Main window ===
window = Tk()
window.title("Select Skill Level")
window.geometry("400x350")
window.configure(bg="#c3f79e")

Label(window, text="Student Name:", font=("Arial", 12), bg="#c3f79e").pack(pady=(10, 0))
name_entry = Entry(window, font=("Arial", 12))
name_entry.pack(pady=(0, 10))

Label(window, text="Choose your level:", font=("Arial", 12, "bold"), bg="#c3f79e").pack(pady=10)

# Buttons instead of images
button_frame = Frame(window, bg="#c3f79e")
button_frame.pack(pady=10)

Button(button_frame, text="Basic", width=15, bg="#e0ffe0", font=("Arial", 11), command=lambda: start_level("Basic")).pack(pady=5)
Button(button_frame, text="Intermediate", width=15, bg="#b3d9ff", font=("Arial", 11), command=lambda: start_level("Intermediate")).pack(pady=5)
Button(button_frame, text="Advanced", width=15, bg="#ffcccc", font=("Arial", 11), command=lambda: start_level("Advanced")).pack(pady=5)

result_label = Label(window, text="", font=("Arial", 12), bg="#c3f79e")
result_label.pack(pady=10)

window.mainloop()
