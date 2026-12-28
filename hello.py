first_name = 'ALI'
age = 25
is_student = True
pi = 3.14159

#----------------------------------------------------------------------------------------------

#Excercise 1
# find Area

# length = float(input('Enter the Length :')) 
# width = float(input('Enter the Width :')) 
# result = length * width

# print(f"The Area is : {result} cm^2")
#----------------------------------------------------------------------------------------------
#Shopping Cart

# item = input("what item you want to buy :")
# quantity = int(input("How many items you want :"))
# price = float(input(f"The price of {item}"))
# total = quantity * price

# print(f" you have bough {quantity} x {item} ")
# print(f"Total price is ${total}")

#----------------------------------------------------------------------------------------------

#Madlib Game adjective1 = input("Enter an adjective : ")

# place = input("Enter a place : ")
# noun = input("Enter a noun : ")
# adjective2 = input("Enter an adjective : ")
# verb = input("Enter a verb : ")
# noun2 = input("Enter a noun : ")
# adjective3 = input("Enter an adjective : ")
# verb2 = input("Enter a verb : ")
# noun3 = input("Enter a noun : ")

# print(f"It was a {adjective2} day in {place} when I saw a {noun}.")
# print(f"It had {adjective2} {verb}s and I felt {adjective3}.")
# print(f"Then, I {verb2} my {noun3}.")

#-----------------------------------------------------------------------------------------------
# Simple Calculator

# numb1 = int(input('Enter Number1 ==> '))
# numb2 = int(input('Enter Number2 ==> '))

# operator : str = input('Select any operator (+ , - , * , /)')

# add = operator == '+'
# subtract = operator =='-'
# product = operator =='*'
# division = operator == '/'

# if(add):
#     result = numb1 + numb2
#     print(f'sum of {numb1} and {numb2} is {result}')
# if(subtract):
#     result = numb1 - numb2
#     print(f'subt of {numb1} and {numb2} is {result}')
# if(product):
#     result = numb1 * numb2
#     print(f'product of {numb1} and {numb2} is {result}')
# if(division):
#     result = numb1 / numb2
#     print(f'division of {numb1} and {numb2} is {result}')

#-----------------------------------------------------------------------

# Conditional statement
# X if condition else Y

# num1 = 45

# result = 'Even' if num1%2==0 else 'Odd'
# print(result)

# a=6
# b=7

# result = a if a>b else b

# print(f'Greate number is {result}')

#---------------------------------------------------------------------------------------------

# no 12 character, no spaces and no digits


# username = input('Enter your Username : ')
# containSpace=  " " in username

# print(containSpace)

# username = username if len(username)<=12 and username.isalpha() and not containSpace else 'Invalid'
# print(username)


#----------------------------------------------------
#indexing 
# access element of a sequence using [] operator ==> sequence should be in String, Int can't be indexed 
# indexing [start,end,step]
# negetive index means starting from the end but staring from ( -1 not 0 )
# the step means it jumps and impl based on the step like 2,3 
credit = "1234-5678-9876"

# print(credit[::3])
# print(credit[-5])
# print(credit[-4:])

#--------------------------------------------------------------------------
 #format specifier (value:flag) = ( value :,+.2f)

#---------------------------------------------------------------------------------------
#while Loop

# name = input('Enter your Name: ')
# while name == '' :
#     print('You did not enter your name')
#     name = input('Enter your Name: ')
# print(f'Hello {name}')

# food = str(input('Enter the Food You like ( press q to quite)= '))

# while not food == 'q':
#     print(f'You Like {food} ')
#     food = str(input('Enter the Food You like ( press q to quite)'))   

# print(f'You Pressed Q to quite')     


#--------------------------------------------------------------------------------------------
#Practice Projects ( Compound Calculator )

# cash = float(input('Enter amount you want to Deposit = '))
# interest = input('Enter % of your Interest [ 10% , 20% , 30 ]')
# time = int(input('Enter the Years you want to get Interest = '))
# unit = 0
# compuntInterest = 0

