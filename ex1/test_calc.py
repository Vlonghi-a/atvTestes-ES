from calc import soma, subtrair, multiplicar

def test_soma():
    assert soma(2, 3) == 5
    
def test_soma_negativo():
    assert soma(-1, 1) == 0
    
def test_sub():
    assert subtrair(3, 2) == 1

def test_sub_negativo():
    assert subtrair(2, -1) == 3
    
def test_mult():
    assert multiplicar(1, 2) == 2

def test_mult_negativo():
    assert multiplicar(2, -1) == -2

def test_mult_zero():
    assert multiplicar(2, 0) == 0
