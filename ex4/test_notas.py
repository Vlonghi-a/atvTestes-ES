from notas import calc_media

def test_ltseis():
    assert calc_media([1, 10])==5.5

def test_mtseis():
    assert calc_media([8, 10])==9

def test_seis():
    assert calc_media([4, 4, 10])==6

def test_limite():
    assert calc_media([0, 10])==5

def test_fora():
    assert calc_media([1, 12])=="Nota inválida"