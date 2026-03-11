n1 = float(input("ingresa un numero "))
n2 = float(input("ingresa un numero "))
n3 = float(input("ingresa un numero "))
if n1 >= n2 and n1 >= n3:
   mayor = n1
elif n2 >= n1 and n2 >= n3:
   mayor = n2
else:
   mayor = n3
print("El número mayor es:", mayor)
