import random
from flask import Flask
app = Flask(__name__)


class Guess():
    def __init__(self):
        self.correct_answer = random.randint(0, 9)

    def refresh(self):
        self.correct_answer = random.randint(0, 9)


guess = Guess()


@app.route('/')
def guess_number():
    """
       This is the home page. It resets the game and displays the main
       title, image, and the number buttons for the user to click.
       """
    global guess
    guess.refresh()
    buttons_html = ""
    for number in range(10):
        buttons_html += (f'<a href="/{number}" style="font-size: 24px; margin: 5px;'
                         f'padding: 10px 20px; text-decoration: none; color: white; background-color: #007bff;'
                         f'border-radius: 5px;">{number}</a>')

    return (f'<div style="text-align: center;">'
            f'<h1>Guess a number between 0 and 9</h1>'
            f'<img src="https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif">'
            f'<div>{buttons_html}</div>'  # Add the generated buttons here
            f'</div>')

@app.route('/<int:guessed_number>')
def user_guess(guessed_number):
    """
        This route handles the user's guess and tells them if they are
        too high, too low, or correct.
        """
    global guess
    page_style = 'style="text-align: center;"'

    if guessed_number > guess.correct_answer:
        return (f'<div {page_style}>'
                f'<h1 style="color: purple">Too high, try again!</h1>'
                f'<img src="https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif">'
                f'<div><a href="/">Go Back</a></div>'  # Added a link to go back
                f'</div>')
    elif guessed_number < guess.correct_answer:
        return (f'<div {page_style}>'
                f'<h1 style="color: red">Too low, try again!</h1>'
                f'<img src="https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif">'
                f'<div><a href="/">Go Back</a></div>'  # Added a link to go back
                f'</div>')
    else:
        return (f'<div {page_style}>'
                f'<h1 style="color: green">You found me!</h1>'
                f'<img src="https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif">'
                f'<div><a href="/" style="font-size: 24px; color: white; background-color: #28a745; padding: 10px 20px; border-radius: 5px; text-decoration: none;">Play Again?</a></div>'
                f'</div>')


if __name__ == '__main__':
    app.run(debug=True)
