---
title: Recetas útiles con IA: 12 cosas que puedes hacer hoy
desc: Recetas útiles con IA listas para copiar: arreglar bugs, revisar PR, automatizar tareas, analizar vídeos, investigar y comprobar lo que responde.
pkgs: @anthropic-ai/claude-code, @openai/codex, @playwright/mcp
---
Doce recetas cortas. Cada una dice qué pedir, cómo saber si ha salido bien y dónde suele fallar. Cambia lo que va entre corchetes.

## Programar
### 1. Arreglar un bug sin que rompa otra cosa
```text
[Error completo y pasos para reproducirlo]
Primero escribe una prueba que falle por este motivo y enséñame que falla.
Después arréglalo con el cambio mínimo. No toques nada más.
```
**Sale bien si** la prueba falla antes y pasa después. **Falla si** cambia la prueba para que pase: mira el diff.

### 2. Entender un proyecto que no es tuyo
```text
Explícame este repositorio: qué hace, por dónde entra una petición y dónde se
guardan los datos. Cita fichero y línea en cada afirmación. Termina con las tres
cosas que más me sorprenderían si tuviera que cambiarlo.
```

### 3. Pasar una captura a código
Arrastra la imagen al chat:
```text
Reproduce esta pantalla con [React y Tailwind]. Usa los componentes que ya
existen en src/components. Al terminar, haz una captura a 390 y 1280 px,
compárala con el original y corrige las diferencias.
```

### 4. Dejar que trabaje hasta cumplir una meta
```text
/goal «npm run lint» y «npm test» terminan sin errores y no se ha desactivado ninguna regla ni prueba, o para tras 15 turnos
```
Es de Claude Code. La condición debe poder comprobarse; la segunda parte evita que haga trampa.

### 5. Revisar cada pull request
En Claude Code, ejecuta `/install-github-app` y sigue los pasos. Después basta con comentar en el PR:
```text
@claude revisa este cambio. Solo fallos que afecten a usuarios, con la forma de reproducirlos.
```
Cuenta como uso de tu plan o de la API: pon `--max-turns` en el flujo.

## Automatizar
### 6. Vigilar algo mientras haces otra cosa
```text
/loop 10m comprueba si el despliegue ha terminado; si ha fallado, dime el primer error del registro
```
Dura lo que la sesión abierta. Para algo fijo, usa las tareas programadas en la nube.

### 7. Usar la IA dentro de un script
```bash
git log --since="7 days ago" --oneline \
  | claude -p "Resume estos commits en 5 puntos para alguien que no programa" > resumen.md
```
`claude -p` responde y termina. Sirve en un cron, un hook de git o GitHub Actions.

### 8. Probar tu web como un usuario
```bash
claude mcp add playwright -- npx -y @playwright/mcp@latest
```
```text
Abre http://localhost:3000 y compra un producto usando solo el teclado.
Dime en qué paso te has atascado y haz una captura.
```

## Analizar
### 9. Leer un documento largo sin que se invente nada
```text
Responde solo con este documento. En cada respuesta copia la frase literal en la
que te basas y su página. Si no está, di «no aparece».
¿Cuándo se renueva el contrato y con cuánta antelación hay que avisar?
```
Busca la frase citada: si no está en el documento, descarta la respuesta.

### 10. Sacar partido a una hoja de cálculo
```text
Analiza este CSV con código, no a ojo. Primero dime filas, columnas, huecos y
valores raros. Después: ¿qué [producto] explica la caída de [noviembre]?
Enséñame el cálculo.
```
«Con código» importa: un modelo que calcula de cabeza se equivoca con seguridad.

### 11. Investigar antes de decidir
```text
Tengo que elegir entre [Postgres y MongoDB] para [una app de reservas con 2
personas]. Busca fuentes de este año. Dame tu recomendación, el argumento más
fuerte EN CONTRA y qué dato te haría cambiar de opinión.
```

### 12. Que critique tu idea
```text
Este es mi plan: [plan]. Haz de inversor escéptico: las tres razones más probables
por las que fracasará, ordenadas, y la prueba más barata para descartar la primera.
No me felicites.
```

## La regla que vale para todas
Una petición buena tiene **cuatro partes**: qué quieres, con qué material, qué no debe tocar y **cómo se comprueba**. Si falta la cuarta, te tocará a ti descubrir el error.

> [!WARN] Dónde no usarla sin revisión
> Cifras que vas a publicar, textos legales o médicos, cualquier cosa que borre, pague o envíe. Ahí la IA prepara y tú decides.

Relacionado: [tutorial de una app completa](@/ia/tutorial-app-con-agente-de-codigo) y [prompts que funcionan](@/ia/prompts-que-funcionan).

Fuente: [metas](https://code.claude.com/docs/en/goal), [tareas programadas](https://code.claude.com/docs/en/scheduled-tasks), [GitHub Actions](https://code.claude.com/docs/en/github-actions) y [MCP](https://code.claude.com/docs/en/mcp-quickstart).

=== esquema
# Petición completa
- Qué — el resultado, no la tarea.
- Material — ficheros, error, captura.
- Límites — lo que no debe tocar.
- Comprobación — cómo se sabe que está bien.
# Automatizar
- /goal — trabaja hasta cumplir una condición.
- /loop — repite cada cierto tiempo.
- claude -p — un paso dentro de un script.
=== test
? ¿Qué le falta a «arregla el login»?
- Un emoji
* Cómo reproducir el fallo y cómo comprobar que está arreglado
- Decir por favor
! Sin comprobación, el error lo encuentras tú.
? Pides analizar un CSV. ¿Por qué añadir «con código»?
* Porque calcular de cabeza lleva a errores
- Para que tarde más
- Porque el CSV no se puede leer
! El código deja además un cálculo revisable.
? ¿Qué evita «no se ha desactivado ninguna prueba» en una meta?
- Que gaste tokens
- Que use otro modelo
* Que cumpla la condición haciendo trampa
! Cierra el atajo más fácil.
