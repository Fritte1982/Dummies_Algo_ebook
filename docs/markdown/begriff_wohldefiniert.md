Der Begriff **„wohldefiniert“** (engl. *well-defined*) ist ein grundlegendes Konzept in der Informatik, besonders in der **Algorithmik**.

---

## 🧠 Bedeutung

Ein Algorithmus oder eine Funktion ist **wohldefiniert**, wenn:

👉 **Für jede erlaubte Eingabe eindeutig festgelegt ist, was passiert.**

Das heißt konkret:

* Es gibt **keine Mehrdeutigkeiten**
* Jeder Schritt ist **klar beschrieben**
* Das Ergebnis ist **eindeutig bestimmt**

---

## 📌 Einfaches Beispiel

### ❌ Nicht wohldefiniert:

> „Wähle eine große Zahl und teile sie durch etwas.“

Probleme:

* Was ist „groß“?
* Wodurch wird geteilt?

👉 Ergebnis: unklar → **nicht wohldefiniert**

---

### ✅ Wohldefiniert:

> „Für eine Zahl (x), berechne (f(x) = x^2 + 1)“

Hier ist klar:

* Eingabe: jede Zahl (x)
* Ausgabe: genau ein Ergebnis

👉 **wohldefiniert**

---

## 💻 In der Algorithmik

Ein Algorithmus ist wohldefiniert, wenn:

1. **Eingaben klar definiert sind**
2. **Jeder Schritt eindeutig ist**
3. **Kein Interpretationsspielraum existiert**

---

## ⚠️ Typische Fehler

Ein Algorithmus ist **nicht wohldefiniert**, wenn:

* Bedingungen fehlen
* Schritte unklar formuliert sind
* mehrere mögliche Ergebnisse existieren

---

## 🎯 Warum das wichtig ist

Ohne Wohldefiniertheit:

* Programme verhalten sich **unvorhersehbar**
* Ergebnisse sind **nicht reproduzierbar**
* Korrektheit kann nicht geprüft werden

---

## 💡 Merksatz

👉 *„Wohldefiniert = keine Fragen mehr offen.“*

---

Wenn du willst, kann ich dir das auch mit einem **konkreten Python-Beispiel (gut vs. schlecht definiert)** zeigen 👍
