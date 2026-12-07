# ⚔️ Duelistas de Cuba

Aventura fan de cartas ambientada en una barriada cubana. Proyecto independiente, no oficial ni afiliado a Konami.

## Jugar
1. Publica el repositorio con GitHub Pages (Settings → Pages → Deploy from a branch → main → /root).
2. Abre la web con HTTPS. Entra en **Modo historia** o inicia un **Duelo contra NPC**.
3. En el constructor prepara un mazo de 40 a 60 cartas, con un máximo de 3 copias por carta.
4. En el duelo, toca una carta de tu mano para jugarla. Los monstruos se invocan en el campo; toca uno de tus monstruos y luego uno rival para atacar. Roba una vez por turno y termina el turno para que juegue el NPC.
5. El progreso y el mazo se guardan en el navegador del dispositivo.

## Funciones incluidas
- Historia inicial: regalo de tus padres, barriada y duelo con el anciano.
- Biblioteca con búsqueda y filtros por tipo.
- Constructor de mazos y guardado local.
- Duelo individual contra NPC con puntos de vida, robo, invocación normal, tributos básicos, ataques, cementerio y algunos efectos automatizados.
- Agujero Trampa se activa automáticamente ante una invocación rival que cumpla su condición.
- Aplicación web instalable y caché del menú/archivos principales para abrir la interfaz sin conexión después de la primera visita.

## Limitaciones importantes
Este proyecto ya permite jugar una partida individual básica, pero todavía **no es una implementación completa de las reglas oficiales de Yu-Gi-Oh!**. No están implementados todos los efectos, fases, cadenas, prioridades, posiciones de batalla/defensa, invocaciones especiales, cartas de Extra Deck ni el comportamiento completo de trampas.

**Duelo por LAN:** la pantalla permite intercambiar señalización WebRTC, pero todavía no sincroniza las acciones ni el estado de un duelo entre los dos dispositivos. Por tanto, no debe anunciarse como multijugador terminado.

La campaña actual es una introducción corta con un primer rival; faltan más barrios, NPC, recompensas y progresión.

## Base de cartas
La biblioteca intenta cargar primero `assets/data/cards.json`, luego la API de [YGOPRODeck](https://ygoprodeck.com/api-guide/) y, si no hay conexión, usa un conjunto de muestra. Ejecuta:

```bash
python scripts/sync_cards.py --output assets/data/cards.json
```

El workflow programado descarga el catálogo completo como artefacto de GitHub Actions. El artefacto no se publica automáticamente en GitHub Pages.

## Verificación
GitHub Actions comprueba sintaxis de JavaScript/Python y estructura del proyecto. Un workflow verde no sustituye las pruebas reales en navegador y en dos móviles.

## Créditos y marcas
Yu-Gi-Oh!, sus nombres, cartas e ilustraciones pertenecen a sus respectivos titulares. Las imágenes y metadatos de cartas se obtienen de sus fuentes originales; consulta sus condiciones antes de redistribuir. Este es un proyecto fan no oficial.
