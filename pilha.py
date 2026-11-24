from elemento import Elemento

class Pilha:
    def __init__(self):
        self.primeiro = None

    #fabrica de criar novos elementos:
    def criarNovoElemento(self, valorQualquer):
        e = Elemento(valorQualquer, None)
        return e
    
    def imprimePilha(self):
        aux = self.primeiro
        if(aux != None):
            while(aux != None):
                print(aux.valor)
                aux = aux.proximo
        else:
            print("--- Pilha Vazia ---")
    
    def empilhar(self, valorQualquer):
        aux = self.primeiro
        if(aux != None):
            #CRIAR MAIS UM Elemento
            self.primeiro = self.criarNovoElemento(valorQualquer)
            #PEGAR ESSE NOVO Elemento e apontar para o primeiro antigo
            self.primeiro.proximo = aux
        else:
            # NAO TEM ELEMENTO
            self.primeiro = self.criarNovoElemento(valorQualquer)

    def desempilhar(self):
        aux = self.primeiro
        if(aux != None):
            #PEGAR O PONTEIRO PRIMEIRO e apontar para o SEGUNDO
            self.primeiro = self.primeiro.proximo
            #DEPOIS eu apago o aux, pois o aux estava apontando
            #para o primeiro elemento:
            copia = self.criarNovoElemento(aux.valor)
            del(aux)
            return copia
        else:
            # NAO TEM ELEMENTO
            print("--- Pilha Vazia ---")
    
    def verificaTopo(self):
        if(self.primeiro != None):
            return self.primeiro
        else:
            # NAO TEM ELEMENTO
            print("--- Pilha Vazia ---")
    
    def esvaziarPilha(self):
        aux = self.primeiro
        if(aux != None):
            while(aux != None):
                desempilhado = self.desempilhar()
                print(desempilhado.valor," == Desempilhado com sucesso\n")
                aux = self.primeiro
        else:
            print("--- Pilha Vazia ---")

##------------------------------------------------##
## MAIN ##

#Criando uma pilha VAZIA
minhaPilha = Pilha()
minhaPilha.empilhar(91)
minhaPilha.empilhar(92)
minhaPilha.empilhar(93)
minhaPilha.empilhar(94)
minhaPilha.empilhar(95)

minhaPilha.imprimePilha()
print("----------------")

minhaPilha.desempilhar()
minhaPilha.desempilhar()

elementoQualquer = minhaPilha.verificaTopo()
print(f"O topo e o: {elementoQualquer.valor}")

minhaPilha.imprimePilha()
print("----------------")

minhaPilha.esvaziarPilha()
minhaPilha.imprimePilha()
