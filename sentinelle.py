"""Sentinelle : un mini-systeme de surveillance."""

def recevoir_message(texte, priorite="info"):
    """Recoit un message et le formate."""
    return f"[{priorite.upper()}] {texte}"

if __name__ == "__main__":
    print(recevoir_message("Tout va bien", "info"))