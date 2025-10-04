import ttkbootstrap as ttk
from tkinter import messagebox, Listbox

import file_connection
articles = file_connection.get_articles()

def show_article():
    selected_index = listbox.curselection()
    if selected_index:
        title = listbox.get(selected_index)
        article_text = articles[title]
        
        show_window = ttk.Toplevel(root)
        show_window.configure(padx=20, pady=20)
        show_window.resizable(0, 0)
        show_window.title(title)

        title_label = ttk.Label(show_window, text=title, font=('helvetica', 15))
        title_label.grid(column=0, row=0)

        textbox = ttk.Text(show_window, wrap='word', font=('helvetica', 12))
        textbox.grid(column=0, row=1)
        textbox.insert('end', article_text)
        textbox.configure(state='disabled')

def add_article():
    global articles
    
    def save_new_article():
        new_title = entry_title.get()
        new_text = text.get('1.0', 'end')
        print(new_text, new_title)
        #СОХРАНЯЕМ СТАТЬЮ В ФАЙЛ
        listbox.insert('end', new_title)
        file_connection.save_article(new_title, new_text)
        add_window.destroy()
        #добавляем статью в словарь
        articles[new_title] = new_text

        
    add_window = ttk.Toplevel(root)
    add_window.configure(padx=20, pady=20)
    add_window.resizable(0, 0)
    add_window.title('добавить статью')

    label_title = ttk.Label(add_window, text='Введите название статьи: ')
    label_title.grid()
    entry_title = ttk.Entry(add_window)
    entry_title.grid(sticky='we')
    
    label_text = ttk.Label(add_window, text='ввведите текст статьи: ')
    label_text.grid()
    text = ttk.Text(add_window, wrap='word')
    text.grid()

    save_button = ttk.Button(add_window, text='Сохранить', command=save_new_article)
    save_button.grid()

def delete_article():
    global articles
    selected_index = listbox.curselection()
    if selected_index:
        title = listbox.get(selected_index)
        answer = messagebox.askyesno("удаление", "вы действительно хотите удалить?")
        if answer:
            del articles[title]
            listbox.delete(selected_index)
            file_connection.delete_article(title)


root = ttk.Window(themename='cyborg')
root.title('Кошко-вики')
root.resizable(0, 0)
root.configure(padx=20, pady=20)

listbox = Listbox(root)
listbox.grid(column=0, row=0, columnspan=3, sticky='we')

for article in articles:
    listbox.insert('end', article)

read_button = ttk.Button(root, text='Прочитать', style='success', command=show_article)
read_button.grid(column=0, row=1)

add_button = ttk.Button(root, text='Добавить', command=add_article)
add_button.grid(column=1, row=1)

delete_button = ttk.Button(root,text='Удалить', style='danger', command=delete_article)
delete_button.grid(column=2, row=1)






root.mainloop()
