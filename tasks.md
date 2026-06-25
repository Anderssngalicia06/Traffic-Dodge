# Traffic Dodge - Plan de Trabajo y Tareas (tasks.md)

Este documento detalla el desglose de tareas, prioridades, orden de implementación sugerido y una lista de verificación (checklist) para el desarrollo de "Traffic Dodge".

---

## 1. Desglose de Tareas (TSK)

| ID | Tarea | Requisito | Sección de Diseño | Prioridad | Tipo | Criterios de Aceptación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TSK-01** | **Estructura base de carpetas y settings** | RNF-02, RNF-03 | 1. Arquitectura, 3. Configuración | **Alta** | Arquitectura | Directorios creados (`config`, `core`, `entities`, `screens`). Configurado el archivo `settings.py` con constantes base de pantalla, carriles y colores. |
| **TSK-02** | **Inicialización de Ventana y Game Loop** | RNF-01 | 7. Estructura del Loop | **Alta** | Arquitectura | Ejecutar `main.py` abre una ventana de `480x640` píxeles a `60 FPS` estables que se cierra correctamente al pulsar la `X`. |
| **TSK-03** | **Coche del Jugador y Movimiento Lateral** | RF-01 | 5.1 PlayerCar | **Alta** | Feature / Entidad | Instanciar un coche en el carril central que cambia instantáneamente de carril (0, 1, 2) usando `IZQ/DER` o `A/D`, limitando el movimiento para no salir de la pantalla. |
| **TSK-04** | **Movimiento Lateral Suave (Interpolación)** | RF-02 | 5.1 PlayerCar | **Media** | Feature / Pulido | El cambio de carril no es instantáneo; el coche se desplaza suavemente por el eje X hacia `target_x` usando interpolación lineal (Lerp) o velocidad constante. |
| **TSK-05** | **Generación y Descenso de Obstáculos** | RF-03 | 5.2 TrafficCar | **Alta** | Feature / Entidad | Spawner que crea instancias de `TrafficCar` en carriles aleatorios sobre el límite superior. Los coches bajan a velocidad constante y son eliminados al salir del límite inferior. |
| **TSK-06** | **Sistema de Colisiones, Inmunidad y Vidas** | RF-04, RF-10 | 5.1 & 5.2 (Física) | **Alta** | Mecánica / Lógica | Al colisionar el jugador y el tráfico, disminuye el contador de vidas. Se activa inmunidad visual (parpadeo) por 1.5s donde el jugador es intocable. |
| **TSK-07** | **HUD de Puntuación por Tiempo y Vidas** | RF-05 | 4.3 HUD de GameScreen | **Media** | Feature / UI | Mostrar en la parte superior el conteo de vidas (iconos o texto) y la puntuación. La puntuación suma `+10` puntos por segundo de forma continua. |
| **TSK-08** | **Máquina de Estados de Pantallas** | RF-07, RF-08, RF-09 | 2. Diagrama, 4. Pantallas | **Alta** | Arquitectura | Implementar las transiciones de pantalla: Inicio (`Menu`) -> Juego (`Playing`) -> Pausa (`Paused`) / Fin de Juego (`GameOver`). |
| **TSK-09** | **Dificultad Progresiva** | RF-06 | 6. Dificultad Progresiva | **Media** | Lógica de Juego | Cada 10s aumenta la velocidad del tráfico y cada 15s se reduce el intervalo del spawner según las fórmulas de escala progresiva. |
| **TSK-10** | **Scroll de Carretera y Estética Visual** | RNF-04, RNF-05 | 3. Settings, 4.3 GameScreen | **Baja** | Diseño / Pulido | Renderizar líneas de carril en movimiento vertical para simular velocidad en la carretera. Diferenciar el color de los coches de tráfico de forma aleatoria. |

---

## 2. Orden de Implementación Sugerido (Fases)

