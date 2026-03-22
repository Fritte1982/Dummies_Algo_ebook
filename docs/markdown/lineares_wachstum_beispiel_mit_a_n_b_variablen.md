Gern, ich erkläre dir das ganz einfach 😊

---

## 🔹 Was bedeutet **T(n) = a·n + b**?

Das ist eine typische Formel aus der **Algorithmus-Komplexität**.

👉 **T(n)** = Laufzeit (also wie lange ein Algorithmus braucht)
👉 **n** = Eingabegröße (z. B. Anzahl von Elementen)

---

## 🔹 Die Bestandteile

* **a · n**
  → der Teil, der **mit der Größe wächst**
  → je größer n, desto länger dauert es

* **b**
  → eine **konstante Zeit**, die immer gleich bleibt
  → z. B. Startaufwand

---

## 🔹 Warum nennt man das „linear“?

Weil die Laufzeit **proportional zu n wächst**:

👉 doppelt so viele Daten → etwa doppelt so lange Zeit

Das ist eine **lineare Beziehung**:

T(n)=a n + b

---

## 🔹 Einfaches Beispiel

Stell dir vor, du gehst eine Liste durch:

```python
for i in range(n):
    print(i)
```

* Du machst **n Schritte**
* Jeder Schritt dauert ungefähr gleich lang

👉 Ergebnis:

* Laufzeit ≈ **a·n + b**
* also **linear**

---

## 🔹 Was bedeuten a und b praktisch?

* **a** = wie „teuer“ ein Schritt ist
  (z. B. komplexe Berechnung vs. einfache Ausgabe)

* **b** = fixer Startaufwand
  (z. B. Variablen initialisieren)

---

## 🔹 In der Informatik oft vereinfacht

Man schreibt meist einfach:

👉 **O(n)**

Warum?

* **b** ist egal (konstant)
* auch **a** wird ignoriert

👉 wichtig ist nur: **es wächst linear**

---

## 🧠 Kurz gesagt:

* **T(n) = a·n + b** beschreibt eine lineare Laufzeit
* Laufzeit wächst **gleichmäßig mit n**
* In Big-O: **O(n)**

---

Wenn du willst, zeige ich dir als Nächstes den Unterschied zu **O(n²)** oder **O(log n)** – das ist der wichtigste Vergleich fürs Verständnis.
