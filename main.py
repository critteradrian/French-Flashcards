from tkinter import *
import pandas
import random
BACKGROUND_COLOR = "#B1DDC6"

try:
    language_data = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    language_data = pandas.read_csv("data/french_words.csv")
word_list = language_data.to_dict(orient="records")
current_word = {}


def correct():
    word_list.remove(current_word)
    data = pandas.DataFrame(word_list)
    data.to_csv("data/words_to_learn.csv", index=False)
    move_on()


def move_on():
    global current_word, flip_timer
    window.after_cancel(flip_timer)
    current_word = random.choice(word_list)

    canvas.itemconfig(card, image=card_front)
    canvas.itemconfig(word, text=f"{current_word["French"]}", fill="black")
    canvas.itemconfig(card_title, text="French", fill="black")

    flip_timer = window.after(3000, flip_card)


def flip_card():
    canvas.itemconfig(card, image=card_back)
    canvas.itemconfig(word, text=f"{current_word["English"]}", fill="white")
    canvas.itemconfig(card_title, text="English", fill="white")


window = Tk()
window.minsize(800, 526)
window.title("Flashy")
window.config(bg=BACKGROUND_COLOR, padx=50, pady=50)

flip_timer = window.after(3000, flip_card)

canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_back = PhotoImage(file="images/card_back.png")
card_front = PhotoImage(file="images/card_front.png")
card = canvas.create_image(400, 263, image=card_front)
card_title = canvas.create_text(400, 150, text="Language", font=("Ariel", 40, "italic"))
word = canvas.create_text(400, 263, text="word", font=("Ariel", 60, "bold"))
canvas.grid(column=0, row=0, columnspan=2)

wrong_image = PhotoImage(file="images/wrong.png")
wrong_button = Button(image=wrong_image, highlightthickness=0, command=move_on)
wrong_button.grid(column=0, row=1)

right_image = PhotoImage(file="images/right.png")
right_button = Button(image=right_image, highlightthickness=0, command=correct)
right_button.grid(column=1, row=1)

move_on()
print(len(word_list))

window.mainloop()
