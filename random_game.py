from random import randint

def main():

    tries = 0
    low = 1
    high = 100
    number = randint(low, high)

    while tries < 6:
        try:
            guess = int(input(f"Guess the number. It's between {low} and {high}: "))
            tries += 1
        except ValueError:
            continue

        if guess < low or guess > high:
            print("Your guess is out of range")
            continue

        if guess > number:
            print("Too high")
            high = guess - 1

        elif guess < number:
            print("Too low")
            low = guess + 1

        else:
            print("You guessed right!")
            break

    else:
        print(f"You ran out of tries. The number was {number}")
main()


