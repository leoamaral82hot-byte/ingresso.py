idade = int(input("Digite sua idade: "))
tipo_ingresso = input("Digite o tipo de ingresso(VIP ou Normal): ").lower()

if idade >= 18 and tipo_ingresso == "vip":
    print("Acesso a área VIP.")
elif idade >= 18 and tipo_ingresso == "normal":
    print("Acesso a área comun.")
elif idade >= 16 and idade <= 17 and {tipo_ingresso == "vip" or tipo_ingresso == "normal"}:
    print(f"Acesso permitido apenas com responsável a área {tipo_ingresso}.")
else:
    print("Acesso Negado!")