# if interest == '10%':
#     interest = 10 / 100
# elif interest == '20%':
#     interest = 20 / 100
# else:
#     interest = 30 / 100


# while unit < time :
#     compuntInterest = cash + (cash * interest)
#     cash = cash + compuntInterest
#     unit = unit + 1
#     print(unit)

# print(f'Your Amount after {time} interest is {cash}')

#-------------------------------------------------------------------------------------------------

# #for Loop 
# for x in reversed( range(1,50)):
#     print(f'number is {x}')

#---------------------------------------------------------------------------------------
#time function

# import time

# time_stamp = int(input('Enter the Time = '))

# for x in range(time_stamp,0, -1):
#     seconds = x % 60
#     minutes = int((x/60) % 60)
#     hours = int(x/3600)

#     print(f'{hours:02}:{minutes:02}:{seconds:02}')


#     time.sleep(1)

# print('Times UP')    

#---------------------------------------------------------------

#nested Loop

# for x in range(1,10):
#     print(f'the number is equal to {x} ==> Inner Loop is')
#     for y in range(1,10):
#      print(y, end='-')

#project based in Nested Loop ( Sqaure )

# rows= int(input('Enter the Number of rows = '))
# column= int(input('Enter the Number of columns = '))
# symbol= input('Enter the Number of symbol = ')



# for x in range (rows,0,-2):
#     for y in range (column):
#         print(symbol, end='')
#     print('')    



# rows= int(input('Enter the Number of rows = '))
# # column = int(input('Enter the Number of columns = '))
# symbol= input('Enter the Number of symbol = ')



# for x in range (1, rows + 1):
#     for y in range (x):
#         print(symbol)
#     print('')    


#-----------------------------------------------------------------------------------------

# Collections
# List = Mutable and ordered 
# sets = immuatable and unordered 
#  tuples = ordered and unchangeable

# Practice Project 
# shoping cart
# foods = []
# prices = []
# total = 0

# while True:
#     food = input('Enter your Desire Food ( press Q to quite )= ')
#     if food.lower() == 'q':
#          break 
#     else:
#             foods.append(food)
 
#             price = int(input(f'Enter the price of {food} = ') )    
#             prices.append(price)
#             total = total + price

# for food in foods:
#         print(food, end=' ')  
# print()           
# for price in prices:
#         print(f'${price}',end=' ')
# print()
# print(f'The Total Price is `$ ${total}')        


# for food,price in zip(foods,prices):
#         print(f'{food}:${price}',end=' | ')     


#----------------2D COLLECTIONS-----------------------------
# COLLECTIONS --> 2D COLLECTION --> PRINT( COLLECTION [Z][X])
# food = [1,2,3,4]
# fruits = [9,8,7,6,5]
# groceries = [food,fruits]

# for x in groceries:
#         for y in x:
#                 print(y, end='')

# ---------------- QUIZ GAME -----------------------------------------

# questions = [
#     "Who is the President of the United States of America?",
#     "What is the Capital of Pakistan"
# ]

# answers = ['C', 'C']

# Guesses = [
#     ['A. Obama', 'B. Joe Biden', 'C. Donald Trump'],
#     ['A. New York', 'B. Karachi', 'C. Islamabad']
# ]

# question_number = 0
# score = 0

# for question in questions:
#     print('---------------------------------')
#     print(question)
#     print('---------------------------------')

#     for guess in Guesses[question_number]:
#         print(guess)

#     ans = input("Enter your Answer (A, B, C or D) = ").upper()

#     if ans == answers[question_number]:
#         print('Correct!')
#         score += 1
#     else:
#         print('Incorrect!')

#     question_number += 1

# print('---------------------------------')
# print(f'Your Final Score: {score}/{len(questions)}')       

# ----------------------------------------------------------------------
# Dictionaries ( set of key:value Objects )

# dic = {
#         'usa' : 'washington',
#         'pak' : 'isb',
#         'gilgit' : 'nagar'
# }


# getDic = dic.get('Sumayar', 'Not Found')
# print(getDic)
# print( dic['usa'])
# print(dic)

