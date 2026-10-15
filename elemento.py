class Elemento:
  def__init__(self,valor,proximo):
    self.valor = valor
    self.proximo = proximo

e1= Elemeto(91, None)
e2= Elemeto(92, None)
e3= Elemeto(93, None)
e4= Elemeto(94, None)

e1.proximo = e2
e2.proximo = e3
e3.proximo = e4
primeiro = e1