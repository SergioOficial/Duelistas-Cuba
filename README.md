# ⚔️ Duelistas de Cuba

Proyecto fan no oficial de aventura de cartas y duelos. La versión actual es una **demo web jugable contra NPC**, no todavía el juego final LAN ni un APK.

## Probar la demo
Abre `index.html` desde un servidor web estático (GitHub Pages, por ejemplo). En el menú:
1. **Continuar historia** para iniciar el regalo del mazo y el encuentro con el anciano.
2. **Duelo rápido vs NPC** para probar directamente el tablero.
3. **Colección de cartas** para buscar por nombre, efecto o categoría.

El primer prototipo permite robar, invocar monstruos en zonas, atacar monstruos rivales y reducir puntos de vida. Es una implementación parcial: todavía no aplica todas las reglas oficiales, cadenas, tributos, posiciones de defensa, efectos complejos ni reglas de torneo. Las magias y trampas aparecen en la mano, pero sus efectos no están implementados todavía.

## Catálogo de cartas
Fuente de metadatos: [YGOPRODeck API v7](https://ygoprodeck.com/api-guide/).
- El navegador intenta primero cargar `assets/data/cards.json`.
- Si no está disponible, intenta consultar la API en línea.
- Si tampoco hay conexión, usa un pequeño conjunto de cartas de demostración.
- Para generar la base completa local: `python scripts/sync_cards.py --output assets/data/cards.json`.
- GitHub Actions permite actualizarla y guardar el JSON como artefacto.

Las imágenes se sirven desde las direcciones incluidas en los datos; no se copian masivamente al repositorio.

## Desarrollo pendiente
- Motor completo de reglas y efectos de cartas.
- Progreso persistente, NPCs, economía, recompensas y constructor de mazos.
- Multijugador LAN real entre dispositivos (anfitrión, conexión, sincronización y reconexión).
- Empaquetado Android y APK firmada.
- Pruebas de juego en dispositivos reales.

## Automatización
El workflow **Verificar Duelistas de Cuba** comprueba sintaxis de JavaScript y Python y la estructura básica. **Actualizar base de cartas** descarga el catálogo completo y lo publica como artefacto de Actions.

## Aviso legal
Yu-Gi-Oh!, sus nombres, cartas e ilustraciones pertenecen a sus titulares. Este es un proyecto fan independiente, no oficial ni afiliado a Konami. El acceso a datos e imágenes depende de las condiciones de sus fuentes y de los derechos aplicables. Mantén cualquier material de terceros conforme a sus licencias.
