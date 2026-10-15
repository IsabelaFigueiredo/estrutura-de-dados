from elemento import Elemento

class Lista:
  def__init__(self):
    self.primeiro=None
 
  def imprimelistra(self):
 
    aux=self.primeiro

  if (aux!=None):
    while(aux!= None):

      print(aux.valor)
      aux=aux.proximo
  else:


  def addElementoNoInicio(self,numero):

    aux=self.primeiro

    if (aux!=None):
      
      e = Elemento(numero, None)
      e.proximo= self.primeiro
      self.primeiro=e

    else:
      e= Elemento (numero, None)
      slef.primeiro=e

  def addElementoNoFinal(self, numero):
    aux= self.proximo
    if(aux!= NONE):
      while(aux!= None):

        print(aux.valor)
        aux=aux.proximo
      e = elemento(numero, None)
      aux.proximo= e

    else:
      e= Elemento(numero,None)
      self.primeiro=e 

  def removerElementoNoInicio(self):
    aux=self.primeiro
    if(aux!=None):
      self.primeiro = self.primeiro.proximo
      del(aux)
    else:
      print("\nA lista já está vazia!")

  def removerElementoNoFinal(self):
    aux=self.primeiro
    if(aux!=None):
      if(aux.proximo == None):
        del(aux)
        self.primeiro= None
      else:
        while(aux.proximo.proximo != None):
          aux= aux.proximo
        del(aux.proximo)
        aux.proximo= None
    else:
      print("\nA lista ja esta vazia!")

  # def removerQualquerElemento(self):

## MAIN ##

  
