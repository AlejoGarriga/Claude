# Plan: Sistema de captura de aprendizajes por cliente

## Contexto
En WomenHub los aprendizajes de cada proyecto o fase se pierden porque nadie los documenta sistemáticamente. Cuando hay un nuevo cliente o un problema similar, el equipo empieza de cero. El objetivo es crear un skill `/aprendizaje` que el account de cada cliente ejecute al cerrar cada proyecto o fase, capturando en 3 líneas qué pasó, qué aprendimos y qué cambiaríamos.

## Qué se va a crear

Un único archivo: `.claude/skills/aprendizaje/SKILL.md`

## Lógica del skill

Cuando se invoque `/aprendizaje`:

1. **Identificar el contexto** — Claude pregunta:
   - ¿De qué cliente/proyecto es este aprendizaje?
   - ¿Qué fase o hito acaba de cerrarse?

2. **Guiar la captura** con AskUserQuestion — tres preguntas en una ronda:
   - ¿Qué pasó? (el hecho, sin valoración)
   - ¿Qué aprendimos? (la lección)
   - ¿Qué cambiaríamos la próxima vez? (la acción)

3. **Generar y guardar** el aprendizaje en:
   `assets/direccion/clientes/[cliente]/aprendizajes/YYYY-MM-DD-[hito].md`

   Formato:
   ```
   # Aprendizaje: [hito]
   Fecha: YYYY-MM-DD · Cliente: [cliente] · Account: [nombre]

   **Qué pasó:** [una línea]
   **Aprendimos:** [una línea]
   **Próxima vez:** [una línea]
   ```

4. **Confirmar** mostrando el path completo del archivo guardado.

## Archivo a crear

`.claude/skills/aprendizaje/SKILL.md` en la raíz del proyecto rebundle.

## Verificación
- Invocar `/aprendizaje` y simular el cierre de la fase de kickoff de Aurora
- Verificar que el archivo se guarda en la carpeta correcta del cliente
- Verificar que el formato es el de 3 líneas acordado
