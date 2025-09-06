import random
import time
def Diff_decision (): #Diff decision function creates the ability for user to choose difficulty by prompting them via pick funciton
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

            
def ask_question (correct_answer): #ask question function is used to deliver the timing, user input.
    Initial_time = time.time ()
    user_input = input ('Answer: ')
    Final_time = time.time ()

    if int(user_input) == correct_answer:
        return (True,int(Final_time - Initial_time)) 
    else:
        return (False,int(Final_time - Initial_time))

        

def create_question (curr_q, questions,max_num): #create question function creates the question and will use a random integer depending on difficulty
    
    if curr_q==questions:
        print('Challenge Question')
        num1=random.randint(max_num,max_num*2) #specifically only the challenge question will be produced from this line
        num2=random.randint(max_num,max_num*2)
    else:
        num1=random.randint(int(max_num/2),max_num) #this line is for every question aside from challenge question
        num2=random.randint(int(max_num/2),max_num)
        
    plus_minus= random.randint(1,2) # Once the numbers are selected from above it will come to the plus_minus function where randomly it will choose either '+' or '-' and then use the return to hold the value.
    if plus_minus == 1:
        print('what is' ,num1,'+',num2,'?')
        return num1+num2
    else:
        print('what is' ,num1,'-',num2,'?')
        return num1-num2


    
print('Bens Maths Test')        #prints the intro screen
print('Select a difficulty:')
print('1) Easy')
print('2) Medium')
print('3) Hard')

questions, max_num = Diff_decision () #sets questions and max_num to values to be used in following lines of code
score = 0 #sets score to 0 at start of test for user
question_numbers =[] #the 3 following variables are designed to track results for breakdown at the end
correctness=[]
time2answer=[]

for curr_q in range(1,questions +1):   #section used to create question 1 to x given the difficulty
    print('question', curr_q,'out of',questions)
    
    correct_answer = create_question(curr_q, questions, max_num)

    
    print("Score:", score) #this section manages the time and score aspect of the code awarding points to the user based on their time taken to answer the question along with providing the correct solution if answered incorrect
    is_correct, time_taken = ask_question(correct_answer)
    question_numbers +=[curr_q]
    correctness +=["yes" if is_correct else "No"]
    time2answer +=[time_taken]
    if is_correct:
        points= 10 - time_taken
        if points < 1:
            points = 1
        print("correct you took", time_taken,"seconds", 'Points awarded',points)
        score +=points
        print('current score:', score)
        print() #used to create space between questions for readability
    else:
        print ("incorrect the solution was",correct_answer,"and you took", time_taken,"seconds,","No points awarded") # this line will demonstrate the correct solution to the user if the get the wrong answer.
        print('current score:', score)
        print() #used to create space between questions for readability
print('Result breakdown')
print('Questions  Correct  Time')
print('---------  -------  ----')
print(question_numbers)
print(correctness)
print(time2answer)



#Needing to add the recall of the questions (part 5) and make my question breakdown as shown in the assignment brief the same.
#Wondering on making the prints a column instead of row? google says can import other functions used for matrices however feels overcomplicated so searching for alternatives.




