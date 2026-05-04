from colorama import Fore, Style, init

init()

# Lista com porcentagens simuladas
niveis = [15, 39, 59, 75, 95]

# Função que define a cor e mensagem
def verificar_nivel(porcentagem):
    if porcentagem <= 20:
        print(Fore.RED + f"{porcentagem}% - Muito baixo (CRÍTICO)")
    
    elif porcentagem <= 40:
        print(Fore.YELLOW + f"{porcentagem}% - Baixo")
    
    elif porcentagem <= 60:
        print(Fore.GREEN + f"{porcentagem}% - Médio")
    
    elif porcentagem <= 80:
        print(Fore.CYAN + f"{porcentagem}% - Alto")
    
    elif porcentagem <= 100:
        print(Fore.BLUE + f"{porcentagem}% - Muito alto (ALERTA)")
    
    else:
        print("Valor inválido")


verificar_nivel(niveis[0])
verificar_nivel(niveis[1])
verificar_nivel(niveis[2])
verificar_nivel(niveis[3])
verificar_nivel(niveis[4])


print(Style.RESET_ALL)