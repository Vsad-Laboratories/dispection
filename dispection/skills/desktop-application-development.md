# Desktop Application Development

## Overview
Desktop application development builds software that runs on personal computers across Windows, macOS, and Linux. It covers native UI frameworks, cross‑platform solutions, and desktop‑specific concerns such as window management, file system integration, and performance optimization.

## Core Concepts
- **Windowing & UI Toolkits**: Win32 API, MFC (Windows), Cocoa (macOS), X11/GTK, Qt (cross‑platform), Electron (web‑based), Swing/JavaFX (Java).
- **Event-Driven Programming**: Message loops, callbacks, signals/slots, command handling, gesture events.
- **Graphics & Painting**: GDI+/GDI (Windows), Core Animation/AppKit (macOS), Cairo/GTK (Linux), OpenGL/Vulkan/Direct2D for hardware‑accelerated drawing.
- **File System Integration**: Open/save dialogs, recent files list, drag‑and‑drop, sandboxing (AppContainer, Flatpak, macOS sandbox), auto‑save, versioning.
- **Multithreading & Async**: UI thread main loop, worker threads, thread pools, async/await, futures, signals/slots, message passing.
- **Localization & Internationalization**: Resource strings, date/number/currency formats, right‑to‑left support, Unicode (UTF‑8).
- **Accessibility**: Screen‑reader support (UI Automation, ARIA), focus navigation, high‑contrast modes, scalable UI.

## Essential Tools & Technologies
- **Compilers/Linkers**: MSVC (Visual Studio), GCC (MinGW, cross‑platform), Clang (Xcode, Linux), JDK/Javac, .NET SDK.
- **IDEs**: Visual Studio, Visual Studio Code, Xcode, Qt Creator, CLion, IntelliJ IDEA, Eclipse.
- **GUI Frameworks**: Qt (C++/Python), WinUI 3 (C#/XAML), Electron (JS/TS), GTK (C/Python), Tk (Python), Swing/JavaFX (Java).
- **Package Managers**: vcpkg, conan, NuGet, Homebrew, apt/dnf, pip.
- **Build/CMake**: CMake (cross‑platform), MSBuild, Xcodebuild, Maven/Gradle (Java), make.
- **Testing**: Google Test (C++), Win32 Test Framework, XCTest (macOS), JUnit (Java), pytest (Python), Cypress (Electron).

## Best Practices
- Keep the UI thread responsive; offload long tasks to background threads or async.
- Use platform‑native controls when possible for look‑and‑feel and accessibility.
- Respect sandbox/permissions boundaries; do not write to protected system directories.
- Implement proper window lifecycle: create, show, hide, destroy; avoid leaks.
- Use resource files/strings for localization; externalize UI strings.
- Provide proper quit/exit handling; save user state on close.

## Common Patterns & Architectures
- **MVC/MVVM/MVU**: Separation of model (data), view (UI), and controller/view‑model/logic.
- **MVU (Model‑View‑Update)**: Inspired by Elm; state-driven UI updates (used in Dioxus, Iced, Flutter).
- **Command Pattern**: Encapsulate actions (undo/redo, keyboard shortcuts).
- **Observer / Pub‑Sub**: Decouple components (status bars, logs, tool windows).
- **Plugin Architecture**: Loadable modules; dynamic library (DLL, .so, .dylib) with well‑defined API.

## Learning Resources
- **Qt Docs & Tutorials**: Official getting‑started, signals/slots, model/view.
- **Microsoft Learn**: WinUI 3, Win32, UWP development guides.
- **Electron Docs**: Quick start, auto‑update, native modules.
- **Real‑World GUI Apps**: Source code of VS Code, Obsidian, Spotify (Electron), Photoshop (C++).
- **YouTube**: "Handmade Hero" (Casey Muratori) for low‑level Windows graphics programming.

## Agent Workflow Guidelines
1. **Determine target platforms**: Windows, macOS, Linux, or all three.
2. **Select GUI framework** based on language, platform, and desired look‑and‑feel.
3. **Scaffold project**: Use framework init templates (Qt Creator kit, Electron `electron‑forge`, VSIX for WinUI).
4. **Implement core window**: Create main window, set up event loop, handle resize/minimize/close.
5. **Integrate file‑system features**: Recent files, drag‑and‑drop, sandbox‑aware paths.
6. **Add settings/preferences**: Use app‑data directory, INI/JSON/YAML config, platform settings API.
7. **Write unit tests for logic**: Business rules, data processing, independent of UI.
8. **Package and distribute**: Installer (NSIS, Inno Setup, WiX), app bundle (macOS .app, Windows .msi), snap/flatpak (Linux).

## Do's and Don'ts
- ✅ Do use platform‑native file dialogs; avoid reinventing file picking.
- ✅ Do test on actual target OS(s); emulators have limitations.
- ❌ Don't perform blocking I/O or long computations on the UI thread.
- ❌ Don't hard‑code strings; externalize all UI text for localization.