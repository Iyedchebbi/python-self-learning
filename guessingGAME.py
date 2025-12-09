correct_number  = 9 
guessing = False
guessing_limit = 3
guessing_count=0
while ( guessing_count < guessing_limit ) :
    given_number = int (input("Give me a number : " ))
    if (given_number == correct_number):
        guessing = True
        break

    else:
        guessing = False
        guessing_count+=1

if ( guessing ) :
     print('You Won!!!!!')

else : 
     print ('You did guessing_limit wrong guesses, Try AGAIN!!!!!')