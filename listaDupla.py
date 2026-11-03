
from ElementoDuplo import ElementoDuplo


class ListaDupla:
    def __init__(self):
        self.primeiro = None

    # IMPRIMIR LISTA NORMAL
    def imprimeListaDupla(self):
        aux = self.primeiro

        if(aux != None):
            while(aux != None):
                print(aux.valor)
                aux = aux.proximo
        else:
            print("--- Lista Vazia ---")

    # IMPRIMIR LISTA INVERSA
    def imprimeListaDuplaInversa(self):
        aux = self.primeiro

        if(aux != None):
            # Percorre até o último elemento
            while(aux.proximo != None):
                aux = aux.proximo

            # Percorre de trás para frente
            while(aux != None):
                print(aux.valor)
                aux = aux.anterior
        else:
            print("--- Lista Vazia ---")

    # ADICIONAR NO INÍCIO
    def adicionarElementoNoInicioDupla(self, numero):
        aux = self.primeiro

        if(aux != None):
            e = ElementoDuplo(numero, None, None)
            e.proximo = self.primeiro
            self.primeiro.anterior = e
            self.primeiro = e
        else:
            e = ElementoDuplo(numero, None, None)
            self.primeiro = e

    # ADICIONAR NO FINAL
    def adicionarElementoAoFinalDupla(self, numero):
        aux = self.primeiro

        if(aux != None):
            while(aux.proximo != None):
                aux = aux.proximo

            e = ElementoDuplo(numero, None, None)
            aux.proximo = e
            e.anterior = aux
        else:
            e = ElementoDuplo(numero, None, None)
            self.primeiro = e

    # REMOVER DO INÍCIO
    def removerElementoNoInicioDupla(self):
        aux = self.primeiro

        if(aux != None):
            self.primeiro = self.primeiro.proximo

            if(self.primeiro != None):
                self.primeiro.anterior = None

            del(aux)
        else:
            print("\nA lista já está vazia!")

    # REMOVER DO FINAL
    def removerElementoDoFinalDupla(self):
        aux = self.primeiro

        if(aux != None):
            if(aux.proximo == None):
                self.primeiro = None
                del(aux)
            else:
                while(aux.proximo != None):
                    aux = aux.proximo

                aux.anterior.proximo = None
                aux.anterior = None
                del(aux)
        else:
            print("\nA lista já está vazia!")

    # REMOVER QUALQUER ELEMENTO
    def removerQualquerElementoDupla(self, e):
        aux = self.primeiro
        controle = False

        if(aux != None):
            while(aux != None):
                if(aux.valor == e):
                    controle = True

                    # Se for o primeiro elemento
                    if(aux == self.primeiro):
                        self.removerElementoNoInicioDupla()

                    # Se for o último elemento
                    elif(aux.proximo == None):
                        self.removerElementoDoFinalDupla()

                    # Se estiver no meio
                    else:
                        aux.anterior.proximo = aux.proximo
                        aux.proximo.anterior = aux.anterior
                        del(aux)

                    break
                else:
                    aux = aux.proximo

            if(controle == False):
                print("\nNão encontrou o elemento")
        else:
            print("\nA lista já está vazia!")


# -------------------------------------------- #
# MAIN
# -------------------------------------------- #

if __name__ == "__main__":
    minhaLista = ListaDupla()

    minhaLista.adicionarElementoAoFinalDupla(91)
    minhaLista.adicionarElementoAoFinalDupla(92)
    minhaLista.adicionarElementoAoFinalDupla(93)
    minhaLista.adicionarElementoAoFinalDupla(94)
    minhaLista.adicionarElementoAoFinalDupla(95)

    print("LISTA NORMAL:")
    minhaLista.imprimeListaDupla()

    print("----------------")

    print("LISTA INVERSA:")
    minhaLista.imprimeListaDuplaInversa()

    print("----------------")

    minhaLista.removerQualquerElementoDupla(77)

    print("LISTA APÓS A REMOÇÃO:")
    minhaLista.imprimeListaDupla()
