"""Terminal interaction. """


class Console:
    # uses self.view to access the window-closed flag
    def __init__(self, view):
        self.view = view

    def ask(self, prompt, options):
        while True:
            # Ask uses while True to repeatedly ask the question
            if self.view.closed:
                raise EOFError
            # notify the entry point to exit
            answer = input(prompt).strip().lower()
            print("\x1b[2J\x1b[3J\x1b[H", end="", flush=True)
            if self.view.closed or answer == "q":
                raise EOFError
            if answer in options:
                return answer
            # return a valid answer
            print("Please use one of the choices shown, or Q to quit.")

    def enter(self, label):
        self.ask(f"[Enter] {label}  ", ("",))
