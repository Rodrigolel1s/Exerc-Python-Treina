#Entrada

homens = int(input("Digite o total de homens inscritos:"))
mulheres = int(input("Digite o total de mulheres inscritas:"))
ausentes = int(input("Digite o total de ausentes inscritos:"))

#Processamento

totalInscritos = homens + mulheres + ausentes 

p1 = (homens * 100) / totalInscritos
p2 = (ausentes * 100) / (homens + mulheres)

#Saida

print(f'Percentual de Homens em relação ao total de inscritos: {p1:.4f}%')
print(f'Percentual de Ausentes em relação ao total de presentes: {p2:.4f}%')


