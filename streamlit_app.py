import random
import streamlit as st


def new_game():
    game = st.session_state
    game.low = 1
    game.high = 1000
    game.attempts = 1
    game.status = "playing"

    if game.algorithm == "Linear":
        game.guess = 1
    elif game.algorithm == "Random":
        game.guess = random.randint(1, 1000)
    else:
        game.guess = (game.low + game.high) // 2


def give_clue(clue):
    game = st.session_state

    if clue == "correct":
        if game.low <= game.guess <= game.high:
            game.status = "found"
        else:
            game.status = "conflict"
        return

    # Track which numbers are consistent with all the pupil's clues.
    if clue == "higher":
        game.low = max(game.low, game.guess + 1)
    else:
        game.high = min(game.high, game.guess - 1)

    if game.low > game.high:
        game.status = "conflict"
        return

    if game.algorithm == "Linear":
        game.guess += 1
    elif game.algorithm == "Random":
        game.guess = random.randint(1, 1000)
    else:
        game.guess = (game.low + game.high) // 2

    game.attempts += 1


st.title("Guess my number")
st.write("Think of a whole number from 1 to 1,000 and keep it secret.")

st.radio(
    "Choose a search algorithm",
    ["Linear", "Random", "Binary"],
    key="algorithm",
    horizontal=True,
    on_change=new_game,
)

game = st.session_state
if "guess" not in game:
    new_game()

if game.status == "playing":
    st.write(f"Guess **{game.attempts}**")
    st.header(f"Is your number {game.guess}?")

    lower, correct, higher = st.columns(3)
    lower.button("Mine is lower", on_click=give_clue, args=("lower",))
    correct.button("That's my number!", on_click=give_clue, args=("correct",))
    higher.button("Mine is higher", on_click=give_clue, args=("higher",))

elif game.status == "found":
    word = "guess" if game.attempts == 1 else "guesses"
    st.success(
        f"{game.algorithm} search found {game.guess} "
        f"in {game.attempts} {word}!"
    )

else:
    st.warning("No number fits all your clues. Start again to have another go.")

st.button("Start again", on_click=new_game)
