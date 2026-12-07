# ⚔️ Duelistas de Cuba

Aventura fan de cartas ambientada en una barriada cubana. Proyecto independiente, no oficial ni afiliado a Konami.

## Abrir y jugar
1. Abre el repositorio con GitHub Pages o ejecuta un servidor web estático en la carpeta.
2. Entra al modo historia, recibe el mazo inicial y visita al anciano del parque.
3. Usa **Constructor de mazos** para preparar entre 40 y 60 cartas (hasta 3 copias de cada una).
4. En **Biblioteca** puedes buscar cartas por nombre, tipo, efecto o ID.
5. El progreso y el mazo se guardan en el almacenamiento local del navegador.

## Duelo local entre dos dispositivos
El apartado **Duelo por LAN** usa WebRTC DataChannel y permite intercambiar una oferta y una respuesta manualmente:
- El anfitrión pulsa **Crear invitación**, copia el código y lo envía al otro jugador.
- El invitado pega el código, pulsa **Procesar código** y devuelve la respuesta.
- El anfitrión pega la respuesta y pulsa **Procesar código**.
- Ambos deben mantener la página abierta. La conectividad depende del navegador y de la red; la señalización automática, sincronización completa del tablero y reconexión todavía están pendientes. El canal de datos de esta primera entrega demuestra el enlace, no debe confundirse con un multijugador terminado.

## Base de cartas
La biblioteca usa metadatos e imágenes de [YGOPRODeck API v7](https://ygoprodeck.com/api-guide/). Se intenta cargar primero `assets/data/cards.json`, luego la API online y finalmente un conjunto de muestra si no hay conexión.

Genera el catálogo local completo con:

```bash
python scripts/sync_cards.py --output assets/data/cards.json
```

GitHub Actions ejecuta la sincronización programada y guarda el JSON como artefacto de 30 días. El archivo no se incluye automáticamente en Pages para evitar un commit gigante y mantener el repositorio ligero.

## Estado honesto del proyecto
- [x] Interfaz web adaptable a móvil.
- [x] Historia inicial con regalo de los padres y primer rival.
- [x] Duelo contra NPC con mano, campo, puntos de vida y turnos.
- [x] Constructor local de mazos y guardado de progreso.
- [x] Biblioteca y sincronizador del catálogo.
- [x] Prototipo de conexión WebRTC entre navegadores.
- [ ] Motor completo de reglas oficiales: fases, posiciones, cadenas, prioridades, invocaciones especiales y efectos individuales.
- [ ] Multijugador LAN terminado: sincronización autoritativa del duelo, selección de mazo de ambos jugadores, reconexión y pruebas reales en dos móviles.
- [ ] Historia extensa con NPCs, barrios, recompensas, tiendas y cartas desbloqueables.
- [ ] Empaquetado Android y APK probada.

La conexión LAN actual es una base técnica de señalización manual; no se presenta como un duelo multijugador funcional hasta implementar y probar la sincronización de partidas.

## Licencias y marcas
Yu-Gi-Oh!, sus nombres, cartas e ilustraciones pertenecen a sus respectivos titulares. Las imágenes y metadatos son servidos por sus fuentes originales; revisa sus condiciones de uso antes de redistribuir. No se incluyen imágenes de cartas en el repositorio. Este proyecto es un fan project no oficial.
