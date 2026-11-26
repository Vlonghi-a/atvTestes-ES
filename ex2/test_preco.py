from preco import calcular_preco

def test_calc_desc():
    assert calcular_preco(100, 5)==95

def test_calc_nodesc():
    assert calcular_preco(100, 0)==100

def test_calc_cemzero():
    assert calcular_preco(0, 100)==0
