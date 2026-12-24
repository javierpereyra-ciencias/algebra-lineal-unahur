# Matemática II · Primer parcial · 2.º cuatrimestre 2023

[← Volver al índice](../../README.md) · [Descargar en PDF](2023-segundo-cuatrimestre.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Primer parcial Matemática II 755, segundo cuatrimestre 2023.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Invertir $`\begin{bmatrix}0 & 0 & 0 & 1 \\ 0 & 0 & 2 & 1 \\ 0 & 3 & 1 & 1 \\ 4 & 1 & 1 & 1\end{bmatrix}`$ con Gauss–Jordan y hallar determinante.

<details>
<summary><b>Ver solución</b></summary>

Determinante: 24. Reducimos $`\begin{bmatrix}0 & 0 & 0 & 1 & 1 & 0 & 0 & 0 \\ 0 & 0 & 2 & 1 & 0 & 1 & 0 & 0 \\ 0 & 3 & 1 & 1 & 0 & 0 & 1 & 0 \\ 4 & 1 & 1 & 1 & 0 & 0 & 0 & 1\end{bmatrix}`$ por F1 ↔ F4; F1 ← F1/(4); F2 ↔ F3; F2 ← F2/(3); F1 ← F1 − (1/4)F2; F3 ← F3/(2); F1 ← F1 − (1/6)F3; F2 ← F2 − (1/3)F3; F1 ← F1 − (1/12)F4; F2 ← F2 − (1/6)F4; F3 ← F3 − (1/2)F4. Obtenemos $`\begin{bmatrix}1 & 0 & 0 & 0 & - \frac{1}{12} & - \frac{1}{12} & - \frac{1}{12} & \frac{1}{4} \\ 0 & 1 & 0 & 0 & - \frac{1}{6} & - \frac{1}{6} & \frac{1}{3} & 0 \\ 0 & 0 & 1 & 0 & - \frac{1}{2} & \frac{1}{2} & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 0 & 0\end{bmatrix}`$. **Inversa:** $`\begin{bmatrix}- \frac{1}{12} & - \frac{1}{12} & - \frac{1}{12} & \frac{1}{4} \\ - \frac{1}{6} & - \frac{1}{6} & \frac{1}{3} & 0 \\ - \frac{1}{2} & \frac{1}{2} & 0 & 0 \\ 1 & 0 & 0 & 0\end{bmatrix}`$. Se verifica AA⁻¹=I.

Desarrollo por la primera fila: (0)·(1)·(-2) + (0)·(-1)·(4) + (0)·(1)·(-12) + (1)·(-1)·(-24) = **24**.

</details>

---

### Ejercicio 2

Estudiar los planos x+2y+αz=1 y 2x+αy+βz=3: intersección recta o paralelismo; dar dos puntos para un caso secante.

<details>
<summary><b>Ver solución</b></summary>

Normales proporcionales solo cuando (2,α,β)=2(1,2,α), es decir α=4, β=8. Los términos 1 y 3 no guardan la proporción 2: planos paralelos distintos. Para cualquier otro par son secantes. Tomamos α=β=0: x+2y=1, 2x=3, luego x=3/2, y=−1/4 y z libre. Puntos (3/2,−1/4,0) y (3/2,−1/4,1).

</details>

---

### Ejercicio 3

Si F₁−2F₂=F₃ en A de orden 3, demostrar que no existe B de 3×2 con AB=$`\begin{bmatrix}2 & 4 \\ -1 & 2 \\ 5 & 7\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

Multiplicar por B preserva la dependencia de las filas: (2,4)−2(−1,2)=(4,0), distinto de (5,7). Contradicción.

</details>

---

### Ejercicio 4

Encontrar el mínimo natural n con 26 | (20n−8) y 29 | (17n−5).

<details>
<summary><b>Ver solución</b></summary>

Primera: 10n≡4 (mód 13); inverso 4, n≡3. Segunda: inverso de 17 es 12 (17·12≡1), n≡2 (mód 29). Escribir n=3+13t, entonces 13t≡−1 (mód 29), t≡20 (mód 29). n=263. Comprobación: 20·263−8=5252=26·202; 17·263−5=4466=29·154. Mínimo residuo no negativo módulo 377.

</details>

---

### Ejercicio 5

Probar por inducción que 7 divide 3^(2n+2)−2^(n+1).

<details>
<summary><b>Ver solución</b></summary>

Base n=0: 9−2=7. Si Sₙ es múltiplo de 7, Sₙ₊₁=9·3^(2n+2)−2·2^(n+1)=9Sₙ+7·2^(n+1). Por inducción.

</details>