# Practice Project ( Dictionaries )
# ------------------------------------------------------
# menu = {
#         "pasta" : 25,     
#         "burger" : 20, 
#         "pizza" : 30,
#         "pop corn" : 15,
#         "fries" : 35
# }
# cart = []
# total = 0

# while True:
#         for key, value in menu.items():
#            print(f"{key.lower():10} : ${value:.2f}")     
#         food = input('Enter the Food ( press Q to quite) = ' ).lower()
#         if food == 'q':
#                 print('Thank you for Shopping !!')
#                 break
#         elif menu.get(food) is not None:
#                 cart.append(food)
#                 total = total + menu.get(food)     
        
# for item in cart:
#         print(f"{item:5}", end=' ')
# print(total)        

# ----------------------------------------------------------------------

# import random

# low= 1
# high = 100
# options = [ 'rock', 'scissors', 'paper']

# rand = random.randint(low,high)
# randd = random.random()
# choice = random.choice(options)
# random.shuffle(options)

# print(options)

# ----------------------------------------------------------------------

# random guessing Number

# import random

# low = 1
# high = 10 
# guess_count = 0

# actual = random.randint(low, high)

# while guess_count < 10:

#     guess = int(input('Guess the Number = '))

#     guess_count += 1

#     if guess < actual:
#         print('Try your best! Guess a higher number.')

#     elif guess > actual:
#         print('Try your best! Guess a lower number.')

#     elif guess == actual:
#         print(f'Congratulations! You guessed it in {guess_count} attempts!')
#         break

# if guess_count == 10 and guess != actual:
#     print(f'Sorry! The actual number was {actual}.')

# Rock scissors and Paper ----------------------------------------------------------------------

# import random

# options= ['rock', 'paper', 'scissors']
# match = True

# while match:
#     player = input('Lets Go! choose yours (Rock, Scissor, Paper)\n Q if you want to fortify ===== >')
#     if player == 'q':
#         print("Thanks for playing!")
#         break
    
#     if player not in options:
#         print("Invalid choice. Please type rock, paper, or scissors.\n")
#         continue

#     pc = random.choice(options)
#     print(f"PC chose: {pc}")
#     if player == pc:
#         print("It's a tie!\n")
#     elif player.lower() == 'rock' and pc == 'scissors':
#         print('Player Wins')
#     elif player.lower() == 'paper' and pc == 'rock':
#         print('Player Wins')
#     elif player.lower() == 'scissors' and pc == 'paper':
#         print('Player Wins')
#     else:
#         print('PC Wins')
    
#  Functions (*args, *kwargs) -----------------------------------------------------------------------------

# def drink(*args):           #yaha args actually tuple han  args ==>  
#     for item in args:

#         print(item,end=' ')

# drink('latte', 'mocha', 'cappuccino', 'espresso', 'macchiatan') 

# *kwagrs ---stuff items into a dictionary (label: thing)."-----------------------------------------------------------------------------------------
# def profile(*data, **label_data):
#     for info in data:
#         print(info, end=' | ')        
#     print()
#     for key, value in label_data.items():
#         print(f'{key} : {value}')

# profile('Ali', 'Raza', 21, address='Sumayar', Religion='Islam')

#-Membership Operator ----( in and not in )------------------------------------------------------------

# fruit = 'APPLE'
# while True:
#     letter = str(input('GUess the letter == ')).upper()


#     if letter in fruit:
#          print("Letter is Found")
#          break
#     else:
#        print("Letter is not Foud")    
# print() 


# grades = {
#     'Ali' : 'A',
#     'Hassan':'B',
#     'Ali Raza' : 'A',
#     'Ali Hussain' : 'A'
# }






# # name = str(input('Enter the name == ')).capitalize()

# # if name in grades:
# #     print(f'the grade of {name} is {grades[name]}')

# target_gradess = str(input('Enter the Grade == ')).capitalize()


# for name,grade in grades.items():
#     if target_gradess == grade:
#         print(f' { name} has got the Grade ==> {grade}')
       
# print('Student Not found') 

