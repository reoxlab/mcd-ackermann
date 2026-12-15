# SPEC — MCD y Ackermann v1.0.0

## Contexto

Vídeo Reox Lab de la serie «Piensa recursivo» (5 artículos en
reoxlab.com, 2 por semana): cubre 2 problemas de la Familia 5
(Matemáticos): el MCD de Euclides y la función de Ackermann. El
artículo F5 (Matemáticos: MCD, Pascal, Ackermann) sale el mar 16 mar
2027 19:30, tras publicar este vídeo y `pi-triangulo-pascal` (16 mar
19:00).

Referencia interna (SOLO en SPEC/README internos, NUNCA en el vídeo
ni en el texto de publicación): serie «Piensa recursivo», plan
`~/workspace/reoxlab/plan-videos-recursividad.md` (§4, V1). Sin reel
original: MCD y Ackermann son problemas clásicos de recursividad; no
hay autor a acreditar ni enlace al original. Por decisión de
Francisco (8 dic 2026 10:24), `pi-triangulo-pascal` se acepta como
cobertura completa del triángulo de Pascal: este vídeo NO incluye la
demostración de la recurrencia C(n,k)=C(n−1,k−1)+C(n−1,k).

Repo: Gitea privado `fpena/mcd-ackermann` + GitHub público
`reoxlab/mcd-ackermann`, rama `dev`. **SIN CREAR todavía: los repos
se crean cuando llegue el turno de este vídeo en la cola; cada repo
nuevo necesita el sí expreso de Francisco DESPUÉS de su aviso de
control de riesgo (la aprobación general de la serie NO sustituye
esos síes por repo).**
**Publicación: jueves 25 de febrero de 2027, 19:00 CST, en las
5 redes** (Facebook, Instagram, Threads, YouTube, X). Es el único
hueco libre de febrero.

## Cifras medidas (re-medir en el repo, no imponer)

El equipo RE-MIDE cada cifra dentro de su propio repo antes de
verificar el render. Las cifras de abajo son la referencia de la
corrida de Magi del 8 dic 2026 (`mediciones-recursividad-ext.py`);
el vídeo publica las de su propia corrida de verificación.

- MCD de Euclides (algoritmo recursivo, resto como caso que achica):
  MCD(1071, 462) = 21 en 3 pasos (1071 → 462 → 147 → 21);
  MCD(48, 18) = 6 en 3 pasos; MCD(270, 192) = 6 en 4 pasos.
- Ackermann (recursión que explota): A(2,3) = 9 con 44 llamadas;
  A(3,3) = 61 con 2.432 llamadas; A(3,4) = 125 con 10.307 llamadas
  en 0,001 s.
- NO intentar A(4,1) = 65.533: llamadas impracticables para el
  formato. A(3,4) es el techo honesto.
- Contar las llamadas de verdad (contador en la función recursiva),
  no estimarlas.

## Entrega

- Vídeo: `mcd-ackermann-9x16-v100.mp4`, **45,0 s exactos**,
  1080×1920, 30 fps, h264, **con pista de audio real**
  (música propia CC0 1.0, sin voz genérica, sin narración).
- Español en pantalla, valores adimensionales,
  **una cifra por plano**. Coma decimal siempre.
- Sin leyenda de crédito al autor original en el vídeo (no hay
  autor: problemas clásicos).
- Toda función lleva comentario/docstring en español (qué hace,
  parámetros, qué devuelve, lo no obvio).
- Tests en verde (pytest del proyecto).
- Commit en `dev` + push a `origin/dev`. Informe con HEAD, tests,
  md5 del vídeo y números medidos.

## Esqueleto maestro (45 s, guía de marca §2.3)

Capas fijas: logo v2 (gráfico, no solo texto) en cabecera desde el
fotograma 0 junto a `REOX LAB`; pastilla «Simulado con Python»
bajo la cabecera (y ≈ 130–200, NUNCA en la franja inferior);
simulación a cuadro completo 9:16; música propia CC0; zonas seguras
libres. Paleta: vino `#80001E`, dorado `#CCA757`, carbón `#131315`;
Montserrat (DejaVu Sans solo para glifos matemáticos).

