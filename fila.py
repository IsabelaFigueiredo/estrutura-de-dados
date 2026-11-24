from elemento import Elemento

class Fila:
    def __init__(self):
        self.primeiro = None

    #fabrica de criar novos elementos:
    def criarNovoElemento(self, valorQualquer):
        e = Elemento(valorQualquer, None)
        return e
    
    def imprimeFila(self):
        aux = self.primeiro
        if(aux != None):
            while(aux != None):
                print(aux.valor)
                aux = aux.proximo
        else:
            print("--- Fila Vazia ---")

    def enfileirar(self, valorQualquer):
        aux = self.primeiro
        if(aux != None):
            #se nao for vazio JA TEM ELEMENTO
            while(aux.proximo != None):
                aux = aux.proximo
            #neste ponto o aux aponta para o ultimo elemento
            aux.proximo = self.criarNovoElemento(valorQualquer)     
        else:
            # NAO TEM ELEMENTO
            self.primeiro = self.criarNovoElemento(valorQualquer)

    def desenfileirar(self):
        aux = self.primeiro
        if(aux != None):
            #PEGAR O PONTEIRO PRIMEIRO e apontar para o SEGUNDO
            self.primeiro = self.primeiro.proximo
            #DEPOIS eu apago o aux, pois o aux estava apontando
            #para o primeiro elemento:
            return aux
        else:
            # NAO TEM ELEMENTO
            print("--- Fila Vazia ---")
    
    def verificaPrimeiro(self):
        if(self.primeiro != None):
            return self.primeiro
        else:
            # NAO TEM ELEMENTO
            print("--- Fila Vazia ---")
    
    def esvaziarFila(self):
        aux = self.primeiro
        if(aux != None):
            while(aux != None):
                elementoDesenfileirado = self.desenfileirar()
                print(elementoDesenfileirado.valor," == Desenfileirado com sucesso\n")
                aux = self.primeiro
        else:
            print("--- Fila Vazia ---")

##------------------------------------------------##
## MAIN ##

#Criando uma lista VAZIA
minhaFila = Fila()
minhaFila.enfileirar(91)
minhaFila.enfileirar(92)
minhaFila.enfileirar(93)
minhaFila.enfileirar(94)
minhaFila.enfileirar(95)

elementoDesenfileirado = minhaFila.desenfileirar()
print(elementoDesenfileirado)
del(elementoDesenfileirado)

minhaFila.imprimeFila()
print("----------------")

minhaFila.desenfileirar()
minhaFila.desenfileirar()

elementoQualquer = minhaFila.verificaPrimeiro()
print(f"O primeiro elemento e o: {elementoQualquer.valor}")

minhaFila.imprimeFila()
print("----------------")

minhaFila.esvaziarFila()

minhaFila.imprimeFila()
print("----------------")