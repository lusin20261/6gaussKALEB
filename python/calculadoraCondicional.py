print ("====================")
print ("===MI CALCULADORA===")
print ("====================")

while True:
    print("")
    print("que operacion desea aser :") 
    print("1. suma")
    print("2. resta")
    print("3. multiplicasion") 
    print("4. divicion")
    print("5. potencia")
    print("6radiacion")
    print("7. salir") 
print("---------------------------------")

opcion = input("elige una opcion ")

if opcion == "1":
    num1 = input("ingresa el primer numero: ")
    num1 = int(num1)    
    num2 = input("ingresa el segundo numero: ")
    num2 = input(num2)
    print("el resultado de la suma es :" ,num1+num2) 
    
 elif opcion == "2":
     num1 = input("ingresa el primer numero: ")
     num1 = int(num1)    
    num2 = input("ingresa el segunta numero: ")
    num2 = input(num2)
       print("el resultado de la resta es :" ,num1-num2)

elif opcion == "3":
    num1 = input("ingresa el primer numero: ")
    num1 = int(num1)    
    num2 = input("ingresa el segundo numero: ")
    num2 = input(num2)
    print("el resultado de la multiplicasion es :" ,num1*num2)

elif opcion == "4":
    num1 = input("ingresa el primer numero: ")
    num1 = int(num1)    
    num2 = input("ingresa el segundo numero: ")
    num2 = input(num2)
    print("el resultado de la divicion es :" ,num1/num2)

elif opcion == "5":
    num1 = input("ingresa el primer numero: ")
    num1 = int(num1)    
    num2 = input("ingresa el segundo numero: ")
    num2 = input(num2)
    print("el resultado de la potencia es :" ,num1**num2)

elif opcion == "6":
    num1 = input("ingresa el primer numero: ")
    num1 = int(num1)    
    num2 = input("ingresa el segundo numero: ")
    num2 = input(num2)
    print("el resultado de la radiacion es :" ,num1**(1/num2)
elif opcion == "7":
    print("gracias por usar la calculadora")
    break

else:
    print("opsion incorrecta intenta de nuevo.")

print("=============================")
print("        hasta pronto         ")
print("=============================")