"""
Module pour gérer la logique du quiz
"""
import json


class QuizManager:
    """Classe pour gérer le quiz"""

    def __init__(self, data_json):
        """
        Initialise le quiz avec les données JSON

        Args:
            data_json (str): Chaîne JSON contenant les questions

        Raises:
            json.JSONDecodeError: Si le JSON est invalide
        """
        try:
            self.data = json.loads(data_json)
            self.reponses_utilisateur = {}
            self.score = 0
        except json.JSONDecodeError as e:
            print(f" Erreur lors du chargement du JSON: {e}")
            raise

    def obtenir_questions(self):
        """Retourne la liste des questions"""
        return self.data.get('questions', [])

    def obtenir_titre(self):
        """Retourne le titre du quiz"""
        return self.data.get('titre', 'Quiz')

    def enregistrer_reponse(self, question_id, reponse_index):
        """Enregistre la réponse de l'utilisateur"""
        self.reponses_utilisateur[question_id] = reponse_index

    def calculer_score(self):
        """
        Calcule le score final

        Returns:
            tuple: (score, nombre_total_questions)
        """
        self.score = 0

        for question in self.obtenir_questions():
            reponse_user = self.reponses_utilisateur.get(question['id'])
            if reponse_user == question['reponse_correcte']:
                self.score += 1

        return self.score, len(self.obtenir_questions())

    def obtenir_reponse_utilisateur(self, question_id):
        """Retourne la réponse de l'utilisateur pour une question"""
        return self.reponses_utilisateur.get(question_id)