#Programa de monitoramento da temperatura ambiente
#Estrutura Condicional Aninhada

print()
print("\n** MONITORAMENTO DA TEMPERATURA AMBIENTE **\n")

#Entrada

temperatura = float(input("Informe a temperatura atual: "))

#Processamento

if temperatura < 0:
    print("\nTemperatura abaixo de zero! Cuidado com o congelamento.\n")
else: 
    if temperatura < 15:
        print("\nFrio intenso no laboratório.\n")
    else:
        if temperatura < 25:
            print("\nTemperatura agradável no laboratório.\n")
        else:
            print("\nTemperatura alta! Ligar sistema de refrigeração.", end = "\n\n")
