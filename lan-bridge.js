import { registerPlugin } from "@capacitor/core";
// Registra el plugin nativo LocalLan para que la interfaz pueda invocarlo desde la WebView.
window.LocalLan = registerPlugin("LocalLan");
