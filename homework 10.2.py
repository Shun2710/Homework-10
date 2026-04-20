# Task 10.2

import re

def first_word(text):
    match = re.search(r"[A-Za-zА-Яа-яЇїІіЄєҐґ']+", text)
    return match.group(0) if match else ""

