import random
import tkinter as tk


ROOTS = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']

CHORD_TYPES = [
    ('m7',   'Minor 7'),
    ('maj7', 'Major 7'),
    ('7',    'Dominant 7'),
]

CHORD_INTERVALS = {
    'm7':   [3, 7, 10],
    'maj7': [4, 7, 11],
    '7':    [4, 7, 10],
}

INV_LABELS = ['1st inv', '2nd inv', '3rd inv']


def make_chords(inversions=False):
    result = []
    for i, root in enumerate(ROOTS):
        for suffix, label in CHORD_TYPES:
            name = root + suffix
            result.append((name, label))
            if inversions:
                for j, semitones in enumerate(CHORD_INTERVALS[suffix]):
                    bass = ROOTS[(i + semitones) % 12]
                    result.append((f'{name}/{bass}', f'{label} — {INV_LABELS[j]}'))
    return result


def pick_chord(chords, prev):
    choice = random.choice(chords)
    while choice == prev:
        choice = random.choice(chords)
    return choice


class _ChordPracticeApp:
    def __init__(self, root, go_back, chords, seconds, title='7th Chords Practice'):
        self.root = root
        self.go_back = go_back
        self.chords = chords
        root.title(title)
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

        btn_text = 'Next Chord  [Space]' if not seconds else f'Next  [Space]  (auto {seconds}s)'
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

        chord, chord_type = pick_chord(self.chords, self.prev)
        self.prev = (chord, chord_type)
        size = 100 if len(chord) <= 5 else 80 if len(chord) <= 7 else 64
        self.chord_label.config(text=chord, font=('Arial', size, 'bold'))
        self.type_label.config(text=chord_type)

        if self.seconds:
            self._after_id = self.root.after(int(self.seconds * 1000), self.next_chord)

    def _back(self):
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
        self.root.unbind('<space>')
        self.root.unbind('<Return>')
        self.root.unbind('<Escape>')
        self.go_back()


class SevenChordsApp(_ChordPracticeApp):
    def __init__(self, root, go_back, seconds):
        super().__init__(root, go_back, make_chords(), seconds)
