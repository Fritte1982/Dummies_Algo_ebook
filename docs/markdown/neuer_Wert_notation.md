Hier ist eine **kurze, klausurtaugliche Übersicht** zur Notation mit Strichen 👇

---

# 🧠 Übersicht: Strich-Notation (′)

## 🔹 Bedeutung

* ( x ) → **alter Wert** (vor der Iteration)
* ( x' ) → **neuer Wert** (nach der Iteration)

👉 gesprochen: „x Strich“

---

## 🔁 Allgemeines Schema

| Variable | Bedeutung             |
| -------- | --------------------- |
| ( x )    | Wert vor dem Schritt  |
| ( x' )   | Wert nach dem Schritt |

---

## 💻 Bezug zum Code

Code:

```python
x = x // 2
```

Mathematisch:
$[
x' = \frac{x}{2}
]$

---

## 📊 Beispiel aus deinem Algorithmus

### Fall: ( x ) ungerade

| Variable | vorher | nachher          |
| -------- | ------ | ---------------- |
| ( p )    | ( p )  | ( p' = p + y )   |
| ( x )    | ( x )  | ( x' = (x-1)/2 ) |
| ( y )    | ( y )  | ( y' = 2y )      |

---

## 🎯 Zweck der Notation

👉 Sauber unterscheiden zwischen:

* alten Werten
* neuen Werten

👉 notwendig für:

* Schleifeninvarianten
* Induktionsbeweise

---

## ❗ Wichtig

* ❌ kein Ableiten (nicht wie ( f'(x) ))
* ❌ nichts mit Funktionen/Objekten
* ✔️ nur „vorher vs. nachher“

---

## 🧩 Merksatz

> **Strich = „nach dem Schritt“**

---

Wenn du willst, kann ich dir noch eine **typische Klausurfalle** dazu zeigen – da verlieren viele unnötig Punkte 😄

---

Ja 👍 — das gibt es tatsächlich!

## ✅ Bedeutung von ( x'' )

* ( x ) → Wert **vor** der Iteration
* ( x' ) → Wert **nach 1 Schritt**
* ( x'' ) → Wert **nach 2 Schritten**

👉 also einfach: **noch ein Schritt weiter**

---

## 🔁 Beispiel (gedanklich)

Angenommen:

```python
x = x // 2
```

Dann:

* nach 1. Schritt:
  $[
  x' = x / 2
  ]$

* nach 2. Schritt:
  $[
  x'' = x' / 2 = x / 4
  ]$

---

## 🧠 Wann benutzt man das?

👉 Selten in normalen Klausuren!

Typisch nur wenn man:

* mehrere Schritte gleichzeitig betrachtet
* oder etwas über **mehrere Iterationen** zeigen will

---

## ❗ In deinem Fall (Schleifeninvariante)

Du brauchst **nur:**

* ( x ) (alt)
* ( x' ) (neu nach *einer* Iteration)

👉 weil man immer **nur einen Schleifendurchlauf** analysiert

---

## 🎯 Merksatz

> $( x' )$ = nach 1 Schritt
> $( x'' )$ = nach 2 Schritten
> $( x^{(k)} )$ = nach k Schritten

---

## ⚠️ Klausur-Tipp

Wenn du unsicher bist:
👉 **Bleib bei ( x ) und ( x' )**
Das reicht fast immer und ist Standard.

---

Wenn du willst, kann ich dir zeigen, wie man das Ganze auch mit **Index-Schreibweise ( x_k )** macht – das ist oft sogar klarer 👍
