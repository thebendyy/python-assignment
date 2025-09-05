import random
import time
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



def create_question (z):
    if Q_num == z:
        print('Challenge Question')
        num1=random.randint(max_num,int(max_num*2))
        num2=random.randint(max_num,int(max_num*2))
    else:
        num1=random.randint(int(max_num/2),max_num)
        num2=random.randint(int(max_num/2),max_num)
        
    plus_minus= random.randint(1,2)
    if plus_minus == 1:
        print('what is' ,num1,'+',num2,'?')
        return str(num1+num2)#provides solution for addition of num1 and num2
    else:
        print('what is' ,num1,'-',num2,'?')
        return str(num1-num2)
    




def ask_question (z):
    correct = create_question (z)
    Initial_time = time.time ()
    user_input = input ('')
    Final_time = time.time ()
    if correct == user_input:
        print('correct answer')
    else:
        print('incorrect answer')
    return (1,int(Final_time - Initial_time))






print('Bens Maths Test') # creates Test Title and difficulty
print('Select a difficulty:')
print('1) Easy')
print('2) Medium')
print('3) Hard')
Q_num,max_num =Diff_decision () #Repeats question function for given range of the difficulty
for z in range (1,Q_num+1):
    ask_question (z)
#Change in code due to not following instructions so had to rework some of it to be closer in allignment with assignment guideline.
#This is a note for marker to clarify why the changes... I just didnt read it properly and made myself more work :(
