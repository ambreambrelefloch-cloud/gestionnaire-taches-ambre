# Gestionnaire de tâches

## Contexte du projet
Ce projet est un petit gestionnaire de tâches réalisé dans le cadre du TP sur Git et GitHub. Il permet de conserver une liste de tâches à effectuer depuis un terminal.

## Objectifs
- Ajouter des tâches.
- Afficher les tâches enregistrées.
- Marquer une tâche comme terminée.
- Supprimer une tâche.
- Sauvegarder automatiquement les données.

## Fonctionnalités réalisées
1. Ajout d'une tâche avec un identifiant automatique.
2. Affichage de toutes les tâches et de leur état.
3. Passage d'une tâche à l'état « terminée ».
4. Suppression d'une tâche.
5. Sauvegarde et rechargement des données dans `tasks.json`.
6. Tests automatiques des fonctions principales.

## Technologies utilisées
- Python 3
- Module standard `json` pour la sauvegarde
- Module standard `unittest` pour les tests
- Git et GitHub pour le suivi des versions

## Installation et lancement
Aucune bibliothèque externe n'est nécessaire.

```bash
python main.py
```

Le fichier `tasks.json` est créé automatiquement au premier enregistrement d'une tâche.

## Lancer les tests
```bash
python -m unittest -v
```

## Organisation des fichiers
- `main.py` : menu et interaction avec l'utilisateur.
- `task_manager.py` : logique de gestion et sauvegarde des tâches.
- `test_task_manager.py` : tests automatiques.
- `tasks.json` : données créées pendant l'utilisation (non fourni au départ).

## Suivi du développement
Le dépôt Git contient cinq commits correspondant aux étapes suivantes :
1. Création de la structure du projet et du README.
2. Ajout de la classe de gestion des tâches.
3. Ajout du menu interactif.
4. Ajout de la sauvegarde persistante en JSON.
5. Ajout des tests et vérifications.

## Persistance des données
Les tâches sont enregistrées automatiquement dans un fichier JSON local afin d'être retrouvées au prochain lancement.

## Auteur
Ambre Le Floc'h
