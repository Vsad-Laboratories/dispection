# Game Development

## Overview
Game development involves creating interactive entertainment experiences, from 2D puzzle games to 3D AAA titles. It requires combining graphics, physics, audio, input handling, and game loop logic. Popular engines include Unity (C#) and Unreal Engine (C++/Blueprints), while 2D frameworks like Godot (GDScript) and Phaser (JavaScript) are also widely used.

## Core Concepts
- **Game Loop**: Fixed update vs variable render; delta-time integration; fixed-step simulation.
- **Scene Graph**: Hierarchy of nodes; transforms (position, rotation, scale); parenting.
- **Rendering Pipeline**: Draw calls, shaders, materials, lights, cameras; GPU vs CPU bottlenecks.
- **Physics**: Collision detection, rigidbody dynamics, triggers; libraries like Box2D, PhysX, Godot's built-in.
- **Input System**: Keyboard/mouse, gamepad, touch; mapping to in-game actions; input buffering.
- **Asset Management**: Textures, models, audio, animations; loading strategies (async, lazy, streaming).
- **Audio**: Mixers, spatial sound, attenuation, background music vs SFX.

## Essential Tools & Technologies
- **Engines**: Unity, Unreal Engine, Godot, Defold, Phaser, Cocos2d-x.
- **Editors**: Blender (3D modeling), Photoshop/Aseprite (2D art), Audacity (audio).
- **Version Control**: Git LFS for large binary assets.
- **Profiling**: Unity Profiler, Unreal Insight, Godot Profiler, RenderDoc.
- **Build Systems**: Gradle (Android), Xcodebuild (iOS), CI pipelines.
- **Scripting**: C#, C++, GDScript, JavaScript/TypeScript.

## Best Practices
- Keep game logic independent of rendering; use a deterministic update loop.
- Profile early and often; identify bottlenecks before optimizing.
- Use object pooling for frequently created/destroyed objects (bullets, particles).
- Separate game logic from platform-specific code (abstraction layers).
- Implement proper error handling; avoid hard crashes, provide meaningful error messages.
- Manage memory: release unused assets, avoid leaks from listeners/references.

## Common Patterns & Architectures
- **Entity-Component-System (ECS)**: Data-driven approach; popular in Unity DOTS, Godot.
- **Model-View-Presenter (MVP) or Model-View-ViewModel (MVVM)**: UI separation.
- **State Machine**: Finite state machines for AI, character behavior.
- **Observer Pattern**: Decoupled events (e.g., player health changes, UI updates).
- **Command Pattern**: Input handling, replay systems, undo/redo.

## Learning Resources
- **Unity Learn**: Official tutorials and pathways.
- **Unreal Engine Documentation**: Beginner to advanced guides.
- **Godot Docs**: Comprehensive book and tutorials.
- **Lazy Lee's Gamedev**: YouTube series on game design and architecture.
- **Lazy Foo' Productions**: SDL2 tutorials in C++.

## Agent Workflow Guidelines
1. **Clarify game genre and target platforms**: 2D mobile, 3D PC/console, VR/AR.
2. **Select appropriate engine**: Match team skillset and project requirements.
3. **Set up repo with Git LFS**: Track large assets separately.
4. **Create project scaffolding**: Scenes, prefabs/actors, basic input handling.
5. **Implement core game loop**: Fixed update step, rendering separation.
6. **Prototype core mechanics**: Player control, collision, scoring.
7. **Iterate with playtesting**: Early feedback on fun factor and performance.
8. **Optimize pipeline**: Texture compression, mesh reduction, audio formats.
9. **Finalize builds**: Signing, versioning, store submission guidelines.

## Do's and Don'ts
- ✅ Do use delta-time for frame-rate independent movement.
- ✅ Do keep gameplay code data-driven (JSON, ScriptableObjects).
- ❌ Don't scale game objects directly; use proper transform hierarchy.
- ❌ Don't load all assets at startup; use async/ lazy loading.