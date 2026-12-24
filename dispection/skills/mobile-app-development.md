# Mobile App Development

## Overview
Mobile app development covers building applications for smartphones and tablets, primarily on iOS (via Swift/SwiftUI) and Android (via Kotlin/Jetpack Compose), as well as cross-platform solutions using React Native, Flutter, or Xamarin.

## Core Concepts
- **Platform SDKs**: iOS (Xcode, SwiftUI), Android (Android Studio, Jetpack).
- **Cross-Platform Frameworks**: React Native (JavaScript/TypeScript), Flutter (Dart), Xamarin (.NET).
- **UI/UX Principles**: Touch targets, navigation patterns, dark mode, adaptive layouts.
- **State Management**: Redux (React Native), Provider/Riverpod (Flutter), Combine/AsyncAwait.
- **Local Storage**: AsyncStorage, SQLite, Room, SharedPreferences.
- **Networking**: Fetch/axios, GraphQL clients (Apollo), REST API integration.
- **Background Tasks**: Push notifications, geolocation, offline sync.

## Essential Tools & Technologies
- **IDE**: Android Studio, Xcode, Visual Studio Code.
- **Emulators/Simulators**: Android Emulator, iOS Simulator.
- **Profiling**: Xcode Instruments, Android Profiler, Flipper.
- **CI/CD**: Fastlane, Bitrise, GitHub Actions.
- **Testing**: XCTest, Espresso, Appium, Maestro.
- **Version Control**: Git with branch strategies (feature, release).

## Best Practices
- Follow platform design guidelines (Apple Human Interface Guidelines, Material Design).
- Request only necessary permissions; explain rationale to users.
- Optimize app size; use asset catalogs, enable bitcode (iOS), enable shrink/resources shrinking (Android).
- Handle lifecycle events properly (app background/foreground, rotation).
- Secure data at rest; use Keychain (iOS) or EncryptedSharedPreferences (Android).
- Test on real devices for performance and battery impact.

## Common Patterns & Architectures
- **MVVM (Model-View-ViewModel)**: Separation of UI and business logic.
- **MVP (Model-View-Presenter)**: View-focused, presenter handles UI updates.
- **Clean Architecture**: Layered architecture with dependency inversion.
- **Redux/Flux**: Centralized state store for predictable data flow.
- **Feature-based folder structure**: Group by feature rather than file type.

## Learning Resources
- **Ray Wenderlich**: Tutorials for iOS and Android.
- **Flutter Docs**: Official guide and cookbook.
- **React Native Docs**: Getting started and advanced topics.
- **Android Developers**: Training courses.
- **Apple Developer**: Human Interface Guidelines.

## Agent Workflow Guidelines
1. **Determine target platform(s)**: Native vs cross-platform based on requirements.
2. **Set up development environment**: Install IDE, SDKs, configure emulators.
3. **Scaffold project**: Use `npx react-native@latest` or `flutter create`.
4. **Implement core screens**: Navigation (bottom tab, drawer, stack), theming.
5. **Integrate API services**: Use fetch/axios or GraphQL client; handle errors.
6. **Add state management**: Choose appropriate library; start with simple solution.
7. **Write unit and widget tests**: Ensure core flows work after refactors.
8. **Perform beta testing**: TestFlight/TestLab, collect feedback, iterate.
9. **Prepare release**: Code signing, version bump, release notes, store submission.

## Do's and Don'ts
- ✅ Do request permissions at the point of use, not on app launch.
- ✅ Do use platform-native components for consistency and accessibility.
- ❌ Don't block the main thread with heavy network I/O or image decoding.
- ❌ Don't ignore app size limits; compress assets and use modern formats.