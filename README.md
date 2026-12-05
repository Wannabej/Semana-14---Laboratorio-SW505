# Semana-14---Laboratorio-SW505
## Respuestas del Laboratorio

### Parte 1: Control de versiones avanzado

- **Ejercicio 1 — ¿Por qué esta versión se etiqueta como `v0.1.0` y no como `v1.0.0`?**  
  Según el Versionado Semántico (SemVer), las versiones `0.x.y` indican que el proyecto está en fase de desarrollo inicial y su API pública aún puede cambiar. La etiqueta `v1.0.0` se reserva para la primera versión estable y lista para producción.

- **Ejercicio 3 — Rebase vs Merge:**
  - **Historial antes y después:**
    - Con `merge --no-ff` (`feature/resta`), se conserva la bifurcación de la rama y se genera un commit de fusión en `main`.
    - Con `rebase` (`feature/potencia`), el commit se reescribe sobre la punta de `main`, dejando una secuencia lineal sin commit de fusión.
  - **¿Cuál conserva mejor la historia real?** `merge`, porque refleja con exactitud cuándo se creó cada rama, su desarrollo paralelo y el momento en que se integró.
  - **¿Cuál deja el historial más lineal?** `rebase`, porque coloca los commits uno tras otro en línea recta sobre la rama destino.

- **Ejercicio 4 — ¿Por qué `git bisect` es más eficiente que revisar commit por commit?**  
  Porque utiliza búsqueda binaria (`O(log n)`) en lugar de una búsqueda lineal (`O(n)`). En lugar de revisar cada commit secuencialmente, divide el rango a la mitad en cada paso hasta aislar el commit que introdujo el fallo.

- **Ejercicio 5 — ¿Qué información aporta `git blame` al mantenimiento del software?**  
  Muestra línea por línea el identificador del último commit que la modificó, el autor y la fecha/hora. Esto facilita rastrear el motivo de un cambio, entender el contexto histórico del código y ubicar al responsable o commit relacionado ante un defecto.

---

### Parte 2: Automatización de compilación

- **Ejercicio 7 — Pseudopipeline de 4 etapas:**
  1. **Instalar / Verificar:** preparar el entorno virtual y comprobar herramientas (`pytest`, `ruff`).
  2. **Probar:** ejecutar la suite de pruebas unitarias (`pytest -v`).
  3. **Analizar:** ejecutar el analizador estático (`ruff check src tests`).
  4. **Documentar:** generar la documentación de API (`pydoc -w src.calculadora`).
  - **¿Qué falla primero si una prueba no pasa?** Falla la etapa **2 (Probar)**, deteniendo la ejecución del pipeline inmediatamente con un código de error antes de pasar a las etapas de análisis y documentación.

---

### Parte 3: Análisis estático

- **Ejercicio 8 — `division(a, b)`:**
  - **¿Qué ocurre si `b = 0`?** Python lanza una excepción `ZeroDivisionError: division by zero` en tiempo de ejecución.
  - **¿Cómo lo resolverías?** Validando el divisor antes de operar (`if b == 0: raise ValueError("No se puede dividir entre cero.")`) y cubriendo el caso con pruebas unitarias.

- **Ejercicio 9 — `calcular(x)`:**
  - **Complejidad innecesaria:** la función original tenía estructuras `if/else` anidadas que dificultaban la lectura.
  - **Refactorización:** se simplificó usando retornos tempranos (*guard clauses*), reduciendo la anidación. Al ejecutar `ruff check src tests`, el análisis estático pasó sin observaciones.

- **Ejercicio 10 — ¿Cuándo conviene suprimir una advertencia y cuándo no?**
  - **Conviene suprimirla** (de forma puntual y justificada) cuando se trata de un falso positivo comprobado o una decisión intencional por compatibilidad externa.
  - **No conviene suprimirla** cuando advierte un riesgo real (posible división por cero, variables sin usar, complejidad excesiva o problemas de seguridad), ya que ocultaría defectos o deuda técnica.

---

### Parte 4: Documentación técnica automática

- **Ejercicio 12 — Documentación automática vs diseño:**
  - **¿Qué no puede ser generado automáticamente?** La visión arquitectónica, el propósito general del sistema, las decisiones de diseño (*trade-offs*) y las guías de uso.
  - **¿Por qué esa parte debe ser escrita por una persona?** Porque las herramientas automáticas solo extraen firmas, tipos y docstrings del código fuente; no comprenden el contexto del negocio ni las razones detrás de las decisiones técnicas del equipo.

---

### Parte 5: Integración de todo el flujo

- **Ejercicio 13 — Ciclo completo de construcción:**
  - **Orden correcto de los pasos:**
    1. Crear una rama de trabajo.
    2. Implementar la función.
    3. Agregar pruebas.
    4. Actualizar documentación.
    5. Ejecutar build y pruebas.
    6. Revisar análisis estático.
    7. Hacer commit.
    8. Integrar y etiquetar una nueva versión (`v0.2.0`).
  - **¿Qué pasaría si omites las pruebas?** Podrías integrar regresiones o errores silenciosos en la rama principal y etiquetar una versión defectuosa sin detectarlo a tiempo.

- **Ejercicio 14 — ¿Cómo reducen estas herramientas el costo del defecto?**  
  Las pruebas automatizadas detectan la falla de inmediato, `git bisect` ubica el commit culpable en pocos pasos mediante búsqueda binaria, el análisis estático previene errores comunes antes de ejecutar el código y el pipeline garantiza que la corrección (`v0.2.1`) quede validada de forma reproducible.

---

### Preguntas de cierre

1. **¿Qué diferencia práctica hay entre `merge` y `rebase`?**  
   `merge` une dos ramas conservando su historia paralela mediante un commit de fusión; `rebase` reescribe los commits de una rama sobre la punta de otra, generando un historial lineal.
2. **¿Por qué `git bisect` es más eficiente que revisar historial manualmente?**  
   Porque aplica búsqueda binaria (`O(log n)`) descartando la mitad del historial en cada paso, en lugar de revisar commit por commit (`O(n)`).
3. **¿Qué ventaja tiene integrar análisis estático en el pipeline?**  
   Permite detectar errores potenciales, malas prácticas, problemas de estilo y complejidad de forma automática y temprana antes de integrar o liberar código.
4. **¿Qué parte de la documentación sí puede automatizarse y cuál no?**  
   Se puede automatizar la **documentación de API** (módulos, funciones, parámetros, tipos y retornos extraídos de docstrings). No se puede automatizar la **documentación de diseño y arquitectura** (decisiones técnicas, contexto y propósito del sistema).
5. **¿Por qué la automatización no reemplaza el criterio del constructor?**  
   Porque las herramientas solo verifican reglas y pruebas definidas por humanos, pero no entienden los requisitos del negocio, la calidad real del diseño ni cuándo una regla debe adaptarse al contexto del problema.
