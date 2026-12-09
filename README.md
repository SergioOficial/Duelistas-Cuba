# ⚔️ Duelistas de Cuba

Aventura fan de cartas ambientada en una barriada cubana. Proyecto independiente, no oficial ni afiliado a Konami.

## Presentación

La portada incluye el SVG original **SERGIO DEV** reutilizado desde [CubaLife-Simulator](https://github.com/SergioOficial/CubaLife-Simulator), en `assets/sergio-dev.svg`. Se conserva el arte original y se muestra como presentación del estudio.

## 📲 Instalar en Android

<a href="https://github.com/SergioOficial/Duelistas-Cuba/releases/download/v1.0.1-beta/Duelistas-de-Cuba.apk"><img src="https://img.shields.io/badge/⬇️_DESCARGAR_APK-Instalar_en_Android-28a745?style=for-the-badge&logo=android&logoColor=white" alt="Descargar e instalar Duelistas de Cuba para Android"></a>

**[⬇️ DESCARGAR DUELISTAS DE CUBA (APK)](https://github.com/SergioOficial/Duelistas-Cuba/releases/download/v1.0.1-beta/Duelistas-de-Cuba.apk)**

También puedes consultar [todas las versiones y sus archivos](https://github.com/SergioOficial/Duelistas-Cuba/releases). Esta es una beta de depuración: Android puede pedirte autorización para instalar aplicaciones descargadas desde el navegador.

## Jugar en la web
1. Publica el repositorio con GitHub Pages (Settings → Pages → Deploy from a branch → main → /root).
2. Abre la web con HTTPS. Entra en **Modo historia** o inicia un **Duelo contra NPC**.
3. En el constructor prepara un mazo de 40 a 60 cartas, con un máximo de 3 copias por carta.
4. En el duelo, toca una carta de tu mano para jugarla. Los monstruos se invocan en el campo; toca uno de tus monstruos y luego uno rival para atacar. Roba una vez por turno y termina el turno para que juegue el NPC.
5. El progreso y el mazo se guardan en el navegador del dispositivo.

## Primer APK Android

El workflow **Android APK - Primer lanzamiento** genera una APK instalable mediante GitHub Actions usando Capacitor y Android SDK.

1. Abre la pestaña **Actions** del repositorio.
2. Selecciona **Android APK - Primer lanzamiento**.
3. Pulsa **Run workflow** en la rama `main`.
4. Al terminar, la ejecución guarda el archivo `Duelistas-de-Cuba.apk` como artefacto y publica la primera versión beta `v1.0.1-beta` en **Releases**.
5. Descarga `Duelistas-de-Cuba.apk` desde esa publicación e instálala en Android permitiendo la instalación desde esa fuente.

También se compila automáticamente cuando se publica una etiqueta `v*`. Esta primera APK es de depuración para pruebas; no usa todavía una clave privada de firma de producción. No la distribuyas como versión estable.

[Ver compilaciones de Android](https://github.com/SergioOficial/Duelistas-Cuba/actions) · [Ver lanzamientos](https://github.com/SergioOficial/Duelistas-Cuba/releases)

## Funciones incluidas
- Campaña ampliada: regalo inicial, parque, cancha, rival del barrio y preparación del torneo. Los capítulos nuevos ya están integrados, pero varios encuentros reutilizan el motor de duelo actual.
- Biblioteca con búsqueda y filtros por tipo; las descripciones se traducen al español al abrir cada carta cuando el servicio de traducción está disponible. Las imágenes originales se mantienen.
- Constructor de mazos y guardado local.
- Duelo individual contra NPC con campo ampliado, puntos de vida, robo, invocación normal, tributos básicos, ataques por turno, cementerio y efectos automatizados parciales. Incluye tutorial interactivo dentro de una partida.
- Aplicación web instalable y caché del menú/archivos principales para abrir la interfaz sin conexión después de la primera visita.
- APK Android generada por Actions.

## Limitaciones importantes
Este proyecto ya permite jugar una partida individual básica, pero todavía **no es una implementación completa de las reglas oficiales de Yu-Gi-Oh!**. No están implementados todos los efectos, fases, cadenas, prioridades, posiciones de batalla/defensa, invocaciones especiales, cartas de Extra Deck ni el comportamiento completo de trampas.

**Duelo PvP por LAN (beta):** en dos APK Android conectadas al mismo router o punto de acceso Wi-Fi, el anfitrión abre el puerto 43123 y comparte su IP; el invitado introduce IP y puerto. Al conectarse, el anfitrión puede iniciar el duelo. El anfitrión mantiene el estado autoritativo y sincroniza manos, mazos, campos, puntos de vida, robos, invocaciones normales de monstruos, ataques y turnos. Esta primera integración LAN usa el motor simplificado del proyecto: no incluye todos los efectos de cartas ni todas las reglas oficiales. La comunicación debe probarse en dos móviles reales; la verificación automatizada no confirma por sí sola la compatibilidad de cada router.

La campaña tiene ahora más capítulos narrativos, pero aún faltan barrios explorables, NPC con mazos y diálogos propios, recompensas reales y progresión persistente. El primer APK es una beta de prueba, no una versión final.

## Base de cartas
La APK Android incorpora `assets/data/cards.json`: el workflow descarga el catálogo completo de YGOPRODeck durante la compilación y lo empaqueta dentro de la aplicación. Así, la biblioteca no necesita descargar el catálogo al abrirse. Las ilustraciones conservan sus direcciones de origen y pueden necesitar conexión la primera vez. La versión web intenta cargar el archivo local si está publicado; de lo contrario usa la API y un conjunto de muestra. Ejecuta:

```bash
python scripts/sync_cards.py --output assets/data/cards.json
```

El workflow Android incluye la base JSON dentro de la APK y conserva una copia en caché para no volver a descargarla en cada compilación. Las cartas siguen disponibles sin conexión; las imágenes externas pueden necesitar Internet.

## Sistema de parches
La aplicación consulta `patches/manifest.json` al iniciar y permite buscar actualizaciones desde **Descargas → Actualizaciones y parches**. Los paquetes JSON se guardan en el dispositivo y pueden añadir avisos y contenido sin reinstalar la APK. Si no hay conexión, se conservan los parches ya descargados.

Identificador Android: `com.sergiodev.YuGiOhCU`.

## Verificación
GitHub Actions comprueba sintaxis de JavaScript/Python y estructura del proyecto. Un workflow verde no sustituye las pruebas reales en navegador y en dos móviles.

## Créditos y marcas
Yu-Gi-Oh!, sus nombres, cartas e ilustraciones pertenecen a sus respectivos titulares. Las imágenes y metadatos de cartas se obtienen de sus fuentes originales; consulta sus condiciones antes de redistribuir. Este es un proyecto fan no oficial.
