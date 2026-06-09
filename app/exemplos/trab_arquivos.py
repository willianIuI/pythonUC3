import subprocess

#arquivo = open("app\exemplos\dados.txt","r")
#conteudo = arquivo.read()
#print(conteudo)
#arquivo.close


try:
    with open("app\exemplos\dados.txt","r") as arquivo:
        conteudo = arquivo.read()
        print(conteudo)
except FileExistsError:
    print("arquivo sumido")

#sobreescrita
with open("app\exemplos\dados.txt","w") as arquivo:
    arquivo.write("extra calamitas")

#adicionar novo conteudo
with open("app\exemplos\dados.txt","a") as arquivo:
    arquivo.write("e D.O.G\n")

#programa da minha escolhakkjk
subprocess.Popen(["code","app\exemplos\dados.txt"])