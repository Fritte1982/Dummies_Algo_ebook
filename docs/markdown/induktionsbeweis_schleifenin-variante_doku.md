Hier ist eine **verständliche Anfänger-Dokumentation** zu *Induktionsbeweis* und *Schleifeninvariante* anhand deiner „ägyptischen Multiplikation“ 👇

---

# 🧠 Einführung: Was passiert in deinem Code?

Deine Funktion:

```python
def riddle(n, m):
    x = n
    y = m
    p = 0
    while x >= 1:
        if x % 2 == 0:
            x = x // 2
        else:
            p = p + y
            x = (x - 1) / 2
        y = 2 * y
    return p
```

👉 Ziel: Diese Funktion berechnet **n · m** (Multiplikation), aber auf eine ungewöhnliche Weise.

Diese Methode nennt man **ägyptische Multiplikation**:

* Halbieren von `x`
* Verdoppeln von `y`
* Addieren nur bei ungeradem `x`

---

# 🔁 Schleifeninvariante (Loop Invariant)

## 💡 Idee

Eine **Schleifeninvariante** ist eine Aussage, die:

* **vor der Schleife gilt**
* **in jeder Iteration erhalten bleibt**
* **nach der Schleife hilft, das Ergebnis zu verstehen**

---

## ✅ Invariante für dein Programm

Die zentrale Invariante ist:

> **p + x · y = n · m**

---

## 🔍 Warum ist das sinnvoll?

* `p` sammelt Teile des Ergebnisses
* `x * y` ist das, was noch „übrig“ ist
* Zusammen bleibt immer das ursprüngliche Produkt `n * m`

---

## 🧪 Schritt-für-Schritt Beispiel

Nehmen wir: `n = 5`, `m = 3`

| x | y  | p  | Erklärung         |
| - | -- | -- | ----------------- |
| 5 | 3  | 0  | Start             |
| 2 | 6  | 3  | ungerade → p += y |
| 1 | 12 | 3  | gerade            |
| 0 | 24 | 15 | ungerade → p += y |

👉 Ergebnis: `p = 15 = 5 * 3`

---

## 🔁 Warum bleibt die Invariante erhalten?

Wir prüfen beide Fälle:

### Fall 1: x ist gerade

```python
x = x // 2
y = 2 * y
```

Dann gilt:

$[
x_{neu} \cdot y_{neu} = \frac{x}{2} \cdot (2y) = x \cdot y
]$

👉 **Summe bleibt gleich**

---

### Fall 2: x ist ungerade

```python
p = p + y
x = (x - 1) / 2
y = 2 * y
```

Dann:

$[
p_{neu} + x_{neu} \cdot y_{neu}
= (p + y) + \frac{x-1}{2} \cdot (2y)
= p + y + (x-1)y
= p + xy
]$

👉 **Auch hier bleibt alles gleich**

---

# 📐 Induktionsbeweis (einfach erklärt)

## 💡 Idee

Ein **Induktionsbeweis** zeigt, dass etwas **für alle Fälle gilt**.

Er besteht aus:

1. **Induktionsanfang** (Start stimmt)
2. **Induktionsschritt** (wenn es jetzt stimmt → dann auch im nächsten Schritt)

---

## 🧩 Anwendung auf die Schleifeninvariante

### 1. Induktionsanfang

Am Anfang:

* `x = n`
* `y = m`
* `p = 0`

👉

$[
p + x \cdot y = 0 + n \cdot m = n \cdot m
]$

✔️ stimmt

---

### 2. Induktionsschritt

Annahme:

> Die Invariante gilt vor einer Iteration

Zeige:

> Sie gilt auch nach der Iteration

👉 Das haben wir oben schon für beide Fälle gezeigt
(gerade & ungerade)

✔️ also bleibt sie immer erhalten

---

### 3. Ende der Schleife

Die Schleife endet bei:

```python
x = 0
```

Dann:

$[
p + 0 \cdot y = n \cdot m
]$

👉

$[
p = n \cdot m
]$

✔️ Genau das liefert die Funktion zurück

---

# 🎯 Fazit

* Die Funktion implementiert Multiplikation clever über Halbieren & Verdoppeln
* Die **Schleifeninvariante** zeigt:
  👉 Warum das Ergebnis korrekt ist
* Der **Induktionsbeweis** zeigt:
  👉 Dass diese Invariante immer gilt

---

# 🧩 Kurz-Merksatz

* **Schleifeninvariante** = „Was bleibt immer wahr?“
* **Induktion** = „Warum bleibt es immer wahr?“

---

Wenn du willst, kann ich dir das auch noch:

* grafisch visualisieren 📊
* oder in einer Klausur-Lösung formulieren ✍️
