Traffic Dodge
Mini-juego arcade 2D (Python + Pygame) donde el jugador esquiva tráfico en una carretera de 3 carriles. Desarrollado con IA (Claude) como copiloto, siguiendo SDD (Spec-Driven Development) + MVP, en Antigravity.
Cómo ejecutar
pip install pygame
python main.py

Prompts utilizados
Prompt 0 — Generar especificación (requirements.md, design.md, tasks.md)
Qué pedí: que la IA actuara como arquitecto de software y generará los 3 documentos SDD (requisitos, diseño técnico y plan de tareas) antes de escribir código. Por qué: planificar el alcance del MVP primero evita que la IA genere funcionalidades fuera de orden.

Prompt 1 — Estructura base y bucle principal (Fase 1: TSK-01, TSK-02, TSK-08 inicial)
Qué pedí: crear carpetas (config/, core/, entities/, screens/), constantes del juego y la clase Game con el loop a 60 FPS. Por qué se ajustó: especifiqué que NO se implementara aún movimiento, tráfico ni colisiones, para revisar cada fase por separado.

Prompt 2 — Jugabilidad básica (Fase 2: TSK-03, TSK-05, TSK-06)
Qué pedí: PlayerCar, TrafficCar, spawner de obstáculos y detección de colisiones con sistema de vidas. Por qué se ajustó: pedí movimiento instantáneo (sin suavizado) en esta fase, para no mezclar dos mejoras a la vez.

Prompt 3 — Iteración: movimiento suave, HUD y dificultad progresiva (Fase 3: TSK-04, TSK-07, TSK-09)
Qué pedí: modificar el código existente (no reescribirlo) para suavizar el cambio de carril, agregar HUD de vidas/puntuación, y escalar la dificultad con el tiempo. Por qué se ajustó: pedí explícitamente que me explicara qué líneas cambió y por qué, para entender el diff en vez de recibir archivos regenerados desde cero.

Prompt 4 — Pulido final y revisión de errores (Fase 4: TSK-08, TSK-10)
Qué pedí: pantallas de Pausa y Game Over, scroll visual de carretera, y una revisión de todo el código buscando bugs o casos borde. Por qué se ajustó: agregué una parte final pidiendo específicamente detectar errores, en vez de asumir que el código ya estaba correcto.
Iteración y mejora

El Prompt 3 es la evidencia principal: tomó el coche con movimiento instantáneo y sin HUD (Prompts 1-2) y lo transformó en movimiento suave + puntuación/vidas visibles + dificultad progresiva.

Validación
Se probó ejecutando main.py tras cada prompt y recorriendo el flujo Menú → Juego → Pausa → Game Over → Reinicio (R), confirmando que el juego cumple el MVP definido en requirements.md.
Error/limitación encontrada: los coches de tráfico podrían generarse muy cerca entre sí en el mismo carril, la dificultad subía de forma un poco lenta.

Reflexión final

Qué aprendí: 
Aprendí que siguiendo buenas prácticas siendo claro y específico con los prompts que se le dan a la IA incluso se le puede pedir que los mejore para ahorrar tokens y obtener los mejores resultados es posible pero siempre debemos de ser precavidos, revisar cada parte que la IA nos da y realizar pruebas antes de aceptar completamente el código en nuestro trabajo ya que en algún momento se podría perder el seguimiento de las métricas asignadas y alterar o desviar el resultado de su objetivo.

Ventajas del vibecoding: 
Pasar de una idea ("juego tipo Traffic Racer simple") a una arquitectura completa y código funcional en horas, no días.
Trabajar con un plan claro (SDD) evitó código desordenado: cada prompt tenía un alcance definido y rastreable a una tarea de tasks.md.
Facilitó iterar sin miedo a romper algo: pedir el movimiento suave o el HUD como mejoras aisladas (Prompt 3) fue más simple que programarlo desde cero.

Límites del vibecoding: 
Si el prompt no es lo bastante específico, la IA tiende a adelantarse y mezclar fases por eso se aclara y se especifica.
Es fácil terminar con código que "funciona" pero no se entiende del todo a profundidad si se avanza muy rápido entre prompts sin parar a revisar cada parte.
Depende de que el desarrollador valide manualmente cada fase; la IA no garantiza que el comportamiento sea el esperado sin pruebas reales en pantalla.

Partes del código que comprendo bien: 
Las clases de las carpetas como config, core y entities las puedo comprender donde se declaran las dimensiones de la pantalla del juego los colores el fondo también la parte donde se inicializa el juego y se hace la renderización y se inicializa pygame y se representan los estados del juego como en pausa en juego o en el menú y ludo en donde estan los aspectos que serán útiles para el jugador donde se declaran las funcionalidades como la de mover a la derecha y a izquierda, restar las vidas hacer que aparezcan los obstáculos aleatorios sería parte de la funcionalidad de estas partes del desarrollo 

Partes que necesito reforzar: 
en el apartado de la carpeta screens hay unas partes que no logro entenderlas claramente que funcion hacen en cada pantalla que contiene el juego como en la parte en donde se manejan los comandos de reanudación no comprendo completamente pero por lógica del contenido que ya tiene he podido obtener deducciones.

