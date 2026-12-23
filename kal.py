#kalkulator
#kalkulator by Noxzy404
M = "\033[31m"
H = "\033[32m"
K = "\033[33m"
B = "\033[34m"
U = "\033[35m"
C = "\033[36m"
RESET = "\033[0m"


logo = '''                                             
    
| |   ___     .---.   | |   | |   ___    ___  ___   | |    .---.   | |_       .--.    ___ .-.    
| |  (   )   / .-, \  | |   | |  (   )  (   )(   )  | |   / .-, \ (   __)    /    \  (   )   \   
| |  ' /    (__) ; |  | |   | |  ' /     | |  | |   | |  (__) ; |  | |      |  .-. ;  | ' .-. ;  
| |,' /       .'`  |  | |   | |,' /      | |  | |   | |    .'`  |  | | ___  | |  | |  |  / (___) 
| .  '.      / .'| |  | |   | .  '.      | |  | |   | |   / .'| |  | |(   ) | |  | |  | |        
| | `. \    | /  | |  | |   | | `. \     | |  | |   | |  | /  | |  | | | |  | |  | |  | |        
| |   \ \   ; |  ; |  | |   | |   \ \    | |  ; '   | |  ; |  ; |  | ' | |  | '  | |  | |        
| |    \ .  ' `-'  |  | |   | |    \ .   ' `-'  /   | |  ' `-'  |  ' `-' ;  '  `-' /  | |        
(___ ) (___) `.__.'_. (___) (___ ) (___)   '.__.'   (___) `.__.'_.   `.__.    `.__.'  (___)       '''
print(M + logo + RESET)

print(H+f"==========KALKULATOR SEDERHANA BY NOXZY=========="+RESET)


number1 = int(input(C+f"number1 :"+RESET))
operator_kalkulator = input(B+f"input operator(+,-,*,/) :"+RESET)
number2 = int(input(C+f"number2 :"+RESET))

if operator_kalkulator == "+":
    hasil = number1 + number2
elif operator_kalkulator == "-":
    hasil = number1 - number2
elif operator_kalkulator == "*":
    hasil = number1 * number2
elif operator_kalkulator == "/":
    if number2 != 0:
        hasil = number1 / number2
    else:
        hasil = (M+"error!"+RESET)
else:
    hasil = (M+"operator invalid"+RESET)

print(C+"=============================="+RESET)        
print(H+f"hasil", hasil, RESET)
print(C+"=============================="+RESET)