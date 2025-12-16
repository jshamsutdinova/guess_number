from random import randint


number = randint(1, 100)
print('Guess the number from 1 to 100')

while True:
    guess =int(input('Input the number: '))
    
    if guess < number:
        print('Your number is smaller then guessed number.')
    
    if guess > number:
        print('Your number is greater then guessed number.')
    
    if guess == number:
        break

print('Good intuition! You guessed the number!')