# List comprehensives - short form to develop List ----------------------------------------------------------------------------
# Mechanism = Operation for variable in Collection(iterable) if condition

# double = [x+1 for x in range(1,11)]
# print(double)

# fruits = ['apple', 'banana', 'mango']
# fruits = [ fruit[0].upper() for fruit in fruits]
# print(fruits)

#focusing on Condition

# nums = [1,2,-3,-4,-5,6]

# numbs = [num for num in nums if not num<0]
# print(numbs)


# match-case System ( switch ) -----------------------------------------------------------------------------

# def day_of_week(day):
#     match day:
#         case 1:
#             return 'Its Saturday'
#         case 2:
#             return 'Its Sunday'
#         case 3:
#             return 'Its Monday'
#         case 4:
#             return 'Its Tuesday'
#         case 5:
#             return 'Its Wednesday'
#         case 6:
#             return 'Its Thursday'
#         case 7:
#             return 'Its Friday'     
#         case _:
#             return 'Not Valid Day'   


# print(day_of_week(55))

#-------- MODULE ------------------------------------------------------------------------------------------------

# module = used to import a file containing code to our own code base ( could be built-in modules or custom made modules )
# import math as ma
# from math import e

# a,b,c,d =1,2,3,4

# print(ma.e ** a)
# print(ma.e ** b)
# print(ma.e ** c)
# print(ma.e ** d)

#custom module and import
# import example as example
# print(f'the square is = {example.Sqaure(2)}')

#-----------------------------------------------------------------------

#----------------------------------------------------------------------------------
# Scope Resolution ==> Local, Enclosing, Global, Built in ( LEGB) 
#----------------------------------------------------------------------------------
# L — Local: Variables created inside the current function.
# E — Enclosing: Variables from an outer function (when a function is nested inside another function).
# G — Global: Top-level variables defined in the file/module.
# B — Built-in: Python's built-in names (len, print, sum, max, etc.).

# def fn1 ():
#     a=1
#     print(a)

# def fn2():
#     a=2
#     print(a)    

# fn1()
# fn2()

#--------------------------------------------------------------------------------------------------

#slot machinge 

import random

symbols = {
    "cherry": "🍒",
    "lemon": "🍋",
    "bell": "🔔",
}

balance = 1000


def spin_roll():
    roll = []

    for spinit in range(3):
        spin = random.choice(list(symbols.values()))
        roll.append(spin)

    return roll


def win_loss(x, selected):
    if x.count(selected) == 3:
        return "Jackpot"
    elif x.count(selected) == 2:
        return "Win"
    else:
        return "You Lost"


def balance_logic(outcome, bet):
    if outcome == "Jackpot":
        return bet * 3
    elif outcome == "Win":
        return bet * 2
    else:
        return 0


def choice(x):
    match x:
        case 1:
            return "🍒"
        case 2:
            return "🍋"
        case 3:
            return "🔔"


def print_roll(roll):
    print(" | ".join(roll))


def main():
    global balance

    while balance > 0:

        print(f"\nCurrent Balance: {balance}")

        bet = input("Enter the amount to bet (Q to quit): ")

        if bet.lower() == "q":
            break

        if not bet.isdigit():
            print("Enter a valid number!")
            continue

        bet = int(bet)

        if bet < 1 or bet > balance:
            print("Invalid bet amount!")
            continue

        print("\nSelect your symbol:")
        print('1. 🍒')
        print('2. 🍋')
        print('3. 🔔')

        inp = input("Your selection: ")

        if not inp.isdigit() or int(inp) not in (1, 2, 3):
            print("Invalid symbol selection!")
            continue

        inp_result = choice(int(inp))

        balance -= bet

        result = spin_roll()

        outcome = win_loss(result, inp_result)

        credit = balance_logic(outcome, bet)

        balance += credit

        print("\nYour Spin:")
        print_roll(result)

        print(f"Selected Symbol: {inp_result}")
        print(f"Outcome: {outcome}")
        print(f"Payout: {credit}")
        print(f"Remaining Balance: {balance}")


if __name__ == "__main__":
    main()