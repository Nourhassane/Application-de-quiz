"""
Module pour exécuter le quiz
"""
from ui.interfaceutilisateur import InterfaceUtilisateur
from gestion_fichiers.gestionfichiers import GestionFichiers
from .quiz_manager import QuizManager


class ModulePrincipal:
    """Classe pour exécuter le quiz"""

    def __init__(self, nom_fichier):
        """
        Initialise le moteur du quiz

        Args:
            nom_fichier (str): Chemin du fichier JSON
        """
        self.nom_fichier = nom_fichier
        self.quiz = None

    def charger_quiz(self):
        """
        Charge le quiz depuis le fichier

        Returns:
            bool: True si succès, False sinon
        """
        contenu_json = GestionFichiers.charger_quiz_depuis_fichier(self.nom_fichier)

        if not contenu_json:
            print(f"\n Impossible de charger le quiz.")
            print(f"💡 Vérifiez que le fichier '{self.nom_fichier}' existe dans le dossier actuel.")
            return False

        try:
            self.quiz = QuizManager(contenu_json)
            return True
        except Exception as e:
            print(f" Erreur lors de l'initialisation du quiz: {e}")
            return False

    def executer(self):
        """
        Exécute le quiz complet

        Returns:
            bool: True si succès, False sinon
        """
        if not self.quiz:
            return False

        # Affichage du titre
        InterfaceUtilisateur.afficher_titre(self.quiz.obtenir_titre())

        # Poser les questions
        self._poser_questions()

        # Calculer le score
        score, total = self.quiz.calculer_score()

        # Afficher le score final
        InterfaceUtilisateur.afficher_score_final(score, total)

        # Afficher la correction
        InterfaceUtilisateur.afficher_correction(self.quiz)

        # Sauvegarder les résultats
        GestionFichiers.sauvegarder_resultats(self.quiz)

        return True

    def _poser_questions(self):
        """Pose toutes les questions du quiz"""
        questions = self.quiz.obtenir_questions()

        for i, question in enumerate(questions, 1):
            InterfaceUtilisateur.afficher_question(question, i, len(questions))
            reponse = InterfaceUtilisateur.obtenir_reponse_utilisateur(len(question['options']))
            self.quiz.enregistrer_reponse(question['id'], reponse)
            print(f"✓ Réponse enregistrée: {question['options'][reponse]}")

    def demander_recommencer(self):
        """
        Demande si l'utilisateur veut recommencer

        Returns:
            bool: True si recommencer, False sinon
        """
        print("\n" + "=" * 60)
        rejouer = input("Voulez-vous recommencer le quiz ? (o/n): ")
        return rejouer.lower() == 'o'
