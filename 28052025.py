#28052025 OPERADORES AND E OR
# VV = V
# FV =F
# VF= F#

##


##  DESAFIO #3 - COMPETIÇÃO POWER LIFTERS 2024.  
#  Está acontecendo uma competição de POWER LIFTERS e atualmente há 2 atletas competindo, Chris Bumstead e Ramón Dino 
#  Sua missão é criar um código que irá determinar qual dos atletas é o vencedor. 
#  Regras: 
#  1 - Os atletas se desafiam em 4 modalidades, cada modalidade concede uma pontuação de 0 até 200; 
#  2 - Após o término das 4 modalidades, calculamos a média de pontos dos dois atletas. 
#  3 - Por fim, vence o atleta que atingir a maior média, um empate é possível. 
#  COMO CALCULAR MÉDIA? 
#  Some todos os pontos do atleta, divida a soma pelo número de pontos(4); 
#  LEMBRE-SE DA ORDEM DAS OPERAÇÕES NA MATEMÁTICA.   Dados para testar o código: 
#  Chris Bumstead: 127, 185 , 134, 199. 
#  Ramón Dino: 115, 190, 136, 197.#


##  DESAFIO #3 - COMPETIÇÃO POWER LIFTERS 2024.  
#  Está acontecendo uma competição de POWER LIFTERS e atualmente há 2 atletas competindo, Chris Bumstead e Ramón Dino 
#  Sua missão é criar um código que irá determinar qual dos atletas é o vencedor. 
#  Regras: 
#  1 - Os atletas se desafiam em 4 modalidades, cada modalidade concede uma pontuação de 0 até 200; 
#  2 - Após o término das 4 modalidades, calculamos a média de pontos dos dois atletas. 
#  3 - Por fim, vence o atleta que atingir a maior média, um empate é possível. 
#  COMO CALCULAR MÉDIA? 
#  Some todos os pontos do atleta, divida a soma pelo número de pontos(4); 
#  LEMBRE-SE DA ORDEM DAS OPERAÇÕES NA MATEMÁTICA.   Dados para testar o código: 
#  Chris Bumstead: 127, 185 , 134, 199. 
#  Ramón Dino: 115, 190, 136, 197.#


media_Ramon = (115+190+136+197)/4 #169.5
media_CBUm = (127+185+134+199)/4 #161.25

if media_CBUm > media_Ramon:
    print ("Chris Bumtead Parabéns você é o Campeão !!!")
elif media_CBUm < media_Ramon:
    print ("Ramon Dino Venceu Parabéns!!!") 
else:
    print ("Vocês empataram !!! Parabéns Pelo Show... ") 

#Incrementos/acumuladorews/Variáveis de Controle.



