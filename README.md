# Semana-14---Laboratorio-SW505
Parte 1: Control de versiones avanzado
Ejercicio 1 — ¿Por qué v0.1.0 y no v1.0.0? Según Versionado Semántico (SemVer), las versiones 0.x.y indican que el software está en desarrollo inicial y su API pública aún no es estable ni definitiva. v1.0.0 se reserva para la primera versión estable lista para producción.
Ejercicio 3 — Rebase vs Merge:
Historial antes y después:
Con merge --no-ff (feature/resta), se conserva la bifurcación y se crea un commit de fusión (Merge feature/resta a main).
Con rebase (feature/potencia), el commit se reescribe sobre la punta de main, quedando una línea recta sin commit de fusión.
¿Cuál conserva mejor la historia real? merge, porque refleja exactamente cuándo se creó la rama, los commits paralelos y el momento exacto en que se integraron.
¿Cuál deja el historial más lineal? rebase, porque alinea los commits secuencialmente sobre la rama destino.
Ejercicio 4 — ¿Por qué git bisect es más eficiente que revisar commit por commit? Porque aplica búsqueda binaria (
𝑂
(
log
⁡
𝑛
)
O(logn)) en lugar de búsqueda lineal (
𝑂
(
𝑛
)
O(n)). En un historial de 1000 commits, encuentra el commit defectuoso en a lo sumo ~10 pasos en vez de hasta 1000.
Ejercicio 5 — ¿Qué información aporta git blame al mantenimiento? Muestra línea por línea el hash del último commit que la modificó, el autor y la fecha/hora. Esto permite rastrear el contexto de un cambio, entender por qué se escribió así y saber a quién consultar o qué commit revisar.
Parte 2: Automatización de compilación
Ejercicio 7 — Pseudopipeline de 4 etapas:
Instalar / Verificar: preparar el entorno virtual y dependencias (pytest, ruff).
Probar: ejecutar pytest -v.
Analizar: ejecutar ruff check src tests.
Documentar: generar docs/calculadora.html con pydoc -w src.calculadora.
¿Qué falla primero si una prueba no pasa? Falla la etapa 2 (Probar), deteniendo inmediatamente el pipeline con código de salida distinto de cero antes de llegar al análisis o a la documentación.
Parte 3: Análisis estático
Ejercicio 8 — division(a, b):
¿Qué ocurre si b = 0? Python lanza una excepción ZeroDivisionError: division by zero en tiempo de ejecución.
¿Cómo resolverlo? Validando explícitamente la precondición antes de dividir (if b == 0: raise ValueError("No se puede dividir entre cero.")).
Ejercicio 9 — calcular(x):
La función original tenía if/else anidados innecesarios. Se refactorizó usando retornos tempranos (guard clauses), reduciendo la profundidad de anidación y mejorando la legibilidad; ruff check pasó sin observaciones (All checks passed!).
Ejercicio 10 — ¿Cuándo conviene suprimir una advertencia y cuándo no?
Conviene suprimirla (de forma puntual y comentando el motivo, por ejemplo # noqa: ...) cuando es un falso positivo comprobado o una restricción intencional del dominio (como compatibilidad con una API externa).
No conviene suprimirla cuando señala un riesgo real (posible None, división por cero, variables sin usar, complejidad excesiva o problemas de seguridad), ya que oculta deuda técnica o bugs.
Parte 4: Documentación técnica automática
Ejercicio 12 — Párrafo de diseño y por qué lo escribe una persona:
El párrafo de diseño general se incluyó en README.md (explicando modularidad, funciones puras sin estado y validación de precondiciones).
¿Por qué debe ser escrita por una persona? Porque los generadores automáticos solo extraen firmas, tipos y docstrings del código existente; no conocen la intención arquitectónica, los compromisos de diseño (trade-offs), el contexto de negocio ni las decisiones del equipo.
Parte 5: Integración de todo el flujo
Ejercicio 13 — Orden correcto y qué pasa si omites las pruebas:
Orden correcto: 1) Crear rama de trabajo → 2) Implementar la función → 3) Agregar pruebas → 4) Actualizar documentación → 5) Ejecutar build/pruebas → 6) Revisar análisis estático → 7) Hacer commit → 8) Integrar y etiquetar nueva versión (v0.2.0).
Si omites las pruebas: Puedes integrar código roto o regresiones silenciosas a main y etiquetar una versión defectuosa sin darte cuenta hasta que falle en producción.
Ejercicio 14 — ¿Cómo reducen estas herramientas el costo del defecto? Las pruebas automatizadas detectan el fallo de inmediato, git bisect localiza el commit exacto en segundos mediante búsqueda binaria, el análisis estático previene errores comunes antes de ejecutar, y el pipeline asegura que la corrección (v0.2.1) quede verificada de forma reproducible.
Preguntas de cierre
¿Qué diferencia práctica hay entre merge y rebase? merge integra dos ramas conservando su historia paralela mediante un commit de fusión; rebase reescribe los commits de la rama actual sobre la punta de la rama destino, generando un historial lineal.
¿Por qué git bisect es más eficiente que revisar historial manualmente? Porque divide el rango de commits a la mitad en cada iteración (búsqueda binaria, 
𝑂
(
log
⁡
𝑛
)
O(logn)) en lugar de inspeccionar commit por commit (
𝑂
(
𝑛
)
O(n)).
¿Qué ventaja tiene integrar análisis estático en el pipeline? Detecta defectos potenciales, código muerto, problemas de estilo y complejidad de forma automática y temprana antes de que el código llegue a revisión o producción.
¿Qué parte de la documentación sí puede automatizarse y cuál no? Se puede automatizar la documentación de API (módulos, funciones, parámetros, tipos y valores de retorno extraídos de docstrings). No se puede automatizar la documentación de diseño y arquitectura (decisiones, propósito del sistema, diagramas de contexto y guías de uso).
¿Por qué la automatización no reemplaza el criterio del constructor? Porque las herramientas verifican reglas sintácticas, métricas y casos de prueba definidos previamente, pero no comprenden los requisitos del negocio, la calidad del diseño, la validez de una advertencia ni si el software realmente resuelve el problema del usuario.
