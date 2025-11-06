"""
Module pour gérer l'affichage et l'interface utilisateur
"""


class InterfaceUtilisateur:
    """Classe pour gérer l'affichage et l'interface utilisateur"""

    @staticmethod
    def afficher_titre(titre):
        """Affiche le titre du quiz"""
        print("\n" + "=" * 60)
        print(f"  {titre}")
        print("=" * 60 + "\n")

    @staticmethod
    def afficher_question(question, numero, total):
        """
        Affiche une question avec ses options

        Args:
            question (dict): Dictionnaire contenant la question
            numero (int): Numéro de la question
            total (int): Nombre total de questions
        """
        print(f"\n Question {numero}/{total}")
        print(f"{question['question']}\n")

        for i, option in enumerate(question['options']):
            print(f"  {i}. {option}")

    @staticmethod
    def afficher_correction(quiz_manager):
        """
        Affiche la correction détaillée avec les bonnes réponses

        Args:
            quiz_manager (QuizManager): Instance du quiz
        """
        print("\n" + "=" * 60)
        print("  📊 CORRECTION DÉTAILLÉE")
        print("=" * 60)

        for i, question in enumerate(quiz_manager.obtenir_questions(), 1):
            reponse_user = quiz_manager.obtenir_reponse_utilisateur(question['id'])
            reponse_correcte = question['reponse_correcte']
            est_correct = reponse_user == reponse_correcte

            print(f"\n{'✅' if est_correct else '❌'} Question {i}: {question['question']}")
            print(f"   Votre réponse: {question['options'][reponse_user]}")

            if not est_correct:
                print(f"   Bonne réponse: {question['options'][reponse_correcte]}")

    @staticmethod
    def afficher_score_final(score, total):
        """
        Affiche le score final avec un message personnalisé

        Args:
            score (int): Score obtenu
            total (int): Nombre total de questions
        """
        pourcentage = (score / total) * 100

        print("\n" + "=" * 60)
        print("  🎯 RÉSULTAT FINAL")
        print("=" * 60)
        print(f"\n  Score: {score}/{total} ({pourcentage:.1f}%)")

        # Message personnalisé selon le score
        if pourcentage == 100:
            message = " PARFAIT ! Vous maîtrisez le sujet !"
        elif pourcentage >= 80:
            message = " EXCELLENT ! Très bonne performance !"
        elif pourcentage >= 60:
            message = " BIEN ! Bon travail !"
        elif pourcentage >= 40:
            message = " MOYEN. Continuez à apprendre !"
        else:
            message = " INSUFFISANT. Il faut revoir le cours !"

        print(f"\n  {message}\n")

    @staticmethod
    def obtenir_reponse_utilisateur(nb_options):
        """
        Demande et valide la réponse de l'utilisateur

        Args:
            nb_options (int): Nombre d'options disponibles

        Returns:
            int: Index de la réponse choisie
        """
        while True:
            try:
                reponse = input(f"\nVotre réponse (0-{nb_options - 1}): ")
                reponse_int = int(reponse)

                if 0 <= reponse_int < nb_options:
                    return reponse_int
                else:
                    print(f" Erreur: Veuillez entrer un nombre entre 0 et {nb_options - 1}")
            except ValueError:
                print(" Erreur: Veuillez entrer un nombre valide")