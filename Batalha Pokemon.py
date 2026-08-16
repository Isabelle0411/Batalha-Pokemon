#Aluno(a): Eduarda Isabelle da Silva Ribeiro | Turno: Noite | Sala: 4
import random

restart_game = "sim"

while restart_game == "sim":
    player = input("Digite seu nome:")
    print("Bem vindo treinador(a)", player, "!! ")
    p1 = "Rockruff"
    p2 = "Litten"
    p3 = "Rowlet"
    print("Escolha seu pokemon")
    p0 = input("Digite p1 para o Rockruff, p2 para o Littie e p3 para o Rowlet:")

    if p0 == "p1":
        print("Parabens, voce escolheu o", p1)
    elif p0 == "p2":
        print("Parabens, voce escolheu o", p2)
    else:
        print("Parabens, voce escolheu o", p3)

    print("--------------------------------------")
    print("Hora de batalhar!!")

    inimigo = ['Sprigatito', 'Houndour', 'Gengar']
    enemy = random.choice(inimigo)
    print("Voce ira lutar contra o:", enemy)

    if enemy == "Sprigatito":
        atk_1 = ['Arranhão Floral', 'Folha Lâmina', 'Defesa']
        dmg_enemy = random.randint(12, 20)
        shield_enemy = 5
        hp_enemy = 100
    elif enemy == "Houndour":
        atk_2 = ['Mordida Sombria', 'Chama Sombria', 'Defesa']
        dmg_enemy = random.randint(12, 20)
        hp_enemy = 100
        shield_enemy = 5
    else:
        atk_3 = ['Língua Fantasma', 'Bola Sombria', 'Defesa']
        dmg_enemy = random.randint(12, 20)
        hp_enemy = 100
        shield_enemy = 5

    if p0 == "p1":
        p5 = p1
        ataques = ["Investida", "Pedra Rápida"]
        dmg_p0 = random.randint(12, 20)
        shield = 5
        hp_p0 = 100
    elif p0 == "p2":
        p5 = p2
        ataques = ["Arranhão", "Chama Afiada"]
        dmg_p0 = random.randint(12, 20)
        shield = 5
        hp_p0 = 100
    else:
        p5 = p3
        ataques = ["Folha Afiada", "Pancada Voadora"]
        dmg_p0 = random.randint(12, 20)
        shield = 5
        hp_p0 = 100

    print("----------------------")
    print("A batalha começou")
    player_choice = ""

    while player_choice != "4" and hp_p0 > 0 and hp_enemy > 0:
        print("Hp atual do", p5, ":", hp_p0, "  ||  Hp atual do", enemy, ":", hp_enemy)
        if p5 == p1:
            atk1 = "Investida"
            atk2 = "Pedra Rápida"
        elif p5 == p2:
            atk1 = "Arranhão"
            atk2 = "Chama Afiada"
        else:
            atk1 = "Folha Afiada"
            atk2 = "Pancada Voadora"

        print("1 -", atk1)
        print("2 -", atk2)
        print("3 - Defender")
        print("4 - Fugir")
        player_choice = input("Digite sua ação:")

        print("-----------------------------------------------------------------------")

        if enemy == "Sprigatito":
            ataque_enemy = random.choice(atk_1)
        elif enemy == "Houndour":
            ataque_enemy = random.choice(atk_2)
        elif enemy == "Gengar":
            ataque_enemy = random.choice(atk_3)
        dmg_enemy = random.randint(12, 20)

        if player_choice == "1":
            dano = dmg_p0
            if ataque_enemy == "Defesa":
                dano -= shield_enemy
                if dano < 0:
                    dano = 0
            hp_enemy -= dano
            print("Voce usou o", atk1, "ele causou", dano, "de dano ao", enemy)

        elif player_choice == "2":
            dano = dmg_p0
            if ataque_enemy == "Defesa":
                dano -= shield_enemy
                if dano < 0:
                    
                    dano = 0
            hp_enemy -= dano
            print("Voce usou o", atk2, "ele causou", dano, "de dano ao", enemy)

        elif player_choice == "3":
            if ataque_enemy == "Defesa":
                print("Voce defendeu, o inimigo também se defendeu.")
            else:
                dano = dmg_enemy - shield
                if dano < 0:
                    dano = 0
                hp_p0 -= dano
                print("Voce defendeu, o", enemy, "utilizou o ataque", ataque_enemy, "causando", dano, "de dano")

        elif player_choice == "4":
            print("O jogo acabou, voce fugiu")
            restart_game = input("Deseja jogar novamente? (sim/não): ")
            if restart_game == "sim":
                print("---------------------")
                break
            elif restart_game == "não":
                break
            else:
                print("Tente novamente")
                restart_game = input("Deseja jogar novamente? (sim/não): ")
                break

        if player_choice in ["1", "2"] and hp_enemy > 0:
            if ataque_enemy == "Defesa":
                print("O", enemy, "utilizou Defesa. O próximo ataque causará menos dano.")
                shield_enemy = 5
            else:
                hp_p0 -= dmg_enemy
                print("O", enemy, "utilizou", ataque_enemy, "e causou", dmg_enemy, "de dano")

        if hp_p0 <= 0:
            print("----------------------------------------------------")
            print("Voce perdeu, talvez na proxima vez voce tenha sorte")
            restart_game = input("Deseja jogar novamente? (sim/não): ")

        elif hp_enemy <= 0:
            print("Parabens!! Voce ganhou")
            restart_game = input("Deseja jogar novamente? (sim/não): ")

        if restart_game == "sim":
            print("----------------------------------------------------")
        elif restart_game == "não":
            break
        else:
            print("Tente novamente")
            restart_game = input("Deseja jogar novamente? (sim/não): ")
                   