import os
from tkinter import NSEW, Button, Label, Listbox, Tk, Variable


class FileViewer:
    def __init__(self):
        self.path = os.path.join("C:/Users/Leo/Documents/pk21")
        win = Tk()
        win.geometry("600x400+100+100")
        win.columnconfigure(0, weight=1)
        win.columnconfigure(1, weight=9)
        self.file_lst = []
        self.file_lst_var = Variable(value=self.file_lst)
        self.file_view = Listbox(listvariable=self.file_lst_var)
        self.path_info = Label(text=self.path)
        up_btn = Button(text="UP")
        up_btn.bind("<Button-1>", self.go_up)
        self.file_view.bind("<Double-Button-1>", self.dbl_click)
        up_btn.grid(row=0, column=0)
        self.path_info.grid(row=0, column=1)
        self.file_view.grid(row=1, column=0, columnspan=2, sticky=NSEW)
        self.get_folder_info()
        win.mainloop()

    def get_folder_info(self):
        res = os.scandir(self.path)
        self.file_lst.clear()
        for item in res:
            if item.is_dir():
                self.file_lst.insert(0, item.name)
            else:
                self.file_lst.insert(len(self.file_lst), item.name)
        self.file_lst_var.set(self.file_lst)

    def dbl_click(self, p1):
        res = self.file_view.curselection()
        name = self.file_view.get(res)
        self.path = os.path.join(self.path, name)
        if os.path.isdir(self.path):
            self.get_folder_info()
            self.path_info.configure(text=self.path)
        else:
            os.startfile(self.path)

    def go_up(self, p1):
        self.path = os.path.split(self.path)[0]
        self.get_folder_info()
        self.path_info.configure(text=self.path)


app = FileViewer()
