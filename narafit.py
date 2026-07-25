

alunos = {
    'nome': [],
    'idade': [],
    'altura': [],
    'peso': [],
    'imc': [],
    'classificacao': []
}

def tratamento_idade():
    while True:
        try:
            idade = int(input('Qual a sua idade? '))

            if idade <= 0:
                print('Digite uma idade maior que zero.')
                continue

            print('Idade cadastrada!')
            return idade

        except ValueError:
            print('Digite apenas números inteiros.')


def tratamento_altura():
    while True:
        try:
            altura = float(input('Qual a sua altura (m)? '))

            if altura <= 0:
                print('A altura deve ser maior que zero.')
                continue

            print('Altura cadastrada!')
            return altura

        except ValueError:
            print('Digite apenas números válidos.')

def tratamento_peso():
    while True:
        try:
            peso = float(input('Qual o seu peso (kg)? '))

            if peso <= 0:
                print('O peso deve ser maior que zero.')
                continue

            print('Peso cadastrado!')
            return peso

        except ValueError:
            print('Digite apenas números válidos.')

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

def classificar_imc(imc):

    if imc < 18.5:
        return 'Abaixo do peso'

    elif imc < 25:
        return 'Peso normal'

    elif imc < 30:
        return 'Sobrepeso'

    else:
        return 'Obesidade'

def cadastrar_aluno(alunos):

    print('\n=== Cadastro de Aluno ===')
    while True:
        nome = input('Nome: ').strip().title()

        if nome == '':
            print('Digite um nome válido.')
        else:
            break

    idade = tratamento_idade()

    altura = tratamento_altura()

    peso = tratamento_peso()

    imc = calcular_imc(peso, altura)

    classificacao = classificar_imc(imc)

    alunos['nome'].append(nome)
    alunos['idade'].append(idade)
    alunos['altura'].append(altura)
    alunos['peso'].append(peso)
    alunos['imc'].append(imc)
    alunos['classificacao'].append(classificacao)

    print('\nAluno cadastrado com sucesso!')

def listar_alunos(alunos):

    if len(alunos['nome']) == 0:
        print('\nNenhum aluno cadastrado.')
        return

    print('\n===== LISTA DE ALUNOS =====')

    for i in range(len(alunos['nome'])):

        print(f'\nAluno {i + 1}')
        print(f'Nome: {alunos["nome"][i]}')
        print(f'Idade: {alunos["idade"][i]} anos')
        print(f'Altura: {alunos["altura"][i]:.2f} m')
        print(f'Peso: {alunos["peso"][i]:.2f} kg')
        print(f'IMC: {alunos["imc"][i]:.2f}')
        print(f'Classificação: {alunos["classificacao"][i]}')

def mostrar_estatisticas(alunos):

    if len(alunos['nome']) == 0:
        print('\nNenhum aluno cadastrado.')
        return

    quantidade = len(alunos['nome'])

    print('\n===== ESTATÍSTICAS =====')
    print(f'Quantidade de alunos: {quantidade}')

    soma_idades = 0

    for idade in alunos['idade']:
        soma_idades += idade

    media = soma_idades / quantidade

    print(f'Média de idade: {media:.1f} anos')

    indice_mais_novo = 0
    indice_mais_velho = 0

    for i in range(len(alunos['nome'])):

        if alunos['idade'][i] < alunos['idade'][indice_mais_novo]:
            indice_mais_novo = i

        if alunos['idade'][i] > alunos['idade'][indice_mais_velho]:
            indice_mais_velho = i

    print(f'\nAluno mais novo: {alunos["nome"][indice_mais_novo]}')
    print(f'Idade: {alunos["idade"][indice_mais_novo]} anos')

    print(f'\nAluno mais velho: {alunos["nome"][indice_mais_velho]}')
    print(f'Idade: {alunos["idade"][indice_mais_velho]} anos')

    abaixo_peso = 0
    peso_normal = 0
    sobrepeso = 0
    obesidade = 0

    for classificacao in alunos['classificacao']:

        if classificacao == 'Abaixo do peso':
            abaixo_peso += 1

        elif classificacao == 'Peso normal':
            peso_normal += 1

        elif classificacao == 'Sobrepeso':
            sobrepeso += 1

        else:
            obesidade += 1

    print('\n===== CLASSIFICAÇÃO IMC =====')
    print(f'Abaixo do peso: {abaixo_peso}')
    print(f'Peso normal: {peso_normal}')
    print(f'Sobrepeso: {sobrepeso}')
    print(f'Obesidade: {obesidade}')

def mostrar_menu():
    while True:
        print('\n' + '=' * 30)
        print('      NARA FIT')
        print('=' * 30)
        print('1 - Cadastrar aluno')
        print('2 - Listar alunos')
        print('3 - Ver estatísticas')
        print('4 - Sair')

        opcao = input('\nEscolha uma opção: ')

        if opcao in ('1', '2', '3', '4'):
            return opcao

        print('\nOpção inválida. Tente novamente.')
        
while True:

    opcao = mostrar_menu()

    if opcao == '1':
        cadastrar_aluno(alunos)

    elif opcao == '2':
        listar_alunos(alunos)

    elif opcao == '3':
        mostrar_estatisticas(alunos)

    elif opcao == '4':
        print('\nObrigado por fazer parte do time Nara Fit.')
        break
