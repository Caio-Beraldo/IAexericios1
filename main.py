import random

def verificar_autonomia_bike(capacidade_bateria:float, consumo:float)->str:
    autonomia_km = capacidade_bateria / consumo
    if autonomia_km >= 50.0:
        # Regra Deterministica(Calculo exato)
        return f"PARA VIAGENS LONGAS ({autonomia_km:1f}km)"
    return f"PARA VIAGENS URBANAS ({autonomia_km:1f}km)"

# Função que simula a abordagem Generativa
# Estimativa da IA conversar com o cliente
def simular_estimativa(autonomia_base:float)->float:
    #simula a oscilação do assistente
    ruido = random.gauss(0,3) # Variacao de até 3km
    estimativa = autonomia_base + ruido
    return estimativa

#Simulacao do cliente

bateria_wh = 500.0 #bateria de 500 Wh(Watt-hora)
consumo_wh_km = 10.0 # Consumo médio de 10 Wh por km

autonomia_teorica = bateria_wh / consumo_wh_km

#Execução e exibição dos resultados
print("Determinístico: ",verificar_autonomia_bike(bateria_wh,consumo_wh_km))
print(f"Generativo Simulado:  {simular_estimativa(autonomia_teorica):1f}km")

# Ex 2

def salgados(massa:int,consumo:int)->str:
    consumo_medio = massa / consumo
    if consumo_medio >= 10:
        return f"Tao consumindo bastante({consumo_medio:1f})"
    return f"Nao compram salgado aqui por algum motivo({consumo_medio:1f})"

def simular_estimativa2(consumo_base:int)->int:
    ruido = random.gauss(0,3)
    estimativa = consumo_base + ruido
    return estimativa

estoque = 500 # 500 gramas
consome = 50 # 50 gramas / pessoa

consumo_medio = estoque / consome

print("Deterministico: ", salgados(estoque,consome))
print(f"Generativo Simulado: {simular_estimativa2(consumo_medio):1f}")
 
def tempo_encomenda(tempo_sugerido:float,tempo_disponivel:float,fator_folga:float =1)->dict:
    #calcular quantas vezes o tempo disponivel é maior que o tempo previsto pela IA
    fator_folga_obtido = tempo_disponivel / tempo_sugerido
    valido = fator_folga_obtido >= fator_folga
    return{
        "Tempo Sugerido " :tempo_sugerido,
        "Folga": round(fator_folga_obtido,2),
        "Status_Produto": "aceito" if valido else "Rejeitado" 
    }
tempo_sugerido_ia = 45.0
tempo_disponivel = 50.0
resultado_encomenda = tempo_encomenda(tempo_sugerido_ia,tempo_disponivel)
print("Resultado da validação da Encomenda", resultado_encomenda)