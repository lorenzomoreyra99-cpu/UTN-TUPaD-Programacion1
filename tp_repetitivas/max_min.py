print("Ingrese un numero:")
num = int(input())


cant_numero = 4
max_numero = num
min_numero = num
pos_max = 1
pos_min = 1

for cont in range(2,cant_numero+1): #cont v
    print("Ingrese un numero:",(cont)) #el cont en el print es una instruccion que esta dentro del for por ende se va a repitir 4 veces
    num = int(input()) #aqui el usuarios pone 4 numeros garcias a q el cont del print lleva la cuenta
    if num > max_numero:#si esto es V significa q encontramos un maximo que va a ser actilizada en la variable mas_numero.
        pos_max = cont #cada num que  ingrese el usuario si es V se almacena en max num
        max_numero = num 
    elif num < min_numero: #sino el min encontrado de num se va a almacenar en min_numero almacenar
        pos_min = cont 
        min_numero = num
print("el maximo es",max_numero, "y salio en la posisicon",pos_max) 
print("el minimo es",min_numero, "y salio en la posisicon",pos_min)