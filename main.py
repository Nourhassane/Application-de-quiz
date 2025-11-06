"""
Point d'entrée principal de l'application Quiz
"""
from core import ModulePrincipal


def main():
    """Fonction principale du programme"""
    fichier_quiz = "questions_tchad_python.json"

    try:
        engine = ModulePrincipal(fichier_quiz)

        # Boucle pour permettre plusieurs tentatives
        while True:
            # Charger le quiz
            if not engine.charger_quiz():
                input("\nAppuyez sur Entrée pour quitter...")
                return

            # Exécuter le quiz
            if not engine.executer():
                return

            # Demander si on recommence
            if not engine.demander_recommencer():
                print("\n Merci d'avoir participé ! À bientôt !\n")
                return

    except KeyboardInterrupt:
        print("\n\n  Quiz interrompu par l'utilisateur")
    except Exception as e:
        print(f"\n Une erreur s'est produite: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()