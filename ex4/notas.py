def calc_media(lista_notas):
    if len(lista_notas)<2:
        return "Insira duas ou mais notas"
    for i in lista_notas:
        if i<0 or i>10:
            return "Nota inválida"
    return sum(lista_notas)/len(lista_notas)
