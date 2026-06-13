#Solicitando informações de acesso ao usuário
email = input("Digete o e-mail de acesso: ")
senha = input("Digite a senha de acsso: ")

# Verificando se o e-mail está cadastrado
if email == "teste@teste.com.br":
  print("email correto")
else:
  print("usuário não cadastrado")  

#Verificando se a senha está correta e liberando acesso ao sistema
if senha == "123456":
    print("Bem Vindo ao sistema da Fabrica")
else:
   print("Senha incorreta")    
