---
title: What's new in React Native and Expo
desc: What's new in Expo SDK 58 and React Native 0.88 and 0.89, with the iOS 27 changes, what breaks when you upgrade and the steps to do it well.
pkgs: expo, react-native, expo-router, react-native-reanimated, @shopify/flash-list
---
Reviewed in December 2026. **Expo SDK 58** (15 October) ships React Native **0.88** and is built for **iOS 27**. React Native 0.89 came out on 9 December, but if you use Expo **do not install it by hand**: wait for the SDK that includes it.

## Which version goes with which
| Expo SDK | React Native | Note |
|---|---|---|
| 58 | 0.88 | Current. Needs Node 22.13, 24.3 or 26 |
| 57 | 0.86 | |
| 55 | 0.83 | First one without the old architecture |
| 54 | — | Last one that lets you turn the New Architecture off |

## What is worth it
- **Expo Router**: data loaders, server rendering, middleware and **native tabs** (`NativeTabs`) are now stable.
- **Faster Android builds**: `expo-modules-core` ships precompiled. In Expo's test, a clean build went from 80 to 39 seconds.
- **Fewer native builds**: changing the version in `app.json` no longer changes the fingerprint.
- **Android widgets** with `expo-widgets`, and foldables with `expo-hinge`.
- **Siri and Apple Intelligence** with `expo-app-intents` (alpha: for experimenting).
- **Its own tunnel** in `npx expo start --tunnel`, without `@expo/ngrok`. You need to be signed in to Expo.

## What breaks when moving to SDK 58
| Change | What to do |
|---|---|
| iOS 27 requires the scene-based life cycle | Automatic with prebuild. If you edit `AppDelegate.swift`, read the migration guide |
| iPhone apps become resizable | `lockAsync` may not lock orientation: review fixed screens |
| **R8 enabled** in Android release builds | Test the production build. If a library uses reflection, add ProGuard rules |
| Expo Router projects use `web.output: "server"` | If you publish web on static hosting, set `"static"` |
| `File.write()` is asynchronous | `await file.write(...)` or `writeSync()` |
| `NODE_ENV=test npx expo start` is ignored | Expo CLI decides the mode and loads `.env.development` |
| Notifications show while the app is open | If you do not want that, set it in `setNotificationHandler` |
| `InteractionManager` removed | `requestIdleCallback` |
| `StatusBar` without `backgroundColor` or `translucent` | Remove those props |
| Importing from `react-native/Libraries/*` is a type error | Import from `react-native` |

## How to upgrade
```bash
npx expo install expo@^58.0.0 --fix
npx expo-doctor@latest
```
1. Go SDK by SDK, no jumps, with one commit for each.
2. If you use prebuild, delete `ios` and `android` only if Expo generates them and you have no changes of your own inside.
3. Create a new development build: the old one will not do.
4. Test the Android **production** build on a real phone, because of R8.

> [!WARN] Check your libraries first
> `react-native-reanimated` 4.9 declares support for React Native 0.87 to 0.89. `expo-doctor` checks the rest. A single unmaintained native library can block the whole upgrade.

## If you do not use Expo: React Native 0.89
Add `@react-native/community-cli-plugin` to `devDependencies` yourself (it is no longer auto-detected) and use the community CLI 21.x. `unstable_batchedUpdates` is deprecated.

> [!AI] With AI
> Say "Expo SDK 58, React Native 0.88, Expo Router, New Architecture". If it suggests `newArchEnabled=false`, `expo-av`, `InteractionManager` or `StatusBar backgroundColor`, it is using old documentation.

Source: [Expo SDK 58](https://expo.dev/changelog/sdk-58), [React Native changelog](https://github.com/facebook/react-native/blob/main/CHANGELOG.md) and [New Architecture](https://docs.expo.dev/guides/new-architecture/).

=== esquema
# Versions
- Expo SDK 58 — React Native 0.88 and iOS 27.
- React Native 0.89 — with Expo, wait for its SDK.
# Watch out
- R8 — test the production build on Android.
- web.output — now "server" by default.
- iOS scenes — matters if you touch AppDelegate.
# Order
- One SDK at a time — expo install --fix, expo-doctor and a new build.
=== test
? You use Expo SDK 58 and React Native 0.89 comes out. What do you do?
- Install it with npm install react-native@latest
* Wait for the Expo SDK that includes it
- Turn off the New Architecture
! Each SDK is tested with a specific version.
? The app works in development and crashes in the final Android version. What do you suspect?
* R8 removed code a library uses through reflection
- Expo Go is missing
- The tunnel is off
! SDK 58 enables R8 by default; add ProGuard rules.
? You publish an Expo Router site on static hosting and it stops working. What changed?
- React Native Web disappeared
- You have to use ngrok
* web.output is "server" unless you set it
! Set it to "static" in the configuration.
