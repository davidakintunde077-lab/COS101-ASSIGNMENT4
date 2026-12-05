# COS 101 Assignment: Multilingual Dictionary Program

from tkinter import *
from tkinter import ttk

hausa_dictionary = {
    "come": "zo",
    "go": "je",
    "eat": "ci",
    "drink": "sha",
    "sleep": "bacci",
    "know": "sani",
    "house": "gida",
    "water": "ruwa",
    "food": "abinci",
    "fire": "wuta",
    "car": "mota",
    "good": "kirki",
    "school": "maka",
    "money": "kudi",
    "today": "yau",
    "tomorrow": "gobe",
    "fish": "kifi",
    "meat": "nama",
    "horse": "doki",
    "mother": "uwa"
}

yoruba_dictionary = {
    "come": "wa",
    "go": "lọ",
    "eat": "jẹ",
    "drink": "mu",
    "sleep": "sùn",
    "know": "mọ",
    "house": "ile",
    "water": "omi",
    "food": "ounjẹ",
    "fire": "iná",
    "car": "ọkọ",
    "good": "dara",
    "school": "ile-iwe",
    "money": "owo",
    "today": "loni",
    "tomorrow": "ola",
    "fish": "ẹja",
    "meat": "eran",
    "horse": "ẹṣin",
    "mother": "iya"
}

igala_dictionary = {
    "come": "lẹ",
    "go": "lọ",
    "eat": "jẹ",
    "drink": "mu",
    "sleep": "sun",
    "know": "mọ",
    "house": "ọgba",
    "water": "omi",
    "food": "unyin",
    "fire": "ina",
    "car": "moto",
    "good": "ọma",
    "school": "uwewe",
    "money": "owo",
    "today": "loni",
    "tomorrow": "ọjọ",
    "fish": "eja",
    "meat": "eran",
    "horse": "ejin",
    "mother": "iye"
}

tiv_dictionary = {
    "come": "za",
    "go": "gher",
    "eat": "ya",
    "drink": "nom",
    "sleep": "ve",
    "know": "fa",
    "house": "ye",
    "water": "mnger",
    "food": "yam",
    "fire": "usu",
    "car": "moto",
    "good": "eren",
    "school": "sukuru",
    "money": "iniav",
    "today": "heny",
    "tomorrow": "uern",
    "fish": "iior",
    "meat": "nam",
    "horse": "kpentu",
    "mother": "namen"
}

igbo_dictionary = {
    "come": "bia",
    "go": "ga",
    "eat": "rie",
    "drink": "ṅụọ",
    "sleep": "nara",
    "know": "mara",
    "house": "ụlọ",
    "water": "mmiri",
    "food": "nri",
    "fire": "oku",
    "car": "ugbo",
    "good": "oma",
    "school": "akwụkwọ",
    "money": "ego",
    "today": "taata",
    "tomorrow": "echi",
    "fish": "azụ",
    "meat": "anụ",
    "horse": "nyịnya",
    "mother": "nne"
}


# Creating the main window

window = Tk()

window.title("NAIJA TRANSLATION")

window.geometry("500x350")


# Selecting a language

language_label = Label(
    window,
    text="Select a Language",
    font=("Arial", 12)
)

language_label.pack(pady=10)


language_choice = StringVar()

language_dropdown = ttk.Combobox(
    window,
    textvariable=language_choice,
    values=["Hausa", "Yoruba", "Igala", "Tiv", "Igbo"],
    state="readonly"
)

language_dropdown.pack(pady=5)

language_dropdown.set("Hausa")


# Creating the word input section

word_label = Label(
    window,
    text="Enter English Word:",
    font=("Arial", 12)
)

word_label.pack(pady=10)


entry = Entry(
    window,
    font=("Arial", 12),
    width=25
)

entry.pack(pady=5)


# Creating the translation display

result = StringVar()

result_label = Label(
    window,
    textvariable=result,
    font=("Arial", 12)
)

result_label.pack(pady=15)


# Translation function

def search_word():

    word = entry.get().strip().lower()

    selected_language = language_choice.get()

    if selected_language == "Hausa":
        selected_dict = hausa_dictionary

    elif selected_language == "Yoruba":
        selected_dict = yoruba_dictionary

    elif selected_language == "Igala":
        selected_dict = igala_dictionary

    elif selected_language == "Tiv":
        selected_dict = tiv_dictionary

    elif selected_language == "Igbo":
        selected_dict = igbo_dictionary

    else:
        result.set("Please select a language.")
        return

    if word in selected_dict:

        result.set(
            f"Translation: {selected_dict[word]}"
        )

    else:

        result.set(
            f"Sorry, '{word}' was not found in the dictionary."
        )


# Creating the translate button

button = Button(
    window,
    text="Translate",
    font=("Arial", 12),
    command=search_word
)

button.pack(pady=10)


# Running the program

window.mainloop()
