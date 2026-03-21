Guter Hinweis 👍 — du hast recht: Wenn man will, dass Formeln **sauber gerendert werden**, nutzt man meist `$$ ... $$` (oder `\[ ... \]`).

Ich habe es vorher eher „inline“ geschrieben, aber hier ist die **korrekte und saubere Version** deiner Übersicht mit LaTeX-Notation:

---

# 🧠 Strich-Notation (sauber mit LaTeX)

## 🔹 Bedeutung

* $$x$$ → alter Wert (vor der Iteration)
* $$x'$$ → neuer Wert (nach der Iteration)
* $$x''$$ → Wert nach zwei Iterationen

---

## 🔁 Allgemein

$$
x ;\rightarrow; x' ;\rightarrow; x'' ;\rightarrow; \dots
$$

---

## 💻 Beispiel aus deinem Code

```python
x = x // 2
```

entspricht:

$$
x' = \frac{x}{2}
$$

und nochmal angewendet:

$$
x'' = \frac{x'}{2} = \frac{x}{4}
$$

---

## 📊 Beispiel (ungerader Fall)

$$
p' = p + y
$$

$$
x' = \frac{x - 1}{2}
$$

$$
y' = 2y
$$

---

## 🎯 Zweck

Man kann damit sauber zeigen:

$$
p' + x' \cdot y' = p + x \cdot y
$$

👉 also: **die Schleifeninvariante bleibt erhalten**

---

## 🧩 Merksatz

> $$x'$$ bedeutet **„Wert nach einem Schritt“**, nicht Ableitung.

---

## ⚠️ Klausurrealität

* In **handschriftlichen Klausuren** schreibt man einfach:
  👉 ( x' ), ( x'' ) (ohne $$)
* In **digitalen Notizen / Markdown**:
  👉 $$ ... $$ ist ideal

---

Wenn du willst, kann ich dir deine komplette **Klausur-Lösung nochmal perfekt in LaTeX-Form** aufschreiben, so dass du sie 1:1 lernen kannst 👍
