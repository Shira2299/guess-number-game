import random


def guess_the_number() -> None:
    """A simple 'Guess the Number' game.
    The player has to guess a randomly generated number
    between 1 and 10 within a limited number of attempts.
    ```
    :param None: None
    :return: None
    """
    number_to_guess = random.randint(1, 10)
    attempts = 0
    max_attempts = 10

    print("Welcome to 'Guess the Number'!")
    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 10:
                print("Please guess a number within the range of 1 to 10.")
                continue

            if guess < number_to_guess:
                print("Too low!")
            elif guess > number_to_guess:
                print("Too high!")
            else:
                print(f"Congratulations! You've guessed "
                      f"the number {number_to_guess} "
                      f"in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input. Please enter a number.")

    if attempts == max_attempts:
        print(f"Sorry, you've used all your attempts. "
              f"The number was {number_to_guess}.")


if __name__ == "__main__":
    guess_the_number()
