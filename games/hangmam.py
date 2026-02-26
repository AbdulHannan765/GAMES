from words import words
import random
hangman=7
random_word=random.choice(words)

print("welcom to hangman !")

guesed_word=["_" for _ in range(len(random_word))]
while True:
    letter=input("guess a letter:")
    
    
    if letter in random_word:
        for i in range(len(random_word)):
            if random_word[i]==letter:
                guesed_word[i]=letter
        print(guesed_word)
    elif letter=="quit":
        print("thanks for playing!")
        break
    elif letter not in random_word:
        print("wrong guess")
        print(guesed_word)
        hangman-=1
    if hangman==0:
        print("you have lost game ,the word was",random_word)
        
        break
    
    if(guesed_word==[x for x in random_word]):
        print("you have guessed word correctly!")
        break
    


