Hier ist der Überblick nochmal — jetzt **inklusive Erklärung von ( g(n) )** (das ist der Schlüssel zum Verständnis):

---

# 📊 Grundidee

In der Asymptotische Analyse beschreibst du, wie sich die Laufzeit ( T(n) ) verhält, wenn die Eingabegröße ( n ) wächst.

👉 Dabei vergleichst du **zwei Funktionen**:

* ( T(n) ): echte Laufzeit des Algorithmus
* ( g(n) ): **Vergleichsfunktion (Referenzwachstum)**

---

# 🔍 Was ist ( g(n) )?

👉 ( g(n) ) ist eine **vereinfachte Funktion**, die das Wachstum beschreibt, z. B.:

* $( g(n) = n )$
* $( g(n) = n^2 )$
* $( g(n) = n \log n )$

💡 Idee:
Du ersetzt die komplizierte Laufzeit durch etwas Einfaches.

**Beispiel:**

```
T(n) = 3n² + 5n + 2
```

👉 Hier wählst du:

```
g(n) = n²
```

weil:

* der Term $( n^2 )$ dominiert
* Konstanten und kleinere Terme ignoriert werden

---

# 🔠 Die wichtigsten Notationen

## 1. **Big-O (O-Notation)** → *Obergrenze / Worst Case*

👉 ( T(n) ) wächst **höchstens so schnell wie ( g(n) )**

$T(n) \in O(g(n))$

**Bedeutung:**

* Es existiert eine Konstante ( c ), sodass:
  $$[
  T(n) \le c \cdot g(n)
  ]$$
* Für große ( n ) ist ( T(n) ) nicht schlimmer als ( g(n) )

---

## 2. **Big-Omega (Ω-Notation)** → *Untergrenze / Best Case*

👉 ( T(n) ) wächst **mindestens so schnell wie ( g(n) )**

$T(n) \in \Omega(g(n))$

**Bedeutung:**

* Es gilt:
 $$ [
  T(n) \ge c \cdot g(n)
  ]$$

---

## 3. **Big-Theta (Θ-Notation)** → *exakte Schranke*

👉 ( T(n) ) wächst **genau wie ( g(n) )**

$T(n) \in \Theta(g(n))$

**Bedeutung:**

* Es gilt:
  $$[
  c_1 \cdot g(n) \le T(n) \le c_2 \cdot g(n)
  ]$$

👉 Also:

* oben und unten begrenzt → „perfekte Beschreibung“

---

## 4. **klein-o (o-Notation)** → *strikte Obergrenze*

$T(n) \in o(g(n))$

**Bedeutung:**

* ( T(n) ) wächst **langsamer als ( g(n) )**

👉 Formal:
$[
\lim_{n \to \infty} \frac{T(n)}{g(n)} = 0
]$

---

## 5. **klein-omega (ω-Notation)** → *strikte Untergrenze*

$T(n) \in \omega(g(n))$

**Bedeutung:**

* ( T(n) ) wächst **schneller als ( g(n) )**

---

# 📌 Zusammenhang mit „Best / Worst Case“

| Fall                    | Bedeutung              | typische Notation |
| ----------------------- | ---------------------- | ----------------- |
| 🔴 Schlechtester Fall   | maximale Laufzeit      | **Big-O**         |
| 🟢 Bester Fall          | minimale Laufzeit      | **Big-Omega**     |
| 🔵 Durchschnitt / exakt | realistisches Wachstum | **Big-Theta**     |

---

# 🧠 Intuition (mit ( g(n) ))

Stell dir vor:

* ( T(n) ) = echte Kurve
* ( g(n) ) = Vergleichskurve

Dann:

* **O(g(n))** → ( T(n) ) liegt *unter* einer skalierten Version von ( g(n) )
* **Ω(g(n))** → ( T(n) ) liegt *über* ( g(n) )
* **Θ(g(n))** → ( T(n) ) liegt *zwischen zwei Versionen von ( g(n) )*

---

# 🔍 Komplettes Beispiel

```
T(n) = 3n² + 5n + 2
g(n) = n²
```

Dann gilt:

* $( T(n) \in O(n^2) )$
* $( T(n) \in \Omega(n^2) )$
* $( T(n) \in \Theta(n^2) )$

👉 weil:

* $( n^2 )$ das Wachstum dominiert
* alles andere für große ( n ) unwichtig wird

---

Wenn du willst, kann ich dir als nächsten Schritt zeigen, **wie man ( g(n) ) systematisch auswählt** (das ist oft die eigentliche Prüfungsfrage).
