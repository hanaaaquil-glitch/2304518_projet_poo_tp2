# Mes remises

## Choix du projet

J'ai choisi l'option B du TP2 de Programmation orientée objet 2. Je réaliserai individuellement une application de bureau en Python avec PySide6.

## Objectif

Mes remises aide les étudiants à suivre les travaux et les examens de leurs cours. L'application s'inspire de la section « Événements » d'Omnivox et fonctionne de façon autonome. Au démarrage, elle recharge les données locales et affiche les échéances par ordre de date pour aider l'étudiant à décider quoi faire en premier.

## Fonctionnalités prévues

- Consulter, ajouter, modifier et supprimer une échéance. Chaque échéance possède un identifiant unique, un titre, un cours, une date, un statut et un type (travail ou examen).
- Marquer une échéance comme terminée ou la remettre à faire.
- Trier les échéances par date croissante, puis par nom de cours sans distinction de casse lorsque les dates sont identiques.
- Filtrer les échéances à faire entre aujourd'hui et le dimanche de la semaine courante.
- Sauvegarder les échéances et l'historique dans un fichier JSON local après chaque changement validé, puis les recharger au démarrage.
- Afficher dans un diagramme en barres le nombre d'échéances à faire par cours, y compris celles en retard.
- Consulter l'historique du plus récent au plus ancien. Chaque entrée indique la date et l'heure, l'action et le titre de l'échéance au moment de l'opération.

## Règles de gestion

- Le titre et le nom du cours sont validés après avoir retiré les espaces au début et à la fin. Les champs vides sont refusés.
- La date doit être valide. Une date passée est acceptée pour conserver les échéances en retard.
- L'identifiant est attribué à la création et reste identique après une modification et un rechargement.
- Le statut est représenté par le booléen `terminee`. La valeur `False` correspond à « À faire » et la valeur `True` à « Terminée ».
- Le filtre hebdomadaire exclut les échéances terminées et les échéances antérieures à aujourd'hui. La liste complète permet de consulter les échéances en retard.
- Un ajout, une modification, une suppression ou un changement de statut enregistré ajoute une entrée à l'historique. Une validation refusée, une suppression annulée, une demande de statut identique ou une sauvegarde échouée laisse l'historique inchangé.
- L'historique conserve le titre sous forme de texte. Les entrées précédentes gardent donc leur titre, même lorsque l'échéance est renommée ou supprimée.

## Architecture prévue


- `Echeance` est une classe abstraite qui contient les données communes. Ses propriétés valident le titre, le cours et la date. L'identifiant est accessible en lecture seule.
- `Travail` et `Examen` héritent d'`Echeance` et implémentent chacun `type_libelle()`. Les deux types partagent les mêmes règles de validation, de tri et de suivi.
- `Agenda` gère les échéances et l'historique. Il applique les règles de modification et calcule les résultats de tri, de filtrage et de statistiques. Ses méthodes de consultation renvoient de nouvelles listes.
- `Operation` est une `dataclass` immuable qui conserve l'horodatage, l'action et le titre. `ActionOperation` est l'énumération des actions possibles.


- `ServiceAgenda` reçoit une implémentation de `StockageAgenda` dans son constructeur. Il charge l'agenda au démarrage et coordonne la sauvegarde après chaque modification validée.
- `StockageAgenda`  définit les méthodes `charger()` et `sauvegarder()`. `StockageJson` implémente ce protocole pour lire et écrire les échéances et l'historique dans le même fichier.
- Lorsque le fichier est absent, l'application démarre avec un agenda vide. Si le chargement échoue, l'interface affiche une erreur. Les modifications sont désactivées pour préserver le fichier existant.
- Pour enregistrer une opération, le service prépare un état de l'agenda qui contient à la fois la modification et son entrée d'historique. `StockageJson` écrit cet état dans un fichier temporaire, puis remplace le fichier de données une fois l'écriture terminée. Le service adopte le nouvel état après la réussite de la sauvegarde. Si l'enregistrement échoue, l'interface signale l'erreur et l'agenda conserve son dernier état valide.
### Diagramme 
```plantuml 
@startuml
skinparam classAttributeIconSize 0
title Mes remises | Diagramme de classes

class ServiceAgenda {
    - stockage : StockageAgenda
    + __init__(stockage : StockageAgenda) : None
}

interface StockageAgenda  {
    + charger() : Agenda
    + sauvegarder(agenda : Agenda) : None
}

class StockageJson {
    - chemin : Path
}

class EcheanceFabrique {
    + creer() : Echeance
}



class Agenda {
    - echeances : list[Echeance]
    - historique : list[Operation]
    + ajouter(echeance : Echeance) : None
    + supprimer(id : str) : None
}

abstract class Echeance {
    + id : str
    + titre : str
    + cours : str
    + date : date
    - terminee : bool
    + {abstract} type_libelle() : str
}

class Travail {
    + type_libelle() : str
}

class Examen {
    + type_libelle() : str
}

class Operation  {
    + horodatage : datetime
    + action : ActionOperation
    + titre_echeance : str
}

enum ActionOperation {
    AJOUT
    MODIFICATION
    SUPPRESSION
    TERMINEE
    REMISE_A_FAIRE
}



ServiceAgenda --> StockageAgenda : reçoit
StockageAgenda <|.. StockageJson
ServiceAgenda ..> EcheanceFabrique : utilise
ServiceAgenda --> Agenda
EcheanceFabrique ..> Echeance : crée
Agenda *--  Echeance
Agenda  *--  Operation
Echeance <|-- Travail
Echeance <|-- Examen
Operation --> ActionOperation
@enduml
```

### Diagramme de classes

![Diagramme de classes](images/Diag4.png)

### Maquettes de l’interface

#### Fenêtre principale

![Fenêtre principale](images/interface.png)

#### Formulaire d’ajout et de modification

![Formulaire d’ajout et de modification](images/formulaire.png)

#### Statistiques

![Statistiques des échéances par cours](images/stat.png)

#### Historique

![Historique des opérations](images/historique.png)_
    