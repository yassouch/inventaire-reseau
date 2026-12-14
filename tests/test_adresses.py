from adresses import est_privee
from inventaire.adresses import est_ip_valide


def test_ip_valide():
    assert est_ip_valide("192.168.1.1") is True


def test_ip_invalide():
    assert est_ip_valide("172.16.0.300") is False

def test_ip_privee():
    assert est_privee("10.0.0.254") is True
    assert est_privee("8.8.8.8") is False