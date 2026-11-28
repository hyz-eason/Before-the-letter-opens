"""Opening tutorial and letter ending. introduction introduces the detector, and open_letters displays the result based on Bob's and Eve's passwords."""

from round_state import digits
# Imports: import digits from round_state, and convert Eve's bit record into the three-digit password displayed when trying to open the letter.

def introduction(view, console):
    view.scene("Alice writing", "Eve", "Bob")
    view.show("TBD",
              "TBD",
              terminal_only=True)
    console.enter("Get to know your detector.")
    view.show("Why does Eve have to choose a basis?",
              "Alice encodes each digit in a photon's polarization: the direction its electric "
              "field oscillates. The photon carries a quantum bit, or qubit. When you measure "
              "it, your detector records one of two possible outcomes as an ordinary bit: 0 or 1.\n\n"
              "[1] + basis     Horizontal = 0    Vertical = 1\n"
              "[2] × basis     Diagonal / = 0    Diagonal \\ = 1\n\n"
              "Alice secretly chooses a basis for each photon. Your detector can check one "
              "pair of directions at a time. Suppose Alice sends a horizontal photon. Choose + "
              "and you will read 0 for sure. Choose × and either digit is equally likely. "
              "The detector gives you a digit either way. It never tells you whether you "
              "picked Alice's basis.", terminal_only=True)
    console.enter("See what happens to the qubit.")
    view.show("What happens to the qubit when you measure it?",
              "Your detector makes a destructive measurement. Pick either basis: once you "
              "take a reading, the original qubit is gone. You have one digit in your notebook "
              "and no qubit left to send. To pass the message on to Bob, you must prepare a new qubit.\n\n"
              "If you chose Alice's basis, your reading lets you prepare the new qubit in "
              "exactly the same state. If you chose the other basis, the same reading could "
              "have come from either of Alice's two states. That's how Bob can end up with "
              "the wrong digit.\n\n"
              "In real life, environmental noise or imperfect equipment can also cause errors, "
              "but this game assumes ideal conditions, so Bob can get a wrong digit only if "
              "Eve disturbs the signal by measuring and resending it.", terminal_only=True)
    console.enter("Intercept the first photon.")
