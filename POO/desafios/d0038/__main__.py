from classes import *

def main():
    p1 = Produto('Lasanha',27)
    p2 = Produto('Coxinha',8.90)
    p3 = Produto('Mamão',12.45)

    # print(p1)
    # print(p2)
    # print(p3)

    c1 = Carrinho()
    c2 = Carrinho()

    c1 = c1+p1
    c1 = c1+p2
    c1 = c1+p3

    c2 = c2 +c1

    print(c1)
    print(c2)

if __name__ == '__main__':
    main()