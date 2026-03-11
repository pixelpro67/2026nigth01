while True:
    try: 
        n1 = int(input("de que numero sera la tabla "))
        break
    except ValueError:
        print("por favor introduce un numero entero pinche pendejo")
iter = 0
while iter < 11:
    print(f"{n1} * {iter} = {n1*iter}")
    iter = iter + 1