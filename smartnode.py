from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QTextEdit, QListWidget, QInputDialog, QHBoxLayout, QVBoxLayout, QFormLayout




import json
import os
app = QApplication([])
notes = []




STYLE = """
    QWidget {
        background-color: #A82103;
        color: #FFFFFF;
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 13px;
    }
    QTextEdit {
        background-color: #470F04;
        color: #D45A44;
        border: 2px solid #FF3203;
        border-radius: 8px;
        font-size: 14px;
        selection-background-color: #B84528;
    }




    QLineEdit {
        background-color: #470F04;
        color: #D45A44;
        border: 2px solid #FF3203;
        border-radius: 6px;
        selection-background-color: #B84528;
    }




    QLineEdit:focus {
        border: 2px solid #FF3200;
    }
    QListWidget {
        background-color: #470F04;
        color: #D45A44;
        border: 2px solid #FF3203;
        border-radius: 6px;
        selection-background-color: #B84528;
    }
    QListWidget::item {
        padding: 6px 8 px;
        border-radius: 4px;
    }
    QListWidget::item:selected {
        background-color: #A84528;
        color: #D45A74;
    }




    QListWidget::item:hover:!:selected {
        background-color: #B84521;
    }
    QLabel {
        font-weight: bold;
        font-size: 15px;
        color: #FF3203;
        padding: 4px 0px 2px 2px;
    }
    QPushButton {
        background-color: #FF3203;
        color: #FFFFFF;
        border: none;
        border-radius: 6px;
        padding: 7px 12px;
        font-weight: bold;
    }
    QPushButton:hover {
        background-color: #AF4501B;
        color: #FFFFFF;
    }
    QPushButton:pressed {
        background-color: #AF4523;
        color: #EAR51A;
    }
"""












with open("notes_data.json", "w") as file:
    json.dump(notes, file)
notes_win = QWidget()
notes_win.setWindowTitle("Smart Notes")
notes_win.resize(900, 600)
notes_win.setStyleSheet(STYLE)
#1
list_notes = QListWidget()
list_notes_label = QLabel("Список заметок")
#2
button_notes_create = QPushButton("Создать заметку")
button_notes_delete = QPushButton("Удалить заметку")
button_notes_save = QPushButton("Сохранить заметку")
#3
list_tags_label = QLabel("Список текстов")
list_tags = QListWidget()
field_tag = QLineEdit(" ")
field_tag.setPlaceholderText("Введите тег...")
field_text = QTextEdit()
button_tag_create = QPushButton("Добавить тег")
button_tag_delete = QPushButton("Удалить тег")
button_tag_search = QPushButton("Найти заметку за тегом")
#4
layout_notes = QHBoxLayout()
col_1 = QVBoxLayout()
col_1.addWidget(field_text)




col_2 = QVBoxLayout()
col_2.addWidget(list_notes_label)
col_2.addWidget(list_notes)
row_1 = QHBoxLayout()
row_1.addWidget(button_notes_create)
row_1.addWidget(button_notes_delete)




col_2.addLayout(row_1)
col_2.addWidget(button_notes_save)




col_2.addWidget(list_tags_label)
col_2.addWidget(list_tags)
col_2.addWidget(field_tag)




row_2 = QHBoxLayout()
row_2.addWidget(button_tag_create)
row_2.addWidget(button_tag_delete)




col_2.addLayout(row_2)
col_2.addWidget(button_tag_search)




layout_notes.addLayout(col_1, stretch=2)
layout_notes.addLayout(col_2, stretch=1)
notes_win.setLayout(layout_notes)












def load_notes():
    index = 0
    while True:
        filename = f"{index}.txt"
        if not os.path.exists(filename):
            break
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.read().split("\n")
            name = lines[0]
            text = lines[1]
            tags = lines[2].split() if len(lines) > 2 else []
            notes.append([name, text, tags])
            list_notes.addItem(name)
        index += 1




def save_all_notes():
    for i, note in enumerate(notes):
        with open(f"{i}.txt", "w", encoding="utf-8") as file:
            file.write(note[0] + "\n")
            file.write(note[1] + "\n")
            file.write(" ".join(note[2]) + "\n")
               




def show_note():
    key = list_notes.selectedItems()[0].text()
    for note in notes:
        if note[0] == key:
            field_text.setText(note[1])
            list_tags.clear()
            list_tags.addItems(note[2])
list_notes.itemClicked.connect(show_note)




def add_note():
    note_name, ok = QInputDialog.getText(notes_win, "Добавить заметку", "Название заметки:")
    if ok and note_name != "":
        note = [note_name, "", []]
        notes.append(note)
        list_notes.addItem(note_name)
        save_all_notes()




button_notes_create.clicked.connect(add_note)




def save_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        for note in notes:
            if note[0] == key:
                note[1] = field_text.toPlainText()
                break
        save_all_notes()
button_notes_save.clicked.connect(save_note)




def del_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        for i, note in enumerate(notes):
            if note[0] == key:
                notes.pop(i)
                break
        list_notes.clear()
        list_tags.clear()
        field_text.clear()
        for i in range(1000):
            try:
                os.remove(f"{i}.txt")
            except:
                break
        for note in notes:
            list_notes.addItem(note[0])
        save_all_notes()




button_notes_delete.clicked.connect(del_note)




def add_tag():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = field_tag.text()
        for note in notes:
            if note[0] == key and tag not in note[2]:
                note[2].append(tag)
                list_tags.clear()
            save_all_notes()








button_tag_create.clicked.connect(add_tag)




def del_tag():
    if list_tags.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = list_tags.selectedItems()[0].text()
        for note in notes:
            if note[0] == key and tag in note[2]:
                note[2].remove(tag)
        list_tags.clear()
        for note in notes:
            if note[0] == key:
                list_tags.addItems(note[2])
        save_all_notes()
button_tag_delete.clicked.connect(del_tag)




def search_tag():
    tag = field_tag.text()
    if button_tag_search.text() == "Найти заметку за тегом" and tag:
        list_notes
        for note in notes:
            if tag in note[2]:
                list_notes.addItem(note[0])
        button_tag_search.setText("Сбросить поиск")
    else:
        list_notes.clear()
        for note in notes:
            list_notes.addItem(note[0])
        button_tag_search.setText("Найти заметку за тегом")
        field_tag.clear()


















load_notes()
notes_win.show()
app.exec_()














