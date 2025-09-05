import random

def Diff_decision (): # Fucntion lets user pick difficulty until satisfied.
    pick = input('') 
    if pick == '1':
        print('Easy mode selected')
        return 5,10

    elif pick == '2':
        print('medium difficulty selected')
        return 10,20

    elif pick =='3':
        print ('hard difficulty selected')
        return 15,50

    else:
        print ('invalid input try again')
    Diff_decision ()
def Questions (): #defines the random integers allowed for each difficulty
    num1=random.randint(1,largest_number)
    num2=random.randint(1,largest_number)
    plus_minus= random.randint(1,2)
    if plus_minus == 1:
        print('what is' ,num1,'+',num2,'?')
        correct_num = str(num1+num2) #provides solution for addition of num1 and num2
    else:
        print('what is' ,num1,'-',num2,'?')
        correct_num = str(num1-num2) #provides solution for subtraction of num1 and num2 
    user_input =input('')
    if user_input == correct_num:
        print('correct')
    else:
        print('incorrect')
#Note the str was crucial as when you would input negative(-) solution it would read one as int and one as str hence the str function to make them both read by computer to align with correct sln 
        
    

print('Bens Maths Test') # creates Test Title and difficulty
print('Select a difficulty:')
print('1) Easy')
print('2) Medium')
print('3) Hard')
Q_num,largest_number =Diff_decision () #Repeats question function for given range of the difficulty
for z in range (0,Q_num):
    Questions ()


