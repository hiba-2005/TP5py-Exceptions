# 🧩 TP5 : Exceptions  
_Cours : Programmation orientée objet – Python_

---

## 🎯 Objectifs pédagogiques

- Comprendre la **gestion des erreurs** en Python (`try / except / finally`).
- Définir et utiliser des **exceptions personnalisées** adaptées à un domaine métier.
- Séparer le **flux nominal** (cas qui se passent bien) des **erreurs métier**.
- Introduire des pratiques de **validation** et de **journalisation** (logs).

---

## 🧪 Exercice 1 – Compte bancaire et solde insuffisant

### Objectif

Créer une exception personnalisée pour signaler un solde insuffisant.

Distinguer une erreur métier (solde insuffisant) d’une simple erreur de valeur (montant ≤ 0).

## 🔍 Éléments principaux

### 🛑 class SoldeInsuffisantException(Exception)
- Hérite de `Exception`.
- Utilisée pour signaler une tentative de retrait avec un montant **supérieur au solde disponible**.

---

### 🏦 class CompteBancaire
#### 🔧 Attributs
- `nom: str` — nom du titulaire du compte  
- `solde: float` — solde courant du compte  

#### 📌 Méthodes
- **deposer(montant)**  
  - Vérifie que `montant > 0`  
  - Sinon lève `ValueError`  
  - Ajoute le montant au solde  

- **retirer(montant)**  
  - Vérifie que `montant > 0`  
  - Si `montant > solde` → lève `SoldeInsuffisantException`  
  - Sinon, soustrait le montant du solde  

- **afficher()**  
  - Affiche le nom du titulaire et le solde  
  - (Fonction utilitaire pour visualiser l’état du compte)


### Résultat visuel
<div align="center"> <img src="image/Exercice1.jpg" alt="Résultat Exercice 1" width="1000"/> <p><em>Figure 1</em></p> </div>
---



## 🎟️ Exercice 2 – Système de réservation d’événement

### 🎯 Objectif
- Concevoir une hiérarchie d’exceptions métier pour gérer les erreurs de réservation.
- Rendre les règles métiers claires grâce à des exceptions dédiées.

---

## ⚠️ Exceptions

### 🧱 `ReservationException(Exception)`
- Exception de base pour toutes les erreurs liées aux réservations.

### 🔸 Exceptions filles
#### `CapaciteDepasseeException(ReservationException)`
→ levée lorsque :  
`places_reservees + nb_places > capacite`.

#### `NombreInvalideException(ReservationException)`
→ levée lorsque :  
`nb_places ≤ 0` ou valeur non valide.

#### `NomClientInvalideException(ReservationException)`
→ levée lorsque :  
le nom du client est vide ou composé uniquement d’espaces.

---


### **Evenement**
#### 📌 Attributs
- `nom: str`
- `capacite: int`
- `places_reservees: int` (initialisé à **0**)

#### 📌 Méthodes

### **reserver(nom_client, nb_places)**  
- Vérifie que le nom du client est valide.  
- Vérifie que le nombre de places demandé est > 0.  
- Vérifie que la capacité maximale n’est pas dépassée.  
- Met à jour `places_reservees` si la réservation est valide.

---

### **afficher()**
Affiche l’état de l’événement sous la forme :  
`nom – places_reservees / capacite`.

### Résultat visuel
<div align="center"> <img src="image/Exercice2.jpg" alt="Résultat Exercice 2" width="1000"/> <p><em>Figure 2</em></p> </div>

## 📁 Exercice 3 – Import CSV sécurisé

### 🎯 Objectif
- Manipuler un fichier CSV de manière robuste.  
- Utiliser des exceptions personnalisées pour chaque type de problème :  
  - fichier absent,  
  - ligne mal formatée,  
  - prix invalide ou négatif.

---

## ⚠️ Hiérarchie d’exceptions

### 🧱 `CsvException(Exception)`
Exception de base pour toutes les erreurs liées à l'import CSV.

### 🔸 Exceptions filles

#### `FichierIntrouvableException(CsvException)`
→ levée lorsque le fichier indiqué n’existe pas.

#### `LigneInvalideException(CsvException)`
→ levée lorsque :
- le nombre de colonnes ≠ 3,  
- ou `id` / `nom` manquant.

#### `PrixNegatifException(CsvException)`
→ levée lorsque :
- le prix n’est pas un nombre,
- ou le prix ≤ 0.


---

## 📌 Règles de validation

- vérifier que le fichier existe ;  
- ignorer les lignes vides ;  
- exiger **exactement 3 colonnes** :  
  `id ; nom ; prix`  
- valider le prix :
  - convertible en `float`,
  - strictement supérieur à 0 ;  
- lever l’exception métier appropriée en cas d’erreur.

### Résultat visuel
<div align="center"> <img src="image/Exercice3.jpg" alt="Résultat Exercice 3" width="1000"/> <p><em>Figure 3</em></p> </div>

### 🔍 Compétences validées avec ce TP

Création et utilisation d’exceptions personnalisées.

Conception de hiérarchies d’exceptions par domaine métier.

Utilisation de try / except / finally pour protéger le code.

Validation des entrées utilisateur / fichiers.

Séparation logique métier vs affichage / interface.
