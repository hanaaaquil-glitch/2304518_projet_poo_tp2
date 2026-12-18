# Mes remises

 option B. Projet individuel réalisé en Python avec PySide6.

## Objectif

Mes remises permet de suivre les travaux et les examens à faire.

## Installation et lancement

Dans le terminal, à la racine du projet, exécuter :

```powershell
uv sync
uv run python main.py
```


## Utilisation

- Ajouter, modifier ou supprimer un travail ou un examen.
- Marquer une échéance comme terminée ou la remettre à faire.
- Consulter les échéances triées par date, puis par nom de cours.
- Cocher **À faire cette semaine** pour voir les échéances à faire d’aujourd’hui à dimanche inclus.
- Ouvrir **Statistiques** pour voir le nombre d’échéances à faire par cours, y compris celles en retard.
- Ouvrir **Historique** pour voir les actions de la plus récente à la plus ancienne.

Les données sont sauvegardées dans `mes_remises.json` après chaque changement et rechargées au démarrage.

## Architecture

- `Echeance` contient les données communes à `Travail` et à `Examen`. 
- `FabriqueEcheance` crée les objets du bon type.
- `Agenda` gère les échéances, le tri, le filtre, les statistiques et l’historique.
- `ServiceAgenda` reçoit les actions de la fenêtre et demande à `StockageJson` d’enregistrer les changements. 
- Il conserve l’ancien agenda si la sauvegarde échoue.
- `FenetreAgenda` affiche les données. 
- `DialogueEcheance` sert à saisir ou à modifier une échéance.
### Diagramme 
```plantuml 
@startuml
skinparam classAttributeIconSize 0
title Mes remises 

class FenetreAgenda

class ServiceAgenda {
  - _agenda : Agenda
  - _stockage : StockageAgenda
  + ajouter(type_echeance : str, titre : str, cours : str, jour : date) : str
  + lister_semaine() : list[Echeance]
}

interface StockageAgenda {
  + charger() : Agenda
  + sauvegarder(agenda : Agenda) : None
}

class StockageJson {
  + chemin : Path
}

class FabriqueEcheance {
  + {static} creer(...) : Echeance
}

class Agenda {
  - _echeances : list[Echeance]
  - _historique : list[Operation]
  + ajouter(echeance : Echeance) : None
  + supprimer(id_echeance : str) : None
  + lister_semaine(aujourd_hui : date, dimanche : date) : list[Echeance]
  + compter_a_faire_par_cours() : dict[str, int]
}

class Travail

abstract class Echeance {
  + id : str
  + titre : str
  + cours : str
  + date : date
  + terminee : bool
  + {abstract} type_libelle() : str
}

class Examen

class Operation <<dataclass immuable>> {
  + horodatage : datetime
  + action : Action
  + titre_echeance : str
}

enum Action {
  AJOUT
  MODIFICATION
  SUPPRESSION
  TERMINEE
  REMISE_A_FAIRE
}

FenetreAgenda --> ServiceAgenda
ServiceAgenda --> Agenda
ServiceAgenda --> StockageAgenda
ServiceAgenda ..> FabriqueEcheance
StockageJson ..|> StockageAgenda
StockageJson ..> FabriqueEcheance
FabriqueEcheance ..> Echeance
Agenda "1" *-- "0..*" Echeance
Agenda "1" *-- "0..*" Operation
Travail --|> Echeance
Examen --|> Echeance
Operation --> Action
@enduml


```

### Diagramme de classes

![Diagramme de classes](images/Diagram.png)

### Maquettes de l’interface

#### Fenêtre principale

![Fenêtre principale](images/interface2.png)

#### Formulaire d’ajout et de modification

![Formulaire d’ajout et de modification](images/formulaire2.png)

#### Statistiques

![Statistiques des échéances par cours](images/stat2.png)

#### Historique

![Historique des opérations](images/historique2.png)_

 ## Tests 
Pour lancer les test 
```powershell
uv run python -m pytest -v
```