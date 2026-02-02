import time
# \033[1;33m -> 1 para Negrito, 33 para Amarelo
# \033[0m    -> Reset para não pintar o que o usuário digitar

print("Seja Bem-vindo ao QUIZ Python")

#validação do inicio do jogo
while True:
    answer_user = input("Quer começar? (S/N) ").strip().upper()
    if answer_user == 'S':
        break
    elif answer_user == 'N':
        print("Atá a próxima")
        quit()
    else:
        print(f"\033[1;31mOpção invalida! Digite apensar S para Sim ou N para Não\033[0m")

score = 0
acertos = 0

time.sleep(1)
print("\n")

print(" Começando...")
time.sleep(1)
print("\n")

# --- PERGUNTA 1 --- 
print("\033[1;034mPrimeira Pergunta\033[0m")
time.sleep(1)
print("\n")

print("""\033[1;33mQuem desenvolveu o jogo Grand Theft Auto (GTA)?
      \033[0m \n (A) Rockstar Games 
      \n (B) Ubsoft 
      \n (C) Activision 
      \n (D) EA\n""")
# A resposta correta é (A)


answer_1 = input("Resposta: ")
time.sleep(1)

if answer_1.strip().upper() == "A":
    print(f"\033[1;33mResposta Correta\033[0m")
    score = score + 10
    acertos = acertos + 1
else:
    print(f"\033[1;31mResposta Errada\033[0m")

#--- Pergunta se quer continuar ---
#--- VALIDAÇÃO SE QUER CONTINUAR ---
while True:
    continuar = input("\nDeseja continuar para a próxima pergunta? (S/N): ").strip().upper()
    if continuar == 'S':
        break
    elif continuar == "N":
        print(f"Saindo... Pontuação final: {score}")
        quit()
    else:
        print(f"\033[1;31mOpção invalida! Digite apensar S para Sim ou N para Não\033[0m")

# --- PERGUNTA 2 --- 
print("\033[1;034mSegunda Pergunta\033[0m")
time.sleep(0.5)
print("\n")
print("""\033[1;33mQual empresa comprou a Mojang, criadora do Minecraft, em 2014?
      \033[0m \n (A) Sony 
      \n (B) Microsoft 
      \n (C) Nintendo 
      \n (D) Google\n""")

answer_2 = input("Resposta: ")
time.sleep(1)

if answer_2.strip().upper() == "B":
    print("\033[1;33mResposta Correta\033[0m")
    score = score + 10
    acertos = acertos + 1
else: 
    print("\033[1;31mResposta Errada\033[0m")
# A resposta correta é (B)

#--- Pergunta se quer continuar ---
#--- VALIDAÇÃO SE QUER CONTINUAR ---
while True:
    continuar = input("\nDeseja continuar para a próxima pergunta? (S/N): ").strip().upper()
    if continuar == 'S':
        break
    elif continuar == "N":
        print(f"Saindo... Pontuação final: {score}")
        quit()
    else:
        print(f"\033[1;31mOpção invalida! Digite apensar S para Sim ou N para Não\033[0m")

# --- PERGUNTA 3 --- 
print("\033[1;034mTerceira Pergunta\033[0m")
time.sleep(0.5)
print("\n")
print("""\033[1;33mQual estúdio polonês é responsável pela série de jogos The Witcher?
        \033[0m \n (A) CD Projekt Red 
        \n (B) Bethesda 
        \n (C) Capcom 
        \n (D) Konami\n""")
# # A resposta correta é (A)

answer_3 = input("Resposta: ")
time.sleep(1)

if answer_3.strip().upper() == "A":
    print("\033[1;33mResposta Correta\033[0m")
    score = score + 10
    acertos = acertos + 1
else: 
    print("\033[1;31mResposta Errada\033[0m")
print("\n")

# --- RESULTADO --- 

print(f"\033[1;034m{acertos} acertos e {score} pontos\033[0m")
print("\n")


#no futuro podemos por variaveis na coloração igual nas variaveis, exemplo abaixo.

# AMARELO = "\033[1;33m"
# RESET = "\033[0m"
# print(f"{AMARELO}Qual o nome do protagonista de GTA San Andreas?{RESET} \n (A) Franklin \n (B) Trevor \n (C) CJ \n (D) Niko Bellic\n")