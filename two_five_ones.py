import random
import tkinter as tk


ROOTS = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']

KEY_TYPE = ['Major'] #include minor in future

keys = []
for root in ROOTS:
    for keyType in KEY_TYPE:
        key = root + " " + keyType
        keys.append(key)


def pickKey(prev):
    choice = random.choice(keys)
    while choice == prev:
        choice = random.choice(keys)
    return choice


class TwoFiveOneApp:
    def __init__(self, root, go_back, seconds):
        self.root = root
        self.go_back = go_back
        root.title('ii-V-I Practice')
        root.configure(bg='#1a1a2e')
        root.geometry('580x340')
        self._after_id = None
        self.prev = None
        self.seconds = seconds

        self.type_label = tk.Label(
            root, text='', font=('Arial', 16),
            fg='#8888bb', bg='#1a1a2e'
        )
        self.type_label.pack(pady=(28, 0))

        self.chord_label = tk.Label(
            root, text='', font=('Arial', 100, 'bold'),
            fg='#e8e8ff', bg='#1a1a2e'
        )
        self.chord_label.pack(expand=True)

        btn_text = 'Next Key  [Space]' if not seconds else f'Next  [Space]  (auto {seconds}s)'
        tk.Button(
            root, text=btn_text, font=('Arial', 13),
            fg='#1a1a2e', bg='#7c6af7', activebackground='#9d8fff',
            relief='flat', padx=18, pady=7, cursor='hand2',
            command=self.next_chord
        ).pack(pady=(0, 8))

        tk.Button(
            root, text='← Menu', font=('Arial', 11),
            fg='#8888bb', bg='#1a1a2e', activeforeground='#e8e8ff',
            activebackground='#1a1a2e', relief='flat', cursor='hand2',
            command=self._back
        ).pack(pady=(0, 18))

        root.bind('<space>', lambda _: self.next_chord())
        root.bind('<Return>', lambda _: self.next_chord())
        root.bind('<Escape>', lambda _: self._back())

        self.next_chord()

    def next_chord(self):
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None

        key = pickKey(self.prev)
        self.prev = key
        self.chord_label.config(text=key)
        self.type_label.config(text="Play a ii-V-I")

        if self.seconds:
            self._after_id = self.root.after(int(self.seconds * 1000), self.next_chord)

    def _back(self):
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
        self.root.unbind('<space>')
        self.root.unbind('<Return>')
        self.root.unbind('<Escape>')
        self.go_back()
