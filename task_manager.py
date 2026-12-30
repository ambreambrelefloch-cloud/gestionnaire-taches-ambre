import json
from pathlib import Path


class TaskManager:
    """Gère les tâches et leur sauvegarde dans un fichier JSON."""

    def __init__(self, fichier="tasks.json"):
        self.fichier = Path(fichier)
        self.taches = self._charger()

    def _charger(self):
        if not self.fichier.exists():
            return []
        try:
            return json.loads(self.fichier.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []

    def _sauvegarder(self):
        self.fichier.write_text(
            json.dumps(self.taches, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

    def ajouter(self, titre):
        prochain_id = max((t["id"] for t in self.taches), default=0) + 1
        tache = {"id": prochain_id, "titre": titre, "terminee": False}
        self.taches.append(tache)
        self._sauvegarder()
        return tache

    def lister(self):
        return list(self.taches)

    def terminer(self, identifiant):
        for tache in self.taches:
            if tache["id"] == identifiant:
                tache["terminee"] = True
                self._sauvegarder()
                return True
        return False

    def supprimer(self, identifiant):
        for index, tache in enumerate(self.taches):
            if tache["id"] == identifiant:
                del self.taches[index]
                self._sauvegarder()
                return True
        return False