1. **0–3 s — Gancho:** dos columnas ya en movimiento desde el
   fotograma 0 (Euclides achicando, Ackermann contando), con la
   pregunta en grande encima (1 línea): «¿La recursión que se acaba
   en 3 pasos o la que necesita 10.307 llamadas para un 125?».
   Cero código.
2. **3–10 s — Referencia:** la columna de Euclides: 1071 → 462 →
   147 → 21; se señala el resto como el problema que se achica.
   Una cifra por plano.
3. **10–20 s — Cambio:** la columna de Ackermann: el contador de
   llamadas sube (44 → 2.432 → 10.307) mientras el resultado apenas
   crece (9 → 61 → 125); mismo encuadre, misma idea, efecto
   opuesto.
4. **20–24 s — Núcleo técnico:** sobre la simulación, fragmento
   FIJO de 1–6 líneas clave del código real, letra grande, sin
   recortar. Usar líneas reales del código (p. ej.
   `def mcd(a, b): return a if b == 0 else mcd(b, a % b)` y los
   casos base de Ackermann). El archivo completo queda en el repo
   y enlazado en la descripción.
5. **24–36 s — Contraste:** Euclides frente a Ackermann, misma
   escala de idea: uno divide el problema, el otro lo multiplica;
   se señala dónde divergen (3 pasos contra 10.307 llamadas).
6. **36–42 s — Veredicto:** se responde la pregunta inicial con
   los números MEDIDOS: MCD(1071,462) = 21 en 3 pasos; A(3,4) =
   125 con 10.307 llamadas en 0,001 s. La misma idea (llamarse a
   sí misma) achica o explota según el problema.
7. **42–45 s — Tarjeta final (3 s, diseño único):** fondo vino
   `#80001E`, «¡Suscríbete!» en dorado, lema «Ciencia y tecnología
   sin humo» en blanco, `@reoxlab` en dorado. Solo al final.

## Límites y honestidad

- NO intentar A(4,1): fuera del formato, no se promete.
- NO incluir la recurrencia de Pascal (decisión de Francisco
  8 dic 2026: Pascal queda cubierto por `pi-triangulo-pascal`).
- Los conteos de llamadas son medidos por el contador del repo,
  no estimados ni redondeados.

## Render

- Estructura sugerida: `src/mcd_ackermann/` con el cálculo
  (`euclides.py`, `ackermann.py`: funciones recursivas con
  contador de llamadas) y el render (pygame 2D: dos columnas
  enfrentadas, contadores en vivo; la simulación llena el cuadro
  9:16). Música: sintetizar pista propia CC0 1.0 o reutilizar
  `soundtrack()` de `pong-ia/render.py`.
- Modelo de construcción: todo en Skynet (agy en Skynet construye y
  renderiza directo; el piloto a Magi se abandonó el 8 dic 2026).
- Añadir/actualizar tests: MCD(1071,462)=21 en 3 pasos,
  MCD(48,18)=6, MCD(270,192)=6; A(2,3)=9 con 44 llamadas,
  A(3,3)=61 con 2.432, A(3,4)=125 con 10.307; duración 45,0 s;
  1080×1920; 30 fps; pista de audio presente; primer fotograma
  con las dos columnas en movimiento; tarjeta final solo en los
  últimos 3 s; sin texto «Inspirado en» en ningún fotograma.

## Verificación antes de entregar

- `ffprobe`: 1080×1920, 30 fps, 45,0 s, pista de audio presente.
- Fotogramas leídos: t≈0 (gancho en movimiento), t≈6
  (referencia, Euclides), t≈22 (núcleo técnico), t≈30
  (contraste de las dos columnas), t≈39 (veredicto), t≈43,5
  (tarjeta).
- `md5sum` del vídeo anotado en el informe.
- `git log --oneline -3` y `git status` limpio tras el push;
  HEAD = origin/dev.
- Crons (SOLO tras verificar, los crea el agente principal):
  IG/Threads el 25 feb 19:00; FB/YT programar el 25 ene 19:00;
  X programar el 25 ene 19:15.
