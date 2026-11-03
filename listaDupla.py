from ElementoDuplo import ElementoDuplo

class ListaDupla:
def __init__(self):
self.primeiro = None

#def imprimeListaDuplaInversa(self):

def imprimeListaDupla(self):
aux = self.primeiro
if(aux != None):
while(aux != None):
print(aux.valor)
aux = aux.proximo
else:
print("--- Lista Vazia ---")

def adicionarElementoNoInicioDupla(self, numero):
aux = self.primeiro
if(aux != None):
e = ElementoDuplo(numero,None,None)
e.proximo = self.primeiro
self.primeiro = e
else:
e = ElementoDuplo(numero,None,None)
self.primeiro = e

def adicionarElementoAoFinalDupla(self, numero):
aux = self.primeiro
if(aux != None):
while(aux.proximo != None):
aux = aux.proximo
e = ElementoDuplo(numero,None,None)
aux.proximo = e
else:
e = ElementoDuplo(numero,None,None)
self.primeiro = e

def removerElementoNoInicioDupla(self):
aux = self.primeiro
if(aux != None):
self.primeiro = self.primeiro.proximo
del(aux)
else:
print("\nA lista já está vazia!")

def removerElementoDoFinalDupla(self):
aux = self.primeiro
if(aux != None):
if(aux.proximo == None):
del(aux)
self.primeiro = None
else:
while(aux.proximo.proximo != None):
aux = aux.proximo
del(aux.proximo)
aux.proximo = None
else:
print("\nA lista já está vazia!")

def removerQualquerElementoDupla(self, e):
aux = self.primeiro
ant = self.primeiro
controle = False
if(aux != None):
#se o e ta no inicio
if(aux.valor == e):
self.removerElementoNoInicio()
controle = True
else:
while(aux != None):
if(aux.valor != e):
ant = aux
aux = aux.proximo
else:
controle = True
if(aux.proximo == None):
self.removerElementoDoFinal()
else:
#ta em qualquer lugar
ant.proximo = aux.proximo
del(aux)
break
if(controle == False):
print("\nNão encontrou o elemento")
else:
print("\nA lista já está vazia!")

##------------------------------------------------##
## MAIN ##

minhaLista = ListaDupla()
minhaLista.adicionarElementoAoFinalDupla(91)
minhaLista.adicionarElementoAoFinalDupla(92)
minhaLista.adicionarElementoAoFinalDupla(93)
minhaLista.adicionarElementoAoFinalDupla(94)
minhaLista.adicionarElementoAoFinalDupla(95)
minhaLista.imprimeListaDupla()

minhaLista.removerQualquerElementoDupla(77)

print("----------------")
minhaLista.imprimeListaDupla()
