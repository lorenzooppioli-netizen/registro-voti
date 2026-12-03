import pytest
from registro.voti import esito, media, voto_massimo, voto_minimo, voto_valido
def test_media_semplice():
    assert media([6, 7, 8]) == 7




def test_media_arrotondata():
    assert media([7, 8, 8]) == 7.67




def test_media_un_voto():
    assert media([9]) == 9




def test_media_lista_vuota():
    with pytest.raises(ValueError):
        media([])




# ---------- Studente A: voto_valido ----------


def test_voto_valido_dentro():
    assert voto_valido(7) is True




def test_voto_valido_estremi():
    assert voto_valido(1) is True
    assert voto_valido(10) is True




def test_voto_valido_fuori():
    assert voto_valido(0) is False
    assert voto_valido(11) is False

    def test_esito_promosso():
    assert esito([7, 8, 6]) == "Promosso"


def test_esito_esattamente_sei():
    assert esito([6, 6]) == "Promosso"


def test_esito_insufficiente():
    assert esito([4, 5, 6]) == "Insufficiente"


def test_esito_lista_vuota():
    with pytest.raises(ValueError):
        esito([])


def test_voto_massimo():
    assert voto_massimo([4, 9, 6]) == 9


def test_voto_massimo_un_voto():
    assert voto_massimo([5]) == 5


def test_voto_massimo_lista_vuota():
    with pytest.raises(ValueError):
        voto_massimo([])


def test_voto_minimo():
    assert voto_minimo([4, 9, 6]) == 4


def test_voto_minimo_voti_uguali():
    assert voto_minimo([7, 7, 7]) == 7


def test_voto_minimo_lista_vuota():
    with pytest.raises(ValueError):
        voto_minimo([])