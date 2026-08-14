import json

print('app de treino')

# carregar exercícios
try:
    with open('exercicios.json', 'r') as arquivo:
        exercicios = json.load(arquivo)

    if not all(len(ex) == 4 for ex in exercicios):
        exercicios = []

except:
    exercicios = []

while True:
    print('\n1 - adicionar exercício')
    print('2 - ver treino')
    print('3 - sair')
    print('4 - apagar exercício')

    opcao = input('escolha uma opção: ')

    # adicionar exercício
    if opcao == '1':
        nome = input('qual o exercício? ')
        carga = input('qual a carga? ')
        series = input('quantas séries? ')
        reps = input('quantas repetições? ')

        exercicios.append([nome, carga, series, reps])

        with open('exercicios.json', 'w') as arquivo:
            json.dump(exercicios, arquivo, indent=4)

        print('exercício adicionado!')

    # ver treino
    elif opcao == '2':
        if not exercicios:
            print('nenhum exercício adicionado!')
        else:
            for i, ex in enumerate(exercicios):
                print(f'{i} - {ex[0]} - {ex[1]}kg - {ex[2]} séries - {ex[3]} reps')

    # sair
    elif opcao == '3':
        print('saindo do app, até mais!')
        break

    # apagar exercício
    elif opcao == '4':
        if not exercicios:
            print('nenhum exercício para apagar!')
        else:
            for i, ex in enumerate(exercicios):
                print(f'{i} - {ex[0]}')

            apagar = int(input('qual exercício quer apagar? '))

            if apagar >= 0 and apagar < len(exercicios):
                exercicios.pop(apagar)

                with open('exercicios.json', 'w') as arquivo:
                    json.dump(exercicios, arquivo, indent=4)

                print('exercício apagado!')
            else:
                print('número inválido!')

    else:
        print('opção inválida!')