### Fase 1: Cimientos y Bucle Principal (Prioridad Alta)
1. **TSK-01 (Estructura):** Crear carpetas, inicializar archivos con constantes de pantalla, velocidad inicial, carriles y colores.
2. **TSK-02 (Game Loop):** Desarrollar la clase `Game` básica en `core/game.py` con inicialización de Pygame y limitador de FPS (`clock.tick`).
3. **TSK-08 (Gestor de Pantallas - Inicial):** Crear la clase abstracta `BaseScreen` y una versión básica de `MenuScreen` y `GameScreen` para alternar entre ellas usando la tecla `ENTER`.

### Fase 2: Jugabilidad Básica (Prioridad Alta)
4. **TSK-03 (PlayerCar):** Desarrollar la entidad del jugador en `entities/player.py` con movimiento discreto entre carriles.
5. **TSK-05 (TrafficCar):** Implementar la lógica del tráfico en `entities/traffic.py` y el generador de coches en `GameScreen`.
6. **TSK-06 (Colisiones y Vidas):** Lógica de colisión mediante rectángulos delimitadores (`colliderect`). Reducir vidas y aplicar parpadeo de invencibilidad.

### Fase 3: Refinamiento de Mecánicas y HUD (Prioridad Media)
7. **TSK-04 (Movimiento Suave):** Reemplazar el cambio de carril instantáneo con un desplazamiento progresivo fluido en el eje X.
8. **TSK-07 (HUD):** Añadir marcador de puntuación por tiempo y visualización de vidas en el HUD de `GameScreen`.
9. **TSK-09 (Dificultad):** Programar el temporizador que incrementa la velocidad de caída y disminuye el retardo de generación del tráfico.

### Fase 4: Flujo Completo y Pulido (Prioridad Media/Baja)
10. **TSK-08 (Pausa y GameOver):** Diseñar y conectar las pantallas de pausa (`PauseScreen`) y fin de juego (`GameOverScreen`).
11. **TSK-10 (Pulido Estético):** Crear el efecto de scroll de carretera con líneas que bajan continuamente. Añadir variedad cromática a los coches enemigos.

---

## 3. Checklist de Progreso

### Fase 1: Arquitectura y Ventana
- [ ] Directorios creados según el esquema SDD.
- [ ] Variables y colores configurados en `config/settings.py`.
- [ ] Ventana de Pygame abre a resolución nativa y corre a 60 FPS estables.
- [ ] Clase `BaseScreen` creada e implementada en pantallas base.

### Fase 2: Mecánicas Núcleo
- [ ] Coche del jugador se renderiza y respeta los límites de la carretera.
- [ ] Controles de teclado mueven al coche hacia los carriles izquierdo, central y derecho.
- [ ] Movimiento suavizado e interpolado en el cambio de carril.
- [ ] El tráfico se genera en carriles aleatorios sin encabalgarse insalvablemente.
- [ ] Detección de colisiones e inmunidad por parpadeo funcional.

### Fase 3: HUD y Progreso
- [ ] La puntuación suma de forma continua durante el gameplay activo.
- [ ] El HUD muestra las vidas restantes y la puntuación de forma legible.
- [ ] La velocidad del tráfico aumenta tras pasar intervalos de tiempo (ej. cada 10s).
- [ ] El spawn de coches se vuelve más agresivo a medida que avanza el tiempo.

### Fase 4: Ciclo Completo de Juego
- [ ] Menú de inicio funcional que arranca el juego con la tecla ENTER.
- [ ] Pantalla de pausa congela el tráfico, la puntuación y el temporizador.
- [ ] Pantalla de Game Over aparece exactamente al llegar a 0 vidas.
- [ ] Permite reiniciar el juego (`R`) y reiniciar los contadores de vidas, puntos y dificultad.
- [ ] Fondo en movimiento (scroll vertical de carretera) implementado.
- [ ] Coches enemigos con variaciones de color y diseño.
