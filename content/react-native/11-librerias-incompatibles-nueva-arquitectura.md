---
tipo: error
title: Librería incompatible con la Nueva Arquitectura de React Native
desc: Comprueba la compatibilidad de una librería con la Nueva Arquitectura de React Native y conoce las opciones para resolver el problema.
pkgs: expo, react-native
---
## Cómo se manifiesta
- Una función que depende de una librería deja de funcionar.
- El problema aparece al usar la Nueva Arquitectura.
- La librería puede depender de funciones que la capa de interoperabilidad no cubre.

## Causas más probables
1. La capa de interoperabilidad es automática, pero no admite Shadow Nodes personalizados ni funciones concurrentes.
2. Una librería puede no ser compatible con la Nueva Arquitectura.

## Arreglo
1. Comprueba la compatibilidad en [React Native Directory](https://reactnative.directory).
2. Si no es compatible, abre una incidencia o busca una alternativa mantenida.
3. No busques cómo desactivarla: desde **React Native 0.82** y **Expo SDK 55** la Nueva Arquitectura está siempre activa y `newArchEnabled=false` ya no tiene efecto. Solo si sigues en Expo SDK 54 o anterior puedes poner `newArchEnabled` a `false` para ganar tiempo, y tendrás que migrar antes de subir a SDK 55.
4. Ejecuta `npx expo-doctor@latest`: contrasta tus dependencias con React Native Directory y te dice cuáles no están probadas o mantenidas.

> [!NOTE] Comprueba tu versión
> Si una IA o un blog te propone `newArchEnabled=false` o `RCT_NEW_ARCH_ENABLED=0`, es un consejo anterior a octubre de 2025. Mira tu versión con `npm ls react-native expo` antes de aplicarlo.

## Cómo comprobar que está arreglado
Repite el flujo afectado en la plataforma correspondiente y comprueba el resultado.

Fuente: [Nueva Arquitectura en Expo](https://docs.expo.dev/guides/new-architecture/) y [React Native 0.82](https://reactnative.dev/blog/2025/10/08/react-native-0.82).

=== esquema
# Proceso
- Identificar — localizar el flujo afectado.
- Ajustar — aplicar la configuración o corrección pertinente.
- Comprobar — repetir el flujo afectado.
=== test
? ¿Dónde se comprueba la compatibilidad de una librería?
* En React Native Directory
- En el registro de Metro exclusivamente
- En la consola de la tienda
! El directorio permite consultar compatibilidad.
? ¿Qué no admite la capa de interoperabilidad?
* Shadow Nodes personalizados
- Todas las librerías nativas
- La configuración de Android
! La página también menciona funciones concurrentes.
? ¿Qué hacer ante una librería incompatible?
* Abrir una incidencia o buscar una alternativa mantenida
- Suponer que la capa cubre todas sus funciones
- Eliminar todos los permisos nativos
! Busca una solución mantenida.
? ¿Se puede desactivar la Nueva Arquitectura en Expo SDK 55 o posterior?
* No, está siempre activa
- Sí, con newArchEnabled=false
- Sí, pero solo en Android
! React Native 0.82 y Expo SDK 55 eliminaron la opción.
