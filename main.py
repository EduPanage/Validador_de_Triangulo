import os, time

print('\n\nValidando Triângulos\n\n')

side1 = float(input('Primeiro lado: '))
side2 = float(input('Segundo lado: '))
side3 = float(input('Terceiro lado: '))

sum = side1 + side2 + side3

os.system('cls')
print('\n\nAnalisando as informações...\n\n')
time.sleep(2)
os.system('cls')

print(f'\n\nA soma dos lados é {sum:.2f}!')

if (side1 + side2 > side3) and (side1 + side3 > side2) and (side2 + side3 > side1):
    if side1 == side2 == side3:
        print('\nÉ um Triângulo Equilátero!\n\n')
        time.sleep(2)
        os.system('cls')
    elif side1 != side2 and side1 != side3 and side2 != side3:
        print('\nÉ um Triângulo Escaleno!\n\n')
        time.sleep(2)
        os.system('cls')
    else:
        print('\nÉ um Triângulo Isósceles!\n\n')
        time.sleep(2)
        os.system('cls')
        
else:
    print('\nOs valores informados NÃO formam um triângulo.\n\n')
    time.sleep(2)
    os.system('cls')