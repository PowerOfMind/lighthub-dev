---
title: Novedades de React Native y Expo
desc: Novedades de Expo SDK 58 y React Native 0.88 y 0.89, con los cambios de iOS 27, lo que se rompe al actualizar y los pasos para hacerlo bien.
pkgs: expo, react-native, expo-router, react-native-reanimated, @shopify/flash-list
---
Revisado en diciembre de 2026. **Expo SDK 58** (15 de octubre) trae React Native **0.88** y se compila para **iOS 27**. React Native 0.89 salió el 9 de diciembre, pero si usas Expo **no la instales a mano**: espera al SDK que la incluya.

## Qué versión va con cuál
| Expo SDK | React Native | Nota |
|---|---|---|
| 58 | 0.88 | Vigente. Pide Node 22.13, 24.3 o 26 |
| 57 | 0.86 | |
| 55 | 0.83 | Primera sin arquitectura antigua |
| 54 | — | Última que permite desactivar la Nueva Arquitectura |

## Lo que merece la pena
- **Expo Router**: cargadores de datos, renderizado en servidor, middleware y **pestañas nativas** (`NativeTabs`) pasan a estables.
- **Compilaciones de Android más rápidas**: `expo-modules-core` llega precompilado. En la prueba de Expo, una compilación limpia pasó de 80 a 39 segundos.
- **Menos builds nativas**: cambiar la versión en `app.json` ya no altera la huella (`fingerprint`).
- **Widgets en Android** con `expo-widgets`, y plegables con `expo-hinge`.
- **Siri y Apple Intelligence** con `expo-app-intents` (alfa: para probar).
- **Túnel propio** en `npx expo start --tunnel`, sin `@expo/ngrok`. Hay que iniciar sesión en Expo.

## Qué se rompe al pasar a SDK 58
| Cambio | Qué hacer |
|---|---|
| iOS 27 exige el ciclo de vida por escenas | Automático con prebuild. Si editas `AppDelegate.swift`, lee la guía de migración |
| Las apps de iPhone pasan a ser redimensionables | `lockAsync` puede no bloquear la orientación: revisa pantallas fijas |
| **R8 activado** en versiones finales de Android | Prueba la versión de producción. Si una librería usa reflexión, añade reglas de ProGuard |
| Los proyectos con Expo Router usan `web.output: "server"` | Si publicas web en alojamiento estático, pon `"static"` |
| `File.write()` es asíncrono | `await file.write(...)` o `writeSync()` |
| `NODE_ENV=test npx expo start` se ignora | Expo CLI decide el modo y carga `.env.development` |
| Las notificaciones se muestran con la app abierta | Si no lo quieres, configúralo en `setNotificationHandler` |
| `InteractionManager` eliminado | `requestIdleCallback` |
| `StatusBar` sin `backgroundColor` ni `translucent` | Quita esas propiedades |
| Importar de `react-native/Libraries/*` da error de tipos | Importa de `react-native` |

## Cómo actualizar
```bash
npx expo install expo@^58.0.0 --fix
npx expo-doctor@latest
```
1. Sube de SDK en SDK, sin saltos, con un commit por cada uno.
2. Si usas prebuild, borra `ios` y `android` solo si los genera Expo y no tienes cambios propios dentro.
3. Crea una development build nueva: la anterior no sirve.
4. Prueba en un móvil real la versión **de producción** de Android, por R8.

> [!WARN] Mira tus librerías antes
> `react-native-reanimated` 4.9 declara compatibilidad con React Native 0.87 a 0.89. `expo-doctor` contrasta el resto. Una sola librería nativa sin mantenimiento puede bloquear toda la actualización.

## Si no usas Expo: React Native 0.89
Añade tú mismo `@react-native/community-cli-plugin` a `devDependencies` (ya no se detecta solo) y usa la CLI de la comunidad 21.x. `unstable_batchedUpdates` queda obsoleto.

> [!AI] Con IA
> Di «Expo SDK 58, React Native 0.88, Expo Router, Nueva Arquitectura». Si te propone `newArchEnabled=false`, `expo-av`, `InteractionManager` o `StatusBar backgroundColor`, está usando documentación antigua.

Fuente: [Expo SDK 58](https://expo.dev/changelog/sdk-58), [cambios de React Native](https://github.com/facebook/react-native/blob/main/CHANGELOG.md) y [Nueva Arquitectura](https://docs.expo.dev/guides/new-architecture/).

=== esquema
# Versiones
- Expo SDK 58 — React Native 0.88 e iOS 27.
- React Native 0.89 — con Expo, espera a su SDK.
# Vigila
- R8 — prueba la versión de producción en Android.
- web.output — ahora «server» por defecto.
- Escenas de iOS — afecta si tocas AppDelegate.
# Orden
- Un SDK cada vez — expo install --fix, expo-doctor y build nueva.
=== test
? Usas Expo SDK 58 y sale React Native 0.89. ¿Qué haces?
- Instalarla con npm install react-native@latest
* Esperar al SDK de Expo que la incluya
- Desactivar la Nueva Arquitectura
! Cada SDK está probado con una versión concreta.
? La app funciona en desarrollo y se cierra en la versión final de Android. ¿Qué sospechas?
* R8 ha eliminado código que una librería usa por reflexión
- Falta Expo Go
- El túnel está desactivado
! SDK 58 activa R8 por defecto; añade reglas de ProGuard.
? Publicas la web de Expo Router en alojamiento estático y deja de funcionar. ¿Qué cambió?
- React Native Web desapareció
- Hay que usar ngrok
* web.output vale «server» si no lo indicas
! Ponlo a «static» en la configuración.
