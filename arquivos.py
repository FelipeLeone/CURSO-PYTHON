#Abrir um arquivo de texto
#Ctrl mais a tecla ponto e virgula documenta varias linhas selecionadas de uma vez.
#with Automaticamente fecha o arquivo após o fim da operações ou operações
#as siginifica como


# with open("meuarquivo.txt", encoding="UTF-8", mode="r") as arquivo: #bloco de codigos
#     conteudo_arquivo = arquivo.read()
#     print(conteudo_arquivo)
# with open("meuarquivo.txt", encoding="UTF-8", mode="a")as arquivo:
#     # "a" vem de appende o "w" substitiu "r" leitura read=leitura write=gravar append=ascrescentar
#     arquivo.write("Escrevi nesse arquivo com o PITÃO")


planetas_novo ={"terra": "Tem muita água", "marte": "o planeta vermelho", "jupiter": "o maior gasoso do sistema solar"}
# with open("planetas.txt", mode="a", encoding="UTF-8") as arquivo:
#     for nome, desc in planetas.items():
#         arquivo.write(f"{nome}: {desc}, \n")

# texto = "marte:Planeta Vermelho"
# planeta, desc = texto.split(":")
# print(planeta, desc)

planetas = {}
with open("planetas.txt", mode="r" , encoding="UTF-8") as file:
    conteudo = file.readlines()
    print(conteudo)
    for linha in conteudo:
        linha = linha.strip().replace(",", "") #remover o  \n em todas as linhas.
        print(f"Conteúdo da linha :{linha}")
        chave, valor = linha.split(":", 1)    #split to many values to unpack
        print(f"{chave} | {valor}")
        planetas[chave] = valor
print(planetas)        

import json #despeja o conteudo dele, "virar a lata de lixo" "despejar"

#Gravação de Json (Dump)
with open("planetas.json", mode="w", encoding="UTF-8") as file:
    json.dump(planetas_novo, file, ensure_ascii=False, indent=4)

#Leitura de JSON, automaticamente um dicionário.
with open("planetas.json", mode="r", encoding="UTF-8") as file:
    planetas_do_json = json.load(file)
    print(planetas_do_json)
    print(planetas_do_json ["terra"])

    
#dicionario de dados, lembra do dicionario a palvra + o signficado ex teclado = serve para digitar textos.
    
