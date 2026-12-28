from exercice1_compte_bancaire import CompteBancaire as CompteEx1
from exercice2_client_composition import Client


def run_tests():
    c1 = CompteEx1("Ali", 1000)
    c1.deposer(200)
    c1.retirer(150)
    assert c1.solde == 1050

    cli = Client("Yassir")
    cli.compte.deposer(300)
    cli.compte.retirer(50)
    assert cli.compte.get_solde() == 250.0
    print("OK : TP 2 validé")


if __name__ == "__main__":
    run_tests()
