# Traffic Dodge - Requisitos del Proyecto (requirements.md)

Este documento detalla los objetivos, el alcance, los requisitos funcionales y no funcionales, los criterios de aceptación y la definición del Producto Mínimo Viable (MVP) para el videojuego "Traffic Dodge".

---

## 1. Objetivo del Proyecto
Desarrollar un videojuego arcade 2D en Python utilizando la biblioteca **Pygame**, donde el jugador controla un coche que esquiva el tráfico en una autopista de carriles definidos. El juego busca ofrecer una experiencia fluida, visualmente agradable y con una dificultad progresiva que enganche al usuario.

## 2. Alcance
El juego abarcará:
- Un sistema de juego principal en una carretera de 3 carriles con scroll vertical (efecto de movimiento).
- Control del vehículo mediante teclado.
- Detección precisa de colisiones entre el vehículo del jugador y el tráfico.
- Un HUD (Heads-Up Display) en pantalla para visualizar las vidas y la puntuación por tiempo.
- Menús funcionales (Inicio, Pausa y Game Over).
- Aumento gradual de la dificultad a medida que pasa el tiempo.
- Arquitectura modular limpia estructurada en carpetas específicas para facilitar el mantenimiento y la extensibilidad.

---

## 3. Requisitos Funcionales (RF)

| ID | Nombre | Descripción |
| :--- | :--- | :--- |
| **RF-01** | Control del Coche | El jugador debe poder mover el coche lateralmente entre los carriles definidos utilizando las teclas de dirección (`FLECHA IZQUIERDA` / `FLECHA DERECHA`) o las teclas `A` / `D`. |
| **RF-02** | Movimiento Fluido / Transición | El cambio de carril puede ser instantáneo o tener una transición de movimiento lateral suave que garantice un control ágil. |
| **RF-03** | Generación de Tráfico | El sistema generará coches de tráfico (obstáculos) en la parte superior de la pantalla en carriles elegidos al azar, los cuales se desplazarán hacia abajo. |
| **RF-04** | Sistema de Vidas | El jugador iniciará con un contador de 3 vidas. Cada colisión con un coche de tráfico restará 1 vida y proporcionará un breve periodo de inmunidad (parpadeo visual). |
| **RF-05** | Puntuación por Tiempo | La puntuación incrementará automáticamente a razón de 10 puntos por cada segundo que el jugador sobreviva en la carretera. |
| **RF-06** | Dificultad Progresiva | La velocidad de bajada de los coches de tráfico y la frecuencia de aparición (spawn rate) aumentarán gradualmente en intervalos de tiempo establecidos (ej. cada 10 segundos). |
| **RF-07** | Pantalla de Inicio | Menú de bienvenida que muestre el título "Traffic Dodge", instrucciones del juego y una opción o tecla para iniciar la partida. |
| **RF-08** | Pantalla de Pausa | Permite suspender temporalmente el juego presionando la tecla `ESC` o `P`, deteniendo el avance del tráfico, el tiempo y la puntuación. |
| **RF-09** | Pantalla de Game Over | Se mostrará al perder todas las vidas. Debe indicar la puntuación final obtenida y permitir al jugador reiniciar la partida (`R`) o volver al menú principal (`M`). |
| **RF-10** | Detección de Colisiones | Detección exacta de solapamiento entre la caja de colisión (hitbox) del coche del jugador y la de cualquier coche enemigo activo. |

---

## 4. Requisitos No Funcionales (RNF)

| ID | Categoría | Descripción |
| :--- | :--- | :--- |
| **RNF-01** | Rendimiento | El juego debe ejecutarse a una tasa constante de 60 FPS (cuadros por segundo) sin tirones en el renderizado. |
| **RNF-02** | Modularidad | El código fuente debe estar estructurado bajo una arquitectura limpia y modular de directorios (`config/`, `core/`, `entities/`, `screens/`). |
| **RNF-03** | Portabilidad | Ejecutable en entornos Windows, macOS y Linux con soporte para Python 3.8+ y Pygame. |
| **RNF-04** | Usabilidad | Controles intuitivos y HUD visible que contraste con el fondo de la carretera. |
| **RNF-05** | Estética Visual | Paleta de colores cuidada, uso de tipografías modernas y animaciones sencillas (parpadeo de inmunidad, movimiento de carretera). |

---

## 5. Criterios de Aceptación (CA)

- **CA-01 (Sobre RF-01 y RF-02):** El coche del jugador no debe salirse bajo ninguna circunstancia de los límites laterales de la carretera (carriles extremos izquierdo y derecho).
- **CA-02 (Sobre RF-04 y RF-10):** Al colisionar con un coche enemigo, la vida debe decrecer en exactamente 1 unidad. El jugador debe parpadear y ser inmune a colisiones durante 1.5 segundos para evitar perder múltiples vidas por un mismo obstáculo.
- **CA-03 (Sobre RF-05):** La puntuación debe detenerse cuando el juego esté pausado o en la pantalla de Game Over. Solo acumula puntos mientras el estado del juego sea activamente "Jugando".
- **CA-04 (Sobre RF-06):** El incremento de la velocidad de los coches de tráfico no debe superar un límite de velocidad máxima (ej. 15 píxeles/frame) para asegurar que el juego sea humanamente posible de jugar en niveles altos.
- **CA-05 (Sobre RF-09):** La pantalla de Game Over debe registrar y mostrar la puntuación total de forma persistente hasta que el jugador decida reiniciar la partida.

---

## 6. Producto Mínimo Viable (MVP)
Para validar la jugabilidad básica de "Traffic Dodge", el MVP contendrá:
1. Una ventana de juego a 60 FPS con carretera y 3 carriles definidos.
2. Un coche del jugador controlable horizontalmente en los carriles.
3. Generación continua de coches enemigos (un único modelo/color) que descienden a velocidad fija.
4. Detección básica de colisiones (caja delimitadora de Pygame).
5. HUD en pantalla que muestre: **Vidas (3)** y **Puntuación (Tiempo transcurrido)**.
6. Pantalla de fin de juego (Game Over) simple que detenga el bucle y permita reiniciar con la tecla `R`.
