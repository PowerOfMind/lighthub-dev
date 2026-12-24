---
tipo: error
title: Library incompatible with React Native New Architecture
desc: Check whether a library supports React Native’s New Architecture and explore the available options for resolving incompatibility.
pkgs: expo, react-native
---
## How it shows up
- A feature that relies on a library stops working.
- The problem appears when using the New Architecture.
- The library may rely on features the interoperability layer does not support.

## Most likely causes
1. The interoperability layer is automatic, but does not support custom Shadow Nodes or concurrent features.
2. A library may be incompatible with the New Architecture.

## Fix
1. Check compatibility in [React Native Directory](https://reactnative.directory).
2. If the library is incompatible, open an issue or look for a maintained alternative.
3. Do not look for an off switch: since **React Native 0.82** and **Expo SDK 55** the New Architecture is always on and `newArchEnabled=false` no longer has any effect. Only on Expo SDK 54 or earlier can you set `newArchEnabled` to `false` to buy time, and you will have to migrate before moving to SDK 55.
4. Run `npx expo-doctor@latest`: it checks your dependencies against React Native Directory and tells you which are untested or unmaintained.

> [!NOTE] Check your version
> If an AI or a blog suggests `newArchEnabled=false` or `RCT_NEW_ARCH_ENABLED=0`, that advice predates October 2025. Check your version with `npm ls react-native expo` before applying it.

## How to verify the fix
Repeat the affected flow on the relevant platform and check the result.

Source: [New Architecture in Expo](https://docs.expo.dev/guides/new-architecture/) and [React Native 0.82](https://reactnative.dev/blog/2025/10/08/react-native-0.82).

=== esquema
# Workflow
- Inspect — identify the affected flow.
- Adjust — apply the relevant configuration or fix.
- Verify — repeat the affected flow.
=== test
? Where can library compatibility be checked?
* React Native Directory
- Only the Metro log
- The store console
! The directory lists compatibility.
? What does the interoperability layer not support?
* Custom Shadow Nodes
- Every native library
- Android configuration
! The page also mentions concurrent features.
? What can you do with an incompatible library?
* Open an issue or find a maintained alternative
- Assume the layer covers every feature
- Remove all native permissions
! Look for a maintained solution.
? Can the New Architecture be disabled on Expo SDK 55 or later?
* No, it is always on
- Yes, with newArchEnabled=false
- Yes, but only on Android
! React Native 0.82 and Expo SDK 55 removed the option.
