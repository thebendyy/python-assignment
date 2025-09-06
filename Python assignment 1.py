import random
import time
def Diff_decision ():
    while True:
        pick = input()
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

        

def create_question (current_q, total_q,max_num):
    
    if current_q==total_q:
        print('Challenge Question')
        num1=random.randint(max_num,max_num*2)
        num2=random.randint(max_num,max_num*2)
    else:
        num1=random.randint(int(max_num//2),max_num)
        num2=random.randint(int(max_num//2),max_num)
        
    plus_minus= random.randint(1,2)
    if plus_minus == 1:
        print('what is' ,num1,'+',num2,'?')
        return num1+num2
    else:
        print('what is' ,num1,'-',num2,'?')
        return num1-num2


    
print('Bens Maths Test') 
print('Select a difficulty:')
print('1) Easy')
print('2) Medium')
print('3) Hard')

questions, max_num = Diff_decision ()
score = 0

for curr_q in range(1,questions +1):
    print('question', curr_q,'out of',questions)
    
    print("Score:", score)






#got feedback from professor and have managed to get the code above and will now
    #continue onto the ask question function.


def ask_question (z):
    Initial_time = time.time ()
    user_input = input ('')
    Final_time = time.time ()
    if correct == user_input:
        return (True,int(Final_time - Initial_time)) # shouldnt be here
    else:
        return (False,int(Final_time - Initial_time))#Shouldnt be here





print('Bens Maths Test') 
print('Select a difficulty:')
print('1) Easy')
print('2) Medium')
print('3) Hard')
Q_num,max_num =Diff_decision () 
for z in range (1,Q_num+1):
    correct = create_question (z)
    print(ask_question (z))
    

