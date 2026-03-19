import random

def play_guessing_game():
    """
    A simple number guessing game where the player tries to guess a random number.
    """
    print("🎮 Welcome to the Number Guessing Game! 🎮")
    print("-" * 50)
    
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    
    print(f"I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it!")
    print("-" * 50)
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"\n📍 Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
            attempts += 1
            
            if guess < 1 or guess > 100:
                print("❌ Please enter a number between 1 and 100!")
                attempts -= 1
                continue
            
            if guess == secret_number:
                print(f"\n🎉 Congratulations! You guessed it in {attempts} attempts!")
                print(f"The secret number was {secret_number}.")
                break
            elif guess < secret_number:
                remaining = max_attempts - attempts
                print(f"📈 Too low! Try a higher number. ({remaining} attempts left)")
            else:
                remaining = max_attempts - attempts
                print(f"📉 Too high! Try a lower number. ({remaining} attempts left)")
        
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")
            attempts -= 1
    
    else:
        print(f"\n😢 Game Over! You've used all {max_attempts} attempts.")
        print(f"The secret number was {secret_number}.")
    
    print("-" * 50)
    play_again = input("\nWould you like to play again? (yes/no): ").lower().strip()
    if play_again == 'yes' or play_again == 'y':
        print("\n")
        play_guessing_game()
    else:
        print("Thanks for playing! 👋")

if __name__ == "__main__":
    play_guessing_game()
