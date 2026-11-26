from idade import agecheck

def test_sete():
    assert agecheck(17)==False

def test_oito():
    assert agecheck(18)==True

def test_nove():
    assert agecheck(19)==True

def test_zero():
    assert agecheck(0)==False
    
def test_neg():
    assert agecheck(-1)==False  
