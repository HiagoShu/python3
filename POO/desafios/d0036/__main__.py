from classes import *

def main():
    # p1 = PIX()
    # # p1.valor = 2838383800
    # # print(p1.fvalor)
    # # p1.pagar(800)
    finalizar_compra(PIX(),2500)
    finalizar_compra(CartaoCredito(),890.89)
    
if __name__ == '__main__':
    main()