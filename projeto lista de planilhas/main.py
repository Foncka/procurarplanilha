print("Olá esse programa foi criado para puxar todas as planilhas no computador e listar elas aqui.")
print("Escolha a opção desejada:\n")

print("1: Listar todas as planilhas do computador" \
"\n2: Listar pasta especifica" \
"\n3: Sair do programa" \
"")

menu=int(input("Digite sua opção: "))
print(menu)

if menu == 1:
    import os

    planilhas = []

    for root, dirs, files in os.walk("C:/"):
        for file in files:
            if file.endswith((".xls", ".xlsx", ".xlsm", ".csv")):
                planilhas.append(os.path.join(root, file))

    print("Planilhas encontradas:")
    for planilha in planilhas:
        print(planilha)

if menu == 2:
    import os

    pasta = input("Digite o caminho da pasta que deseja listar as planilhas: ")

    planilhas = []

    for root, dirs, files in os.walk(pasta):
        for file in files:
            if file.endswith((".xls", ".xlsx", ".xlsm", ".csv")):
                planilhas.append(os.path.join(root, file))

    print("Planilhas encontradas na pasta especificada:")
    for planilha in planilhas:
        print(planilha)