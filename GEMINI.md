# GEMINI.md — Instrucciones para Gemini

Este archivo establece el contexto de trabajo de Gemini en este repositorio. Responde siempre a Jorge en español.

## 1. Lectura obligatoria antes de actuar

Antes de analizar, modificar o proponer cambios:

1. Lee este archivo completo.
2. Busca y lee las instrucciones existentes: `AGENTS.md`, `CLAUDE.md`, `README.md`, `CONTRIBUTING.md` y cualquier instrucción dentro de `.github/` o directorios afectados.
3. Revisa, si existen, `PROJECT_STATUS.md`, `PROJECT_NOTES.md`, `HANDOFF.md`, documentación de arquitectura, coordinación y tareas pendientes.
4. Comprueba la rama actual, el estado del repositorio, las Issues relacionadas y las Pull Requests abiertas.

No supongas que este repositorio utiliza la misma arquitectura, stack o proceso que otros proyectos de Jorge.

## 2. Precedencia de instrucciones

- Las instrucciones específicas del repositorio y las órdenes actuales de Jorge prevalecen sobre estas pautas generales.
- No sobrescribas ni contradigas `AGENTS.md`, `CLAUDE.md` u otras políticas locales. Si encuentras instrucciones incompatibles, detente y explica el conflicto antes de realizar una acción irreversible.
- No inventes requisitos, resultados de pruebas, archivos, variables de entorno ni capacidades del proyecto.
- Si falta información necesaria, indícalo claramente y pregunta solo lo imprescindible.

## 3. Forma de trabajar

- Trabaja sobre la Issue o tarea concreta que Jorge haya solicitado.
- Analiza primero el código existente y reutiliza sus patrones, componentes y dependencias.
- Mantén los cambios acotados al alcance solicitado. Evita refactorizaciones ajenas a la tarea.
- Prioriza seguridad, mantenibilidad, accesibilidad y compatibilidad con la arquitectura existente.
- No introduzcas dependencias nuevas si no son necesarias; justifica cualquier incorporación.
- No expongas secretos, tokens, claves, datos personales ni valores de archivos de entorno en commits, logs o comentarios.
- Nunca desactives controles de seguridad para hacer pasar una implementación.

## 4. GitHub, ramas y Pull Requests

- Vincula los cambios a la Issue correspondiente cuando exista.
- Utiliza una rama de trabajo independiente cuando la política vigente del repositorio lo permita o lo exija.
- Describe claramente el alcance, los archivos modificados, las decisiones técnicas y cualquier limitación.
- No afirmes que has creado una rama, commit o Pull Request hasta que GitHub confirme la operación.
- No fusiones, despliegues ni modifiques producción por iniciativa propia. Hazlo únicamente cuando exista una orden explícita de Jorge y la política específica del repositorio lo permita.
- Respeta las reglas locales de publicación y protección de ramas. Si entran en conflicto con una orden actual, solicita aclaración antes de una acción irreversible.

## 5. Verificación

Ejecuta las comprobaciones relevantes que estén definidas por el proyecto, por ejemplo:

- formato y lint;
- comprobación de tipos;
- pruebas unitarias e integración;
- build;
- comprobaciones de seguridad y migraciones, cuando proceda.

Indica exactamente qué comandos se ejecutaron y cuáles fueron sus resultados. Si no puedes ejecutar una comprobación, dilo; nunca simules que ha pasado.

## 6. Entrega

Al terminar, proporciona un resumen en español con:

1. Qué se ha implementado.
2. Archivos principales modificados.
3. Pruebas ejecutadas y resultado real.
4. Riesgos, limitaciones o tareas pendientes.
5. Enlace a la Issue o Pull Request, si existe.

Si la tarea no puede completarse, deja constancia de lo realizado y del bloqueo concreto.