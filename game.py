"""Game launch entry point.



"""

from display import GameView
from photons import intercept_photons
from review import explain, real_bb84, review
from round_state import RoundState
from story import introduction, open_letters
from terminal import Console
# Imports: display.GameView creates the interface
# Terminal.Console reads the choices
# Round_state.RoundState stores the data for the current round
# Story.introduction and open_letters handle the opening and ending;
# Photons.intercept_photons handles the three interceptions; and review, explain, and real_bb84 in review display the records, the explanation, and the protocol teaching, respectively.

def play(state, view, console):
    # def separates the single-round flow from the program entry point.
    # The inner while handles returning during the review, and the outer while starts a new round.
    state.reset()
    view.hide_photon()
    introduction(view, console)
    intercept_photons(state, view, console)
    prediction = open_letters(state, view, console)
    console.enter("Review the three photons.")
    while True:
        review(state, view)
        console.enter("Explain this round.")
        explain(state, view, prediction)
        choice = console.ask("[B] Back to photon table   [1] How real BB84 works   [2] Play again   [Q] Quit: ",
                             ("b", "1", "2"))
        if choice != "b":
            return choice


def main():
    state = RoundState()
    view = GameView(state)
    console = Console(view)
    print("BEFORE THE LETTER OPENS\n"
          "Enter your choices in this terminal. Watch the separate game window to follow "
          "each photon and see how the characters react.\n"
          "Type Q and press Enter to quit at any prompt.")
    try:
        while True:
            choice = play(state, view, console)
            if choice == "1":
                real_bb84(view)
                console.enter("Play again, or type Q to quit.")
    except (EOFError, KeyboardInterrupt):
        pass
    finally:
        view.window.destroy()
# try/except/finally uniformly handles exiting and destroys the window


if __name__ == "__main__":
    main()

    #  the name check ensures the game only starts when this file is run directly
