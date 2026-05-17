"""Sentinelle : un mini-systeme de surveillance."""

def recevoir_message(texte, priorite="info"):
    """Recoit un message et le formate."""
    return f"[{priorite.upper()}] {texte}"

def alerter(texte): 
    """Envoie une alerte de priorite haute.""" 
    return

HISTORIQUE = []

def compter_messages():
    """Retourne le nombre de messages enregistrés."""
    return len(HISTORIQUE)

recevoir_message(texte, priorite="alerte")

if __name__ == "__main__":
    print(recevoir_message("Tout va bien", "info"))