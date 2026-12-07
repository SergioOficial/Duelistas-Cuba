# ⚔️ Duelistas de Cuba

Juego de cartas y aventura RPG inspirado en los duelos clásicos de Yu-Gi-Oh!, pensado inicialmente para partidas privadas entre amigos.

## Estado
🚧 Desarrollo inicial. La primera entrega prepara la interfaz de colección y el sistema de importación de la base de cartas.

## Características previstas
- Modo historia individual con progreso, NPCs, recompensas y mazos distintos.
- Colección y constructor de mazos.
- Duelos por red local Wi-Fi/LAN, sin Internet durante la partida.
- Reglas de duelo por fases, zonas, invocaciones, cadenas y puntos de vida.
- APK Android compilada mediante GitHub Actions.

## Base de cartas
El proyecto usa como fuente de metadatos la API pública de [YGOPRODeck](https://ygoprodeck.com/api-guide/). El importador obtiene el catálogo completo y genera un JSON local, organizado por categorías para que la aplicación pueda buscar sin consultar la API en cada pantalla.

### Descargar la base local
Requiere Python 3.10 o superior:

```bash
python scripts/sync_cards.py --output assets/data/cards.json
```

Para actualizarla, vuelve a ejecutar el mismo comando. El script respeta la API: descarga el catálogo en una sola petición, valida la respuesta y guarda una copia local.

Las ilustraciones se mantienen referenciadas en los datos. No se descargan en masa por defecto; el proyecto debe almacenar localmente solo las imágenes que realmente utilice y respetar las condiciones de la fuente.

## Clasificación
El importador separa las cartas en:
- Monstruos normales y de efecto.
- Fusión, Sincronía, Xyz, Péndulo, Enlace y Ritual.
- Magias.
- Trampas.
- Otras cartas y tipos especiales.

También conserva atributo, raza/tipo, nivel/rango, ATK, DEF, arquetipo, descripción, ID y variantes de ilustración cuando están disponibles.

## Aviso
Proyecto fan no oficial, sin afiliación ni respaldo de Konami o YGOPRODeck. Yu-Gi-Oh!, sus cartas, nombres e ilustraciones pertenecen a sus respectivos titulares. La disponibilidad de datos e imágenes depende de sus fuentes y condiciones de uso.
