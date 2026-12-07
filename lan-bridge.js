// Este módulo solo registra el plugin cuando corre dentro de la APK Capacitor.
// En la web normal no intenta resolver el paquete nativo.
if (window.Capacitor?.isNativePlatform?.()) {
  const { registerPlugin } = await import("@capacitor/core");
  window.LocalLan = registerPlugin("LocalLan");
}
