import tempfile
import unittest
from pathlib import Path

from task_manager import TaskManager


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.fichier = Path(self.temp.name) / "tasks.json"
        self.gestionnaire = TaskManager(self.fichier)

    def tearDown(self):
        self.temp.cleanup()

    def test_ajouter_et_lister(self):
        self.gestionnaire.ajouter("Réviser Python")
        self.assertEqual(len(self.gestionnaire.lister()), 1)
        self.assertEqual(self.gestionnaire.lister()[0]["titre"], "Réviser Python")

    def test_terminer(self):
        tache = self.gestionnaire.ajouter("Faire le TP")
        self.assertTrue(self.gestionnaire.terminer(tache["id"]))
        self.assertTrue(self.gestionnaire.lister()[0]["terminee"])

    def test_supprimer(self):
        tache = self.gestionnaire.ajouter("Supprimer cette tâche")
        self.assertTrue(self.gestionnaire.supprimer(tache["id"]))
        self.assertEqual(self.gestionnaire.lister(), [])

    def test_identifiant_inconnu(self):
        self.assertFalse(self.gestionnaire.terminer(999))
        self.assertFalse(self.gestionnaire.supprimer(999))


if __name__ == "__main__":
    unittest.main()
