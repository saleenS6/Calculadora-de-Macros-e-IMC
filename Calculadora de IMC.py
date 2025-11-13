def proteina(peso):
    proteina1 = peso * 1.6
    proteina2 = peso * 2.2
    return proteina1, proteina2

def carboidrato(peso):
	carboidrato1 = peso * 6
	carboidrato2 = peso * 8
	return carboidrato1, carboidrato2

def gordura(peso):
	gordura1 = peso * 0.7
	gordura2 = peso * 1.5
	return gordura1, gordura2

def calorias(sexo, peso, altura, idade):
    if sexo == "M":
     tmb = 88.4 +(13.5*peso) + (480*altura) - (5.6*idade) #A formula utilizada foi a Revisada de Harris-Benedict
    elif sexo == "F":
     tmb = 447.1 +(9.3*peso) + (308*altura) - (4.3*idade) #A formula utilizada foi a Revisada de Harris-Benedict

    return tmb

def IMC(peso, altura):
 imc = peso / (altura ** 2)
 print(f"seu IMC é: {imc:.2f}")
 if imc < 16:
  print("Seu estado é de Magreza grave. Procure um médico ou nutricionista.\n")
 elif imc < 17:
  print("Seu estado é de Magreza moderada. Precisa rever sua alimentação.\n")
 elif imc < 18.5:
  print("Seu estado é de Magreza leve. Precisa rever sua alimentação.\n")
 elif imc < 25:
  print("Você está Saudável. Parabéns!\n")
 elif imc < 30:
  print("Seu estado é de Sobrepeso. Precisa rever sua alimentação.\n")
 elif imc < 35:
  print("Seu estado é de Obesidade Grau I. Procure um médico ou nutricionista.\n")
 elif imc < 40:
  print("Seu estado é de Obesidade Grau II (severa). Procure um médico ou nutricionista.\n")
 else:
  print("Seu estado é de Obesidade Grau III (mórbida). Procure um médico ou nutricionista.\n")

def ndc(calorias, intensidade):
 if intensidade == 1:
  ndc = calorias * 1.2
 elif intensidade == 2:
  ndc = calorias * 1.38
 elif intensidade == 3:
  ndc = calorias * 1.6
 elif intensidade == 4:
  ndc = calorias * 1.73
 return ndc

def main():
 
 print ("--Bem vindo a Calculadora de IMC!--\n")
 sexo = input("Qual é o seu sexo? (M/F) " ).upper()
 idade = float(input ("Qual sua idade? "))
 peso = float(input("Qual seu peso (em KG)? "))
 altura = input("Qual sua Altura (em metros)? \n")
 altura = altura.replace(",",".")
 altura = float(altura)
 print("\n   Sobre sua rotina de exercícios físicos:")
 print("sedentário(não pratica atividade física) ----- 1")
 print("leve (1 à 3 dias de atividade leve) ---------- 2")
 print("moderado (3 à 5 dias de atividade moderada) -- 3")
 print("alto (5 à 6 dias de atividade intensa) ------- 4\n")
 intensidade = int(input("Com que intensidade você pratica exercícios físicos? "))
 
 print("Vamos calcular seu IMC:\n")
 IMC(peso, altura)
 print("(os seguintes cálculos são baseados em pessoas que praticam musculação regularmente)\n")
 print(f"você precisa consumir a seguinte quantidade de macros:")
 print(f"- Proteínas: {proteina(peso)[0]:.2f}g à {proteina(peso)[1]:.2f}g por dia.")
 print(f"- Carboidratos: {carboidrato(peso)[0]:.2f}g à {carboidrato(peso)[1]:.2f}g por dia.")
 print(f"- Gorduras: {gordura(peso)[0]:.2f}g à {gordura(peso)[1]:.2f}g por dia.\n")
 print(f"Seu metabolismo basal é de: {calorias(sexo, peso, altura, idade):.2f} calorias. (É o que seu corpo gasta em repouso)")
 print(f"\n(Necessidade Diária de Calorias - NDC)\nPara crescimento muscular: Mais de {ndc(calorias(sexo, peso, altura, idade), intensidade):.2f} calorias.")
 
if __name__ == "__main__":
 main()
