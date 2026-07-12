import tkinter as tk
flashcards1=[
    ("Who invented the telephone","Alexander Graham Bell"),
    ("Who was the first US president?","George Washington"),
    ("Who was the first female indian prime minister?","Indira Gandhi"),
    ("When was anime invented?","Early 1970s"),
    ("What is the largest band instrument in the world?","The Tuba")
]

card_index=0
show_answer=False

def update_card():
    global show_answer
    if show_answer:
        card_text.set(flashcards1[card_index][1])
        button1.config(text="Show Question")
    else:
        card_text.set(flashcards1[card_index][0])
        button1.config(text="Show Answer")
def flip_card():
    global show_answer
    show_answer=not show_answer
    update_card()
def next_card():
    global card_index, show_answer
    show_answer=False
    card_index=(card_index+1)%len(flashcards)
    update_card()
def pre_card():
    global card_index, show_answer
    show_answer=False
    card_index=(card_index-1)%len(flashcards)
    update_card()
flashcards=tk.Tk()
flashcards.geometry("1000x1000")
flashcards.config(bg="beige")
flashcards.title("Flashcard Trivia!!")
card_text=tk.StringVar()
label1=tk.Label(textvariable=card_text,wraplength=300,fg="black",bg="white")
label1.config(width=50,height=3)
label1.place(x=85,y=50)
button1=tk.Button(text="Show Answer",fg="white",bg="green", command=flip_card)
button1.place(x=350,y=200)
button2=tk.Button(text="Previous Question",fg="white",bg="red",command=pre_card)
button2.place(x=200,y=250)
button3=tk.Button(text="Next Question",fg="white",bg="blue",command=next_card)
button3.place(x=500,y=250)
update_card()
flashcards.mainloop()
