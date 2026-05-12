import tkinter as tk
import random


class inputGetter:
    def __init__(self, root, go_back, on_submit):
        self.root = root
        self.go_back = go_back
        self.on_submit = on_submit
        root.title('7th Chords Practice')
        root.configure(bg='#1a1a2e')
        root.geometry('580x340')
        self._after_id = None
        self.prev = None
        
       
        self.type_label = tk.Label(
            root, text='', font=('Arial', 16),
            fg='#8888bb', bg='#1a1a2e'
        )
        self.type_label.pack(pady=(28, 0))

        self.chord_label = tk.Label(
            root, text='Enter the amount of time\nyou want between cards:', font=('Arial', 35, 'bold'),
            fg='#e8e8ff', bg='#1a1a2e'
        )
        self.chord_label.pack(expand=True)

        self.entryBox = tk.Entry(root)
        self.entryBox.pack()


        btn_text = 'Submit'
        tk.Button(
            root, text=btn_text, font=('Arial', 13),
            fg='#1a1a2e', bg='#7c6af7', activebackground='#9d8fff',
            relief='flat', padx=18, pady=7, cursor='hand2',
            command=self.getInput
        ).pack(pady=(0, 8))

        tk.Button(
            root, text='← Menu', font=('Arial', 11),
            fg='#8888bb', bg='#1a1a2e', activeforeground='#e8e8ff',
            activebackground='#1a1a2e', relief='flat', cursor='hand2',
            command=self._back
        ).pack(pady=(0, 18))

        root.bind('<Return>', lambda _: self.getInput())
        root.bind('<Escape>', lambda _: self._back())


    def _back(self):
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
        self.root.unbind('<space>')
        self.root.unbind('<Return>')
        self.root.unbind('<Escape>')
        self.go_back()

    def getInput(self):
        value = float(self.entryBox.get())
        self.on_submit(value)


  
    