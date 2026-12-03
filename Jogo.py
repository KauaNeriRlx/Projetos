import random

# FASE 1
vida_piloto = 50
vida_adversario = 100
defesas_restantes = 3

nome = input("Qual seu nome, piloto? (Nao podera ser trocado, cuidado) :")
print("24h nurburgring pratica")
print("Nordschleife")
print("===============================")

while vida_piloto > 0 and vida_adversario > 0:
    print(f"\nSua vida: {vida_piloto} | Vida do adversario: {vida_adversario}")
    print(f"Defesas restantes: {defesas_restantes}")
    escolha = input("O adversario atacou! Defender? (sim/nao): ").lower()
    if escolha == "sim" and defesas_restantes > 0:
        defesas_restantes -= 1
        chance_defesa = random.randint(1, 3)
        if chance_defesa == 1:
            print("Oloko que aura, bela defesa")
        else:
            dano = random.randint(1, 5)
            vida_piloto -= dano
            print(f"Jeff: {nome}, se acalme, voce perdeu {dano} de dano")
    else:
        dano = random.randint(1, 5)
        vida_piloto -= dano
        print(f"Voce nao virou o 【entity-Sergio Perez¦canonical_name=Sergio Perez】, perdeu {dano} de dano.")

    if vida_piloto <= 0:
        break

    print("\n--- SUA VEZ DE ATACAR ---")
    print("1 - Ataque normal")
    print("2 - Fazer divebomb")
    ataque = input("Escolha (1 ou 2): ")

    if ataque == "1":
        dano = random.randint(10, 20)
        vida_adversario -= dano
        print(f"Acertou! Adversario perdeu {dano} de vida.")
    elif ataque == "2":
        chance = random.randint(1, 10)
        if chance > 2:
            dano = random.randint(40, 50)
            vida_adversario -= dano
            print(f"DIVEBOMB, ultrapassagem feita! Adversario perdeu {dano} de vida.")
            print(f"Jeff: otima ultrapassagem {nome}, pra voce parece facil")
        else:
            dano = random.randint(5, 10)
            vida_piloto -= dano
            print(f"Voce errou a manobra! perdeu {dano} de vida pela batida no adversario!")
    else:
        print("Opcao invalida! Voce perdeu a vez.")

print("\n===============================")
if vida_piloto > 0:
    print("VITORIA! Voce cruzou a linha de chegada em primeiro!")
    input(f"Jeff: parabens pela vitoria, {nome}, na classificacao voce se sairia muito melhor (aperte ENTER)")
else:
    print("DERROTA! Seu carro quebrou antes do fim.")

# FASE 2
vida_piloto = 50
vida_schumacher = 110
defesas_restantes = 3

print("=============================")
print("FASE 2")
print("24h nurburgring classificacao")
print("Nordschleife")
print("===============================")
print("【entity-Schumacher¦canonical_name=Michael Schumacher】: esse e o cara que roubou minha pole na classificacao? Isso vai ser facil")
print(f"Jeff: {nome} e novo na f1! E ainda nessa pista e perigoso, nao o subestime.")
print("【entity-Schumacher¦canonical_name=Michael Schumacher】: Ta bom, ta bom, vamos ver como ele se sai")

while vida_piloto > 0 and vida_schumacher > 0:
    print(f"\nSua vida: {vida_piloto} | 【entity-Schumacher¦canonical_name=Michael Schumacher】: {vida_schumacher}")
    print(f"Defesas restantes: {defesas_restantes}")
    escolha = input("Jeff: O 【entity-Schumacher¦canonical_name=Michael Schumacher】 vai atacar! Voce vai defender? (sim/nao): ").lower()
    if escolha == "sim" and defesas_restantes > 0:
        defesas_restantes -= 1
        chance_defesa = random.randint(1, 3)
        if chance_defesa == 1:
            print("Oloko que aura, bela defesa")
        else:
            dano = random.randint(1, 5)
            vida_piloto -= dano
            print(f"Jeff: {nome}, se acalme, voce perdeu {dano} de dano")
    else:
        dano = random.randint(1, 5)
        vida_piloto -= dano
        print(f"Voce nao virou o 【entity-Sergio Perez¦canonical_name=Sergio Perez】, perdeu {dano} de dano.")

    if vida_piloto <= 0:
        break

    print("\n--- SUA VEZ DE ATACAR ---")
    print("1 - Ataque normal")
    print("2 - Fazer divebomb")
    print("3 - Brake check")
    ataque = input("Escolha (1,2 ou 3): ")

    if ataque == "1":
        dano = random.randint(10, 20)
        vida_schumacher -= dano
        print(f"Acertou! 【entity-Schumacher¦canonical_name=Michael Schumacher】 perdeu {dano} de vida.")
    elif ataque == "2":
        chance = random.randint(1, 10)
        if chance > 2:
            dano = random.randint(40, 50)
            vida_schumacher -= dano
            print(f"DIVEBOMB, ultrapassagem feita! 【entity-Schumacher¦canonical_name=Michael Schumacher】 perdeu {dano} de vida.")
            print(f"Jeff: otima ultrapassagem {nome}, pra voce parece facil")
        else:
            dano = random.randint(5, 10)
            vida_piloto -= dano
            print(f"Voce errou a manobra! perdeu {dano} de vida!")
    elif ataque == "3":
        chance = random.randint(1, 10)
        if chance > 3:
            dano = random.randint(50, 60)
            vida_schumacher -= dano
            print(f"Jeff: isso foi arriscado {nome}, mas deu certo! 【entity-Schumacher¦canonical_name=Michael Schumacher】 perdeu {dano} de vida. Segure a posicao agora")
        else:
            dano = random.randint(10, 15)
            vida_piloto -= dano
            print(f"Jeff: {nome}! Cuidado, o Schumacher e muito arriscado para isso.")
    else:
        print("Opcao invalida! Voce perdeu a vez.")

