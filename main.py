import tkinter as tk
from seven_chords_inversions import SevenChordsInversionsApp
from two_five_ones import TwoFiveOneApp
from seven_chords import SevenChordsApp
from two_five_one_minor import TwoFiveOneMinorApp
from input import inputGetter


def clear(root):
    for widget in root.winfo_children():
        widget.destroy()


class MainMenu:
    def __init__(self, root):
        self.root = root
        self.seconds = None
        root.title('Music Practice')
        root.configure(bg='#1a1a2e')
        root.geometry('480x300')

        tk.Label(
            root, text='Music Practice', font=('Arial', 28, 'bold'),
            fg='#e8e8ff', bg='#1a1a2e'
        ).pack(pady=(50, 6))

        tk.Label(
            root, text='Choose an exercise', font=('Arial', 13),
            fg='#8888bb', bg='#1a1a2e'
        ).pack(pady=(0, 30))

        #7 chords
        tk.Button(
            root, text='7th Chords', font=('Arial', 14),
            fg='#1a1a2e', bg='#7c6af7', activebackground='#9d8fff',
            relief='flat', padx=24, pady=10, cursor='hand2',
            command=self._open_chords
        ).pack()

        #7 chords including inversions
        tk.Button(
            root, text='7th Chords(Inv)', font=('Arial', 14),
            fg='#1a1a2e', bg='#7c6af7', activebackground='#9d8fff',
            relief='flat', padx=24, pady=10, cursor='hand2',
            command=self._open_chords_inversions
        ).pack()

        #twoFiveOnes
        tk.Button(
            root, text='ii-V-Is', font=('Arial', 14),
            fg='#1a1a2e', bg='#7c6af7', activebackground='#9d8fff',
            relief='flat', padx=24, pady=10, cursor='hand2',
            command=self._open_251
        ).pack()

        #251s including minor keys
        tk.Button(
            root, text='ii-V-Is(+minor keys)', font=('Arial', 14),
            fg='#1a1a2e', bg='#7c6af7', activebackground='#9d8fff',
            relief='flat', padx=24, pady=10, cursor='hand2',
            command=self._open_251_minor
        ).pack()

    def _open_chords(self):
        def on_time(seconds):
            self.seconds = seconds
            clear(self.root)
            SevenChordsApp(self.root, self._back_to_menu, self.seconds)
        self.getTimeInput(on_time)

    def _open_251(self):
        def on_time(seconds):
            self.seconds = seconds
            clear(self.root)
            TwoFiveOneApp(self.root, self._back_to_menu, self.seconds)
        self.getTimeInput(on_time)

    def _open_chords_inversions(self):
        def on_time(seconds):
            self.seconds = seconds
            clear(self.root)
            SevenChordsInversionsApp(self.root, self._back_to_menu, self.seconds)
        self.getTimeInput(on_time)

    def _open_251_minor(self):
        def on_time(seconds):
            self.seconds = seconds
            clear(self.root)
            TwoFiveOneMinorApp(self.root, self._back_to_menu, self.seconds)
        self.getTimeInput(on_time)

    def getTimeInput(self, on_submit):
        clear(self.root)
        inputGetter(self.root, go_back=self._back_to_menu, on_submit=on_submit)
        

    def _back_to_menu(self):
        clear(self.root)
        self.seconds = None
        MainMenu(self.root)


if __name__ == '__main__':
    window = tk.Tk()
    MainMenu(window)
    window.mainloop()
