"""Opening tutorial and letter ending. introduction introduces the detector, and open_letters displays the result based on Bob's and Eve's passwords."""

from round_state import digits
# Imports: import digits from round_state, and convert Eve's bit record into the three-digit password displayed when trying to open the letter.

def introduction(view, console):
    view.scene("Alice writing", "Eve", "Bob")
    view.show("A letter for Bob",
              "You're Eve. Bob is your best friend, and ever since he started dating Alice, "
              "you've wanted to know what she writes to him. You've secretly made a copy of "
              "her latest love letter. You open the file. Three empty boxes stare back. "
              "You need Bob's code.\n\n"
              "Your chance comes when Alice sends Bob the code. Of course those two would "
              "use quantum cryptography. Still, you've got a plan. Three photons are on "
              "their way to Bob, one for each digit. Intercept each photon, choose how to "
              "measure it, and jot down the 0 or 1 you get. Then send a replacement on to Bob.\n\n"
              "You've hidden a camera in Bob's room. His keypad is out of sight, but you "
              "can see his face and the light on the lock. Green means his letter opened. "
              "Red means it stayed locked. Watch his expression. Does he look like he "
              "suspects someone has been reading over his shoulder?",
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

# Implementation syntax: switch scenes and text via view.scene and view.show, and wait for the player via console.enter.
def open_letters(state, view, console):
    # if / else uses == on lists to compare the entire three-digit password
    view.scene("Alice", "Eve recieved", "Bob received")
    view.show("The letter reaches Bob", "Bob picks up the envelope and enters three digits.")
    console.enter("Watch the lock.")
    if state.bob_bits == state.alice_bits:
        view.scene("Alice", "Eve recieved", "Bob success")
        view.show("Camera feed · Green light", "Bob opens the letter.", "#285d46")
    else:
        view.scene("Alice failed", "Eve recieved", "Bob failed")
        view.show("Camera feed · Red light", "Bob's lock stays shut.", "#943f49")

    guess = console.ask("Are all three of your digits correct? [1] I think so   [2] I'm not sure: ",
                        ("1", "2"))
    prediction = "All three are right" if guess == "1" else "I'm not sure"
    if state.bob_bits != state.alice_bits:
        view.show("They change the code",
                  'Alice: "Was someone listening?"\nBob: "Maybe. It could have been interference. Let\'s start again."\n'
                  "They set this code aside.")
        return prediction

    console.enter(f"Try {digits(state.eve_bits)} on your copy.")
    if state.eve_bits == state.alice_bits:
        view.scene("Alice", "Eve success", "Bob success")
        view.show("Your lock opens",
                  "Bob,\nSame bench after class tomorrow? I'll bring the second cup this time.\nAlice",
                  "#285d46")
    else:
        view.scene("Alice", "Eve failed", "Bob success")
        view.show("Your lock stays shut",
                  f"Bob opened his copy. Yours flashes red when you enter {digits(state.eve_bits)}.",
                  "#943f49")
    return prediction
# Conditional expressions generate prediction text based on the option, and return passes the prediction to the review.