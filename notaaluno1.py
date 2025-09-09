import time


while True:
    alunos = ["Maria", "Ana", "Jubileu"]
    notas = {aluno: [] for aluno in alunos}
    professor = ["Jose"]
    media = 6
    
    
    print('Seja bem vindo ao sistema de professores!')
    time.sleep(0.5)
    
    sistema = input(str('Deseja continuar no sistema? ')).lower().strip()
    
    if sistema in ["s", "sim", "si"]:
        print('Entrando no Sistema')
    else:
        break
    
    time.sleep(0.5)
    
    nome = input(str('Bom dia, qual o seu nome professor? '))
    
    if nome in [p.lower() for p in professor]:
        professor_correto = [p for p in professor if p.lower() == nome][0]
        print(f'Seja bem vindo {professor_correto}')
    else:
        print('Professor nao encontrado!')
        continue
    
    time.sleep(1)
    
    aluno_cadastro = input(str('Deseja cadastrar nota de alunos? ')).lower().strip()
    
    if aluno_cadastro in ["s", "sim", "si"]:
        print('Iniciado cadastros!')

    else:
        continue
    
    nome_aluno = input(str('Qual aluno deseja adicionar  a nota? ')).lower().strip()
    if nome_aluno in [a.lower() for a in alunos]:
        aluno_correto = [a for a in alunos if a.lower() == nome_aluno][0]
        print('Aluno Encontrado!')
                
        nota = float(input(f'Digite a nota de {aluno_correto}: '))
        notas[aluno_correto].append(nota)
        
        soma = 0
        for n in notas[aluno_correto]:
            soma += n
        media_aluno = soma / len(notas[aluno_correto])

        if media_aluno >= media:
            print(f'{aluno_correto} está APROVADO com média {media_aluno:.2f}! ✅')
        else:
            print(f'{aluno_correto} está REPROVADO com média {media_aluno:.2f}! ❌')
    else:
        print('Aluno nao encontrado!')
        continue
    
    time.sleep(1)
    print("\n=== Boletim Atual ===")
    for aluno, lista_notas in notas.items():
        if lista_notas:
            soma = 0
            for n in lista_notas:
                soma += n
            media_aluno = soma / len(lista_notas)

            situacao = "Aprovado" if media_aluno >= media else "Reprovado"
            print(f"{aluno}: Notas {lista_notas} | Média {media_aluno:.2f} - {situacao}")
    print("=====================\n")
        
       
    
    