"""Graphical interface. Uses image when needed. """

from pathlib import Path



import tkinter as tk
# Imports: tkinter is abbreviated as tk and is used for the window, widgets, canvas, and PNG images; pathlib.Path locates the portraits folder based on this file's location; round_state.digits formats Eve's readings for display in the notebook.


from round_state import digits
# GameView creates the window, three character cards, the photon track, and the notebook, and is responsible for switching images, playing animations, and displaying text.


PORTRAITS = Path(__file__).resolve().parent / "portraits"
WINDOW_SIZE = "940x690"
PORTRAIT_HEIGHT = 245
CARD_GAP = 5
TEXT_WIDTH = 660
paper = "#fbf5ec"
ink = "#352739"
plum = "#553351"
# window information for display


class GameView:
    def __init__(self, state):
        self.state = state
        self.window = tk.Tk()
        self.window.title("Before the Letter Opens")
        self.window.geometry(WINDOW_SIZE)
        self.window.minsize(720, 620)
        self.window.configure(bg=paper)
        tk.Label(self.window, text="Before the Letter Opens", bg=paper, fg=ink,
                 font=("Georgia", 25, "bold")).pack(pady=(12, 8))
        stage = tk.Frame(self.window, bg=paper)
        stage.pack(fill="x", padx=20)
        self.portraits = []
        self.images = {}

        for column, (name, role, background) in enumerate([
            ("Alice", "Sender", "#f1d9cf"),
            ("Eve", "Your notebook", "#e5d9e9"),
            ("Bob", "Camera feed", "#dbe5df")
        ]):
            stage.columnconfigure(column, weight=1, uniform="roles")
            card = tk.Frame(stage, bg=background)
            card.grid(row=0, column=column, padx=CARD_GAP, sticky="ew")
            portrait = tk.Label(card, bg=background, borderwidth=0)
            portrait.pack(fill="x", pady=(4, 0))
            self.portraits.append(portrait)
            tk.Label(card, text=f"{name}  ·  {role}", bg=background, fg=ink,
                     font=("Georgia", 13, "bold")).pack(pady=5)

        self.track = tk.Canvas(self.window, height=64, bg=paper, highlightthickness=0)
        self.track.pack(fill="x", padx=24, pady=(4, 0))
        self.photon_position = None
        self.closed = False

        self.track.bind("<Configure>", self.draw_track)

        self.notebook = tk.Label(self.window, bg=paper, fg=plum, font=("Consolas", 15, "bold"))
        self.notebook.pack(pady=(12, 4))
        self.heading = tk.Label(self.window, bg=paper, fg=ink, font=("Georgia", 18, "bold"))
        self.heading.pack()
        self.body = tk.Label(self.window, bg=paper, fg=ink, font=("Arial", 12), wraplength=TEXT_WIDTH)
        self.body.pack(padx=20, pady=8)
        self.window.protocol("WM_DELETE_WINDOW", self.close_window)






    def draw_track(self, event=None):
        width = self.track.winfo_width()
        y = 22
        self.track.delete("all")
        self.track.create_line(width / 6, y, 5 * width / 6, y, fill="#b8a7ac", width=2)



        for i, label in enumerate(("Source", "Detector", "Receiver")):
            x = width * (1 + 2 * i) / 6
            self.track.create_oval(x-4, y-4, x+4, y+4, fill=plum, outline="")
            self.track.create_text(x, 47, text=label, fill=ink, font=("Arial", 10))

        if self.photon_position is not None:
            x = width * (1 + 2 * self.photon_position) / 6
            for radius, color in ((12, "#f5d595"), (7, "#efa735"), (3, "#fff9dd")):
                self.track.create_oval(x-radius, y-radius, x+radius, y+radius,
                                       fill=color, outline="")

    def fly(self, start, end):
        for step in range(37):
            self.photon_position = start + (end - start) * step / 36
            self.draw_track()
            self.window.update()


            if self.closed:
                raise EOFError
            if step < 36:
                self.window.after(20)






    def hide_photon(self):
        self.photon_position = None
        self.draw_track()








    def scene(self, alice, eve, bob):
        for portrait, name in zip(self.portraits, (alice, eve, bob)):
            if name not in self.images:
                source = tk.PhotoImage(
                    master=self.window, file=str(PORTRAITS / f"{name}.png"), format="png"
                )
                scale = (source.height() + PORTRAIT_HEIGHT - 1) // PORTRAIT_HEIGHT
                self.images[name] = source.subsample(scale)
            portrait.config(image=self.images[name], height=PORTRAIT_HEIGHT)
# zip pairs the avatar widgets one-to-one with the image names for this scene. The dictionary self.images caches images by name



    def show(self, title, text, color=ink, *, terminal_only=False):
        self.notebook.config(text="Your notebook     " + "  ".join(digits(self.state.eve_bits).ljust(3, "_")))
        self.heading.config(text=title, fg=color)
        self.body.config(text="" if terminal_only else text, font=("Arial", 12))
        self.window.update_idletasks()
        print(f"\n{title}\n{text}", flush=True)




    def close_window(self):
        self.closed = True
        self.window.withdraw()
        print("\nDisplay closed. Press Enter in the terminal to exit.", flush=True)





    def use_table_font(self):
        self.body.config(font=("Consolas", 11))
