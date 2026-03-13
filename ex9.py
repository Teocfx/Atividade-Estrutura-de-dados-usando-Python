"""9. Validador de Senha: Crie um loop while que peça uma senha. Se a
senha for "python123", mostre "Acesso Permitido" e use break. Caso
contrário, peça novamente.
"""
senha_correta = "python123"
while True:
    senha = input("Digite a senha: ")
    
    if senha == senha_correta:
        print("Acesso Permitido")
        break
    else:
        print("Senha incorreta. Tente novamente.")