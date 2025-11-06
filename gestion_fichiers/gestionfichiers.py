"""
Module pour gérer les opérations fichier
"""


class GestionFichiers:
    """Classe pour gérer les opérations fichier"""

    @staticmethod
    def charger_quiz_depuis_fichier(nom_fichier):
        """
        Charge un quiz depuis un fichier JSON externe

        Args:
            nom_fichier (str): Chemin du fichier JSON

        Returns:
            str: Contenu JSON du fichier ou None en cas d'erreur
        """
        try:
            with open(nom_fichier, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f" Erreur: Le fichier '{nom_fichier}' n'existe pas")
            print(f" Assurez-vous que le fichier est dans le même dossier que ce programme")
            return None
        except Exception as e:
            print(f" Erreur lors de la lecture du fichier: {e}")
            return None

    @staticmethod
    def sauvegarder_resultats(quiz_manager, fichier="resultats_quiz.txt"):
        """
        Sauvegarde les résultats dans un fichier texte

        Args:
            quiz_manager (QuizManager): Instance du quiz
            fichier (str): Nom du fichier de sauvegarde
        """
        try:
            score, total = quiz_manager.calculer_score()
            with open(fichier, 'a', encoding='utf-8') as f:
                f.write("\n" + "=" * 60 + "\n")
                f.write(f"Quiz: {quiz_manager.obtenir_titre()}\n")
                f.write(f"Score: {score}/{total}\n")
                f.write("=" * 60 + "\n")
            print(f"✓ Résultats sauvegardés dans '{fichier}'")
        except Exception as e:
            print(f" Impossible de sauvegarder les résultats: {e}")