print("\n===============================")
if vida_piloto > 0:
    print("VITORIA! Voce cruzou a linha de chegada em primeiro!")
    input(f"Jeff: GARANTIMOS A POLE!, PARABENS {nome}, voce vai voar na corrida! (aperte ENTER)")
    input("Jeff: meu deus, nao e possivel (Aperte ENTER nas proximas frases ate a FASE 3: O FINAL)")
    input(f"{nome}: Que foi Jeff?")
    input("Jeff: Voce esta sendo investigado pela sua manobra arriscada...")
    input("Jeff: A 【entity-FIA¦canonical_name=FIA】 te disse, ou aceita e leva punicao ou voce paga uma multa por falta de responsabilidade...")
else:
    print("DERROTA! Seu carro quebrou antes do fim.")

# FASE 3 - A tua ja estava perfeita, mantive igual
vida_piloto = 50
vida_schumacher = 100
defesas_restantes = 3
avisos_fia = 0

print("=============================")
print("FASE 3: O FINAL")
print("24h nurburgring corrida")
print("Nordschleife")
print("===============================")
print(f"Schumacher: Eae {nome}, fiquei sabendo que a FIA ta nas suas costas")
print("Schumacher: Boa sorte na vitoria")

while vida_piloto > 0 and vida_schumacher > 0:
    print(f"\nSua vida: {vida_piloto} | Vida do Schumacher: {vida_schumacher}")
    print(f"Defesas restantes: {defesas_restantes} | Avisos FIA: {avisos_fia}")
    print("O adversario atacou!")
    escolha = input("O adversario atacou! Defender? (sim/nao): ").lower()
    if escolha == "sim" and defesas_restantes > 0:
        defesas_restantes -= 1
        chance_defesa = random.randint(1, 3)
        if chance_defesa == 1:
            print("Oloko que aura, bela defesa! Voce nao tomou dano!")
        else:
            dano = random.randint(1, 5)
            vida_piloto -= dano
            print(f"Jeff: {nome}, se acalme, voce perdeu {dano} de dano")
    else:
        dano = random.randint(1, 5)
        vida_piloto -= dano
        print(f"\nJeff: POR QUE VOCE DEIXOU ELE PASSAR {nome} perdeu {dano} de dano.")

    if vida_piloto <= 0:
        break

    print("\n--- SUA VEZ DE ATACAR ---")
    print("1 - Ataque normal")
    print("2 - Fazer divebomb")
    print("3 - Brake check (arriscado, a 【entity-FIA¦canonical_name=FIA】 olha!)")
    ataque = input("Escolha (1, 2 ou 3): ")

    if ataque == "1":
        dano = random.randint(10, 20)
        vida_schumacher -= dano
        print(f"BOA! 【entity-Schumacher¦canonical_name=Michael Schumacher】 perdeu {dano} de vida.")
    elif ataque == "2":
        chance = random.randint(1, 10)
        if chance > 2:
            dano = random.randint(40, 50)
            vida_schumacher -= dano
            print(f"DIVEBOMB, ultrapassagem feita! 【entity-Schumacher¦canonical_name=Michael Schumacher】 perdeu {dano} de vida.")
            print(f"Jeff: otima ultrapassagem {nome}, pra voce parece facil")
        else:
            dano = random.randint(5, 10)
            vida_piloto -= dano
            print(f"Voce errou a manobra! perdeu {dano} de vida pela batida no adversario!")
    elif ataque == "3":
        chance = random.randint(1, 10)
        if chance > 3:
            dano = random.randint(50, 60)
            vida_schumacher -= dano
            avisos_fia += 1
            print(f"Jeff: isso foi arriscado {nome}, mas deu certo! Segure a posicao agora")
            print(f"FIA: Manobra sob investigacao! Avisos: {avisos_fia}")
            if avisos_fia >= 2:
                print("FIA: Voce esta sendo investigado pela sua manobra arriscada...")
                dano_fia = 10
                vida_piloto -= dano_fia
                print(f"Voce levou punicao da FIA e perdeu {dano_fia} de vida!")
        else:
            dano = random.randint(10, 15)
            vida_piloto -= dano
            print(f"Jeff: {nome}! Cuidado, o 【entity-Schumacher¦canonical_name=Michael Schumacher】 e muito arriscado para isso.")
    else:
        print("Opcao invalida! Voce perdeu a vez.")

print("\n===============================")
if vida_piloto > 0:
    print("VITORIA! Voce cruzou a linha de chegada em primeiro!")
    input(f"Jeff: parabens pela vitoria, {nome}, VOCE NOS TIROU DO NOSSO JEJUM DE 3 ANOS SEM VENCER!")
    if avisos_fia >= 2:
        print(f"Jeff: voce foi multado em 2.000 dolares {nome}, espero que nao seja muito...")
        print("Jeff: mas de qualquer jeito, PARABENS PELA VITORIA!, TIROU DO NOSSO JEJUM DE 3 ANOS")
else:
    print("DERROTA! Seu carro quebrou antes do fim.")
