
class Elemento:
  def __init__(self,valor,proximo):
    self.valor = valor
    self.proximo = proximo

e1= Elemento(91, None)
e2= Elemento(92, None)
e3= Elemento(93, None)
e4= Elemento(94, None)

e1.proximo = e2
e2.proximo = e3
e3.proximo = e4
primeiro = e1