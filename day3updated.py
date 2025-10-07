shouldContinue = "yes"
history = []
def calculatorEngine(number1, operator, number2):
     if operator == '+':
         result = number1 + number2
         history.append(result)
         return ('your result is', result)
     elif operator == '*':
          result = number1 * number2
          history.append(result)
          return ('your result is', result)
     elif operator == '-' :
          result = number1 - number2
          history.append(result)
          return ('your result is', result)
     elif operator == '//':
          result = number1 // number2
          history.append(result)
          return ('your result is', result)
     else:
          print('operator not found')


while shouldContinue =='yes':
     number1 = input("enter first number: ")
     operator = input("enter operator: ")
     number2 = input("enter second number: ")

     number1 = int(number1)
     number2 = int(number2)

     calculation = calculatorEngine(number1,operator, number2,)
     print(calculation)


     print("***********************************History Section***********************************")
     print("your Calculation history section is: ")
     for number in history:
          print(number)
          shouldContinue = input ('should Continue')