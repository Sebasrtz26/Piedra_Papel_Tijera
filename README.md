# Piedra, Papel o Tijera

## Integrantes
- Sebastian Logroño

**Proyecto Integrador:** 
El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

## Fecha
- 10-15-2026
  
## Aplicación usada para el desarrollo de la aplicacion
Visual Studio Code, lenguaje python versión: 3.13

## Objetivo del sistema
Desarrollar una aplicación interactiva en Python respaldada por diagramas de casos de uso, diagrama de flujo, flujograma en Raptor y arquitectura en capas, aplicando los fundamentos de resolución de problemas, manejo de datos, lógica condicional/repetitiva y estructuras de datos vistos en las cuatro unidades del curso.

## Limitaciones
- **Interfaz por consola:** funciona únicamente en modo texto, sin interfaz gráfica ni entorno web.
- **Sin persistencia de datos:** los marcadores: `victorias`, `derrotas`, `empates` y el historial de partidas se almacenan solo en memoria durante la ejecución y se pierden al cerrar el programa.
- **Modo de un solo jugador:** solo permite jugar contra la computadora, sin modo multijugador en red o local.
- **Reglas clásicas y entrada exacta por palabra:** se limita a las tres jugadas tradicionales `piedra`, `papel`, `tijera` y requiere escribir el nombre completo de la opción o de continuación (`si` / `no`), sin atajos.
 
##  Descripción de funcionalidades
-**Menú y selección de jugada:** 
Muestra las opciones disponibles: `piedra`, `papel`, `tijera`. Y solicita la elección del usuario normalizando el texto (`.lower()').
- **Validación de entrada:** 
Verifica mediante un ciclo `while` que la opción ingresada sea válida y solicita repetirla en caso contrario.
- **Jugada aleatoria de la computadora:** 
Selecciona de forma aleatoria una jugada (`random.choice`) y la muestra en pantalla.
- **Evaluación de resultados y marcador:**
- Determina empate, victoria o derrota usando `if`, `elif` y `else`, actualizando los contadores acumulados `victorias`, `derrotas`, `empates`.
- **Repetición y cierre:** 
Permite jugar múltiples rondas según la respuesta del usuario (`si` / `no`) y muestra el resumen final de resultados al terminar.
