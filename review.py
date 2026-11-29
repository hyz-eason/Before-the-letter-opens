"""Round review and BB84 teaching. List the records of the three photons, explain the player's measurements in this round, and demonstrate the basis-sifting step of the real protocol."""

from round_state import digits
# Import item: Import digits from round_state, and concatenate the original password and the player's notes into a string that is easy to compare.

def review(state, view):
    rows = ["Photon    Alice sent    Eve chose    Eve read    Bob read"]
    # Implementation syntax: a for loop generates the table row by row, and the ^ format in the f-string centers the values.
    for i in range(3):
        sent = f"{state.alice_bits[i]} ({state.alice_bases[i]})"
        rows.append(
            f"{i + 1:^6}    {sent:^10}    {state.eve_bases[i]:^9}    "
            f"{state.eve_bits[i]:^8}    {state.bob_bits[i]:^8}"
        )
    view.show("What really happened", "\n".join(rows))
    view.use_table_font()


def explain(state, view, prediction):
    # List comprehension with if
    # Filter out the positions of misreads and miscalls. (wrong_reads or wrong_bases)[0] preferentially picks one misread case to explain.
    wrong_reads = [i for i in range(3) if state.eve_bits[i] != state.alice_bits[i]]
    wrong_bases = [i for i in range(3) if state.eve_bases[i] != state.alice_bases[i]]
    if wrong_bases:
        i = (wrong_reads or wrong_bases)[0]
        detail = (f"On photon {i+1}, Alice sent {state.alice_bits[i]} using {state.alice_bases[i]}. "
                  f"You measured using {state.eve_bases[i]}, so either reading was equally likely. "
                  f"You read {state.eve_bits[i]} and sent a new photon in your basis. "
                  f"Bob used Alice’s basis and got a fresh 50/50 result: {state.bob_bits[i]}.")
    else:
        detail = ("You chose Alice’s basis all three times. You read each original value "
                  "and prepared the replacement the same way. Bob recovered every bit.")
    view.show("Behind the camera",
              f'Your prediction: “{prediction}.”\nAlice sent {digits(state.alice_bits)}. Your notebook held {digits(state.eve_bits)}.\n\n{detail}')
    note = "This explanation covers one photon in detail. " if wrong_bases else ""
    print("\n" + note + "Type B and press Enter to see the full results for all three photons.")


def real_bb84(view):
    view.show("From photons to a secret key",
              "In real BB84, Alice sends many photons. For each one, she picks a random bit "
              "and a random basis. Bob independently chooses a basis to measure it. Afterward, "
              "they publicly compare which bases they used, keeping their bit values private.\n\n"
              "If Bob detects 100 photons and both choose each basis with equal probability, "
              "they can expect their bases to match about 50 times. Those matching positions "
              "give them their raw key. This game followed three such matches.\n\n"
              "Alice and Bob randomly choose some bits from their raw key and compare them in public. "
              "A mismatch can reveal a disturbance in the transmission. They discard the bits they "
              "revealed and, if the check passes, process the remaining bits to produce their final secret key.")
