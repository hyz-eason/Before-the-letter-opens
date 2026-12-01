"""photon transfer and detection in game"""

from round_state import digits, measure
# Import measure from round_state to calculate measurement results
# Import digits to display Eve's notes.

def intercept_photons(state, view, console):
    for i in range(3):
        # `for i in range(3)` processes the three photons in order
        view.scene("Alice message", "Eve", "Bob")
        view.show(f"Photon {i + 1} of 3", "Alice sends a photon to Eve's detector.")
        view.fly(0, 1)
        pick = console.ask("Choose your basis: [1] + horizontal/vertical   [2] x diagonal: ",
                           ("1", "2"))

        basis = "+" if pick == "1" else "×"

        reading = measure(state.alice_bits[i], state.alice_bases[i], basis)
        state.eve_bases.append(basis)
        state.eve_bits.append(reading)
        # use the list subscript `[i]` to read the corresponding raw data
        # A conditional expression to convert the option into a basis, and use `append` to save the readings one by one


        view.hide_photon()
        view.scene("Alice", "Eve recieved", "Bob")
        view.show(f"Detector reading: {reading}",
                  f"You used the {basis} basis. Your notebook reads {digits(state.eve_bits)}.")
        console.enter("Prepare a new photon with this basis and reading, and send it to Bob.")
        view.show(f"Photon {i + 1} of 3", "Eve sends the newly prepared photon to Bob.")
        # An f-string puts the current index and reading into the prompt text
        view.fly(1, 2)
        bob_reading = measure(reading, basis, state.alice_bases[i])
        state.bob_bits.append(bob_reading)
        view.hide_photon()