<!-- dd211918-8baa-47c0-9e0a-d8d08588da59 a7240913-058c-4d86-b583-2c81eedd9a43 -->
# Build Web Game Engine (Cherno's Approach + Godot's Architecture)

## Project Overview

Create a TypeScript 2D game engine that follows **The Cherno's teaching methodology** while implementing **Godot's proven architectural patterns**. Learn game engine fundamentals step-by-step while building a production-quality system.

## Key Godot Patterns We'll Implement

- **Object hierarchy**: `Object → Reference → Resource`, `Object → Node → CanvasItem → Node2D`
- **Server architecture**: Separate rendering/physics logic (VisualServer, PhysicsServer2D)
- **SceneTree**: Central manager for node lifecycle and processing
- **Signals**: Event system built into Object class
- **Groups**: Tag nodes for batch operations
- **Notifications**: Propagate events through node hierarchy
- **Transform propagation**: Efficient global/local transform updates
- **Reference counting**: Memory management for Resources

---

## Phase 1: Project Setup & Application Foundation

**Goal**: Basic project structure and application loop (Cherno Ep 4-5)

**What We'll Build:**

- Project structure: `Engine/`, `Sandbox/` folders
- TypeScript + Vite configuration
- `Application` class with main loop
- Entry point pattern: `createApplication()` function

**Godot Alignment:**

- Similar to `main/main.cpp` and `OS` class structure
- Application loop mirrors `MainLoop` class

**Files**: `Engine/Core/Application.ts`, `Sandbox/SandboxApp.ts`, `package.json`, `tsconfig.json`

---

## Phase 2: Logging System

**Goal**: Debug output with severity levels (Cherno Ep 6)

**What We'll Build:**

- `Log` class with Trace/Info/Warn/Error/Critical levels
- Separate engine vs client loggers
- Color-coded console output

**Godot Alignment:**

- Mirrors Godot's `print()`, `print_error()`, `print_warning()` functions

**Files**: `Engine/Core/Log.ts`

---

## Phase 3: Variant System & Property System

**Goal**: Dynamic typing foundation for Godot-style properties

**What We'll Build:**

- `Variant` class: can hold any type (number, string, Vector2, Color, Object reference)
- `PropertyInfo` structure for describing properties
- Type conversion and validation

**Godot Alignment:**

- Directly implements `core/variant.h` concepts
- Foundation for Godot's inspector and serialization

**Files**: `Engine/Core/Variant.ts`, `Engine/Core/PropertyInfo.ts`

---

## Phase 4: Object Base Class & Type System

**Goal**: Root of all engine classes with reflection and signals

**What We'll Build:**

- `Object` base class with:
- `get(name)` / `set(name, value)` for properties
- Type checking: `isType()`, `getType()`
- Object ID system
- Meta data storage
- `ObjectTypeDB` for type registration

**Godot Alignment:**

- Implements `core/object.h` architecture
- Property getter/setter pattern
- Type inheritance tracking

**Files**: `Engine/Core/Object.ts`, `Engine/Core/ObjectTypeDB.ts`

---

## Phase 5: Signal System

**Goal**: Event-driven communication (Cherno Ep 8-9 + Godot signals)

**What We'll Build:**

- `Signal` class integrated into `Object`
- `connect(signal, target, method)` / `disconnect()` / `emit()`
- Signal bindings and flags (DEFERRED, ONESHOT, PERSIST)
- Event propagation

**Godot Alignment:**

- Directly implements Godot's signal system from `core/object.h`
- More powerful than Cherno's event system

**Files**: Update `Engine/Core/Object.ts`, `Engine/Core/Signal.ts`

---

## Phase 6: Reference Counting & Resource Base

**Goal**: Smart pointers for automatic memory management

**What We'll Build:**

- `Reference` class (extends Object) with ref counting
- `Ref<T>` smart pointer class
- `Resource` class (extends Reference) for loadable assets
- `ResourceCache` for managing loaded resources

**Godot Alignment:**

- Implements `core/reference.h` and `core/resource.h`
- Automatic memory management for resources

**Files**: `Engine/Core/Reference.ts`, `Engine/Core/Resource.ts`, `Engine/Resources/ResourceCache.ts`

---

## Phase 7: Math Library

**Goal**: Vector and matrix math (Cherno Ep 21)

**What We'll Build:**

- `Vector2`, `Vector3`, `Vector4`
- `Matrix32` (2D 3x2 transform), `Matrix4`
- `Rect2`, `Color`, `Transform2D`
- Common operations

**Godot Alignment:**

- Matches `core/math/` classes
- `Matrix32` is Godot's 2D transform type

**Files**: `Engine/Math/Vector2.ts`, `Engine/Math/Matrix32.ts`, `Engine/Math/Rect2.ts`, etc.

---

## Phase 8: Node System & Scene Tree

**Goal**: Godot's core node/scene architecture

**What We'll Build:**

- `Node` class (extends Object):
- Parent/children relationships
- `add_child()`, `remove_child()`, `get_node()`
- Lifecycle notifications: `ENTER_TREE`, `EXIT_TREE`, `READY`
- Processing: `_process(delta)`, `_physics_process(delta)`
- Groups: `add_to_group()`, `remove_from_group()`
- `SceneTree` class:
- Main loop integration
- Process nodes each frame
- Group management
- Change notifications

**Godot Alignment:**

- Implements `scene/main/node.h` and `scene/main/scene_main_loop.h`
- Core of Godot's architecture

**Files**: `Engine/Scene/Node.ts`, `Engine/Scene/SceneTree.ts`

---

## Phase 9: Window & Input System

**Goal**: Platform abstraction and input (Cherno Ep 11-12, 19-20)

**What We'll Build:**

- `Window` interface with HTML5 implementation
- `InputEvent` hierarchy (KeyEvent, MouseEvent, etc.)
- `Input` singleton with polling: `isKeyPressed()`, `getMousePosition()`
- Input action mapping

**Godot Alignment:**

- Mirrors `core/os/input.h` and InputEvent system
- Action map like Godot's InputMap

**Files**: `Engine/Core/Window.ts`, `Engine/Core/Input.ts`, `Engine/Core/InputEvent.ts`

---

## Phase 10: RID System & VisualServer

**Goal**: Server-based rendering architecture

**What We'll Build:**

- `RID` (Resource ID): lightweight handle to server resources
- `VisualServer` singleton:
- Manages canvas items, textures, shaders
- `canvas_item_create()`, `canvas_item_set_transform()`, etc.
- Separates logic from rendering
- `RenderingServer` that wraps WebGL

**Godot Alignment:**

- Implements Godot's `servers/visual/visual_server.h` pattern
- Decouples scene graph from renderer

**Files**: `Engine/Servers/RID.ts`, `Engine/Servers/VisualServer.ts`, `Engine/Servers/RenderingServer.ts`

---

## Phase 11: CanvasItem & Node2D

**Goal**: 2D drawable nodes with transforms

**What We'll Build:**

- `CanvasItem` (extends Node):
- RID for rendering
- Drawing API: `draw_line()`, `draw_rect()`, `draw_texture()`
- Visibility, opacity, blend modes
- Global/local transform caching
- Notification-based updates
- `Node2D` (extends CanvasItem):
- Position, rotation, scale properties
- `Matrix32` transform
- `get_global_transform()`

**Godot Alignment:**

- Implements `scene/2d/canvas_item.h` and `scene/2d/node_2d.h`
- Godot's 2D foundation

**Files**: `Engine/Scene/CanvasItem.ts`, `Engine/Scene/Node2D.ts`

---

## Phase 12: WebGL Rendering Setup

**Goal**: First triangle and renderer API (Cherno Ep 27-33)

**What We'll Build:**

- WebGL2 context setup
- `Shader`, `VertexBuffer`, `IndexBuffer`, `VertexArray` classes
- `RenderCommand` for draw calls
- `Renderer` with `BeginScene()`, `Submit()`, `EndScene()`

**Godot Alignment:**

- Implements concepts from `drivers/gles2/` and `servers/visual/rasterizer.h`

**Files**: `Engine/Renderer/Shader.ts`, `Engine/Renderer/Buffer.ts`, `Engine/Renderer/Renderer.ts`

---

## Phase 13: Texture & Sprite Nodes

**Goal**: Load and display images (Cherno Ep 42)

**What We'll Build:**

- `Texture` resource (extends Resource)
- `TextureLoader` for PNG/JPG loading
- `Sprite` node (extends Node2D) that displays textures
- UV coordinates and regions

**Godot Alignment:**

- Implements `scene/resources/texture.h` and `scene/2d/sprite.h`

**Files**: `Engine/Resources/Texture.ts`, `Engine/Nodes/Sprite.ts`

---

## Phase 14: Camera & Viewport

**Goal**: View control and rendering targets (Cherno Ep 34-35)

**What We'll Build:**

- `Camera2D` node with position, zoom, rotation
- `Viewport` node (root of scene tree):
- Owns SceneTree
- Framebuffer management
- Clear color, size
- Projection matrix setup

**Godot Alignment:**

- Implements `scene/2d/camera_2d.h` and `scene/main/viewport.h`

**Files**: `Engine/Nodes/Camera2D.ts`, `Engine/Scene/Viewport.ts`

---

## Phase 15: Timestep & Frame Timing

**Goal**: Frame-rate independent updates (Cherno Ep 37)

**What We'll Build:**

- `Timestep` class for delta time
- Fixed vs idle processing separation
- Frame rate limiting

**Godot Alignment:**

- Matches Godot's fixed_process vs idle_process

**Files**: `Engine/Core/Timestep.ts`

---

## Phase 16: 2D Batch Renderer

**Goal**: Efficient rendering of many quads (Cherno Ep 46, 61-64)

**What We'll Build:**

- `Renderer2D` with batch rendering
- Draw thousands of quads in one call
- Texture atlas support
- `SubTexture2D` for sprite sheets

**Godot Alignment:**

- Implements batching concepts from `servers/visual/visual_server_raster.cpp`

**Files**: `Engine/Renderer/Renderer2D.ts`, `Engine/Resources/SubTexture2D.ts`

---

## Phase 17: Physics Server & RigidBody2D

**Goal**: 2D physics simulation

**What We'll Build:**

- `Physics2DServer` singleton with Box2D/Matter.js integration
- `PhysicsBody2D` base class
- `StaticBody2D`, `RigidBody2D`, `KinematicBody2D` nodes
- `CollisionShape2D` with `RectangleShape2D`, `CircleShape2D`
- Collision layers and masks
- Body signals: `body_entered`, `body_exited`

**Godot Alignment:**

- Implements `servers/physics_2d/physics_2d_server.h` and `scene/2d/physics_body_2d.h`

**Files**: `Engine/Servers/Physics2DServer.ts`, `Engine/Nodes/PhysicsBody2D.ts`, `Engine/Nodes/CollisionShape2D.ts`

---

## Phase 18: Animation System

**Goal**: Animate properties over time

**What We'll Build:**

- `Tween` node for simple animations
- `AnimationPlayer` node with keyframe tracks
- Easing functions
- Animation blending

**Godot Alignment:**

- Implements `scene/animation/tween.h` and `scene/animation/animation_player.h`

**Files**: `Engine/Nodes/Tween.ts`, `Engine/Nodes/AnimationPlayer.ts`

---

## Phase 19: Control & UI System

**Goal**: User interface nodes

**What We'll Build:**

- `Control` base class (extends CanvasItem):
- Anchors, margins, size
- Minimum size, size flags
- Focus system
- UI nodes: `Label`, `Button`, `TextureRect`, `Panel`
- Container nodes: `VBoxContainer`, `HBoxContainer`, `MarginContainer`
- Theme resources for styling

**Godot Alignment:**

- Implements `scene/gui/control.h` and related UI classes

**Files**: `Engine/Nodes/Control.ts`, `Engine/Nodes/Label.ts`, `Engine/Nodes/Button.ts`, `Engine/Nodes/Container.ts`

---

## Phase 20: Scene Serialization

**Goal**: Save and load scenes (Cherno Ep 91-92 + Godot)

**What We'll Build:**

- `SceneSerializer` to convert node tree to JSON
- `PackedScene` resource
- Property serialization using `PropertyInfo`
- Resource path references
- Scene format (JSON version of `.tscn`)

**Godot Alignment:**

- Implements Godot's scene format concepts
- Uses property system for automatic serialization

**Files**: `Engine/Scene/SceneSerializer.ts`, `Engine/Resources/PackedScene.ts`

---

## Phase 21: ImGui Integration for Editor

**Goal**: Editor UI framework (Cherno Ep 15-16, 22)

**What We'll Build:**

- Integrate `imgui-js` library
- `ImGuiLayer` that processes imgui rendering
- Docking and viewports
- Editor theme setup

**Files**: `Engine/ImGui/ImGuiLayer.ts`

---

## Phase 22: Editor - Scene Tree Panel

**Goal**: View and manage node hierarchy (Cherno Ep 84)

**What We'll Build:**

- Scene tree panel with ImGui TreeNode
- Select node by clicking
- Add/remove nodes
- Context menu (duplicate, delete, reparent)
- Drag-drop reordering

**Files**: `Editor/Panels/SceneTreePanel.ts`

---

## Phase 23: Editor - Inspector Panel

**Goal**: Edit node properties (Cherno Ep 85-89)

**What We'll Build:**

- Properties panel showing selected node
- Use `PropertyInfo` system to auto-generate UI
- Property editors: DragFloat, ColorEdit, CheckBox, TextInput
- Export properties decorator: `@export`
- Undo/redo for property changes

**Files**: `Editor/Panels/InspectorPanel.ts`

---

## Phase 24: Editor - Framebuffer & Viewport

**Goal**: Render scene to texture (Cherno Ep 71, 73)

**What We'll Build:**

- `Framebuffer` class for render-to-texture
- Editor viewport renders game to texture
- Display texture in ImGui window
- Resize handling

**Files**: `Engine/Renderer/Framebuffer.ts`, `Editor/Viewport2DPanel.ts`

---

## Phase 25: Editor - Transform Gizmos

**Goal**: Visual manipulation (Cherno Ep 93)

**What We'll Build:**

- Integrate ImGuizmo library
- Translate, rotate, scale gizmos
- Snap to grid
- Update node transforms via gizmos
- Editor camera separate from game camera

**Files**: `Editor/EditorCamera.ts`, update `Editor/Viewport2DPanel.ts`

---

## Phase 26: Editor - Mouse Picking

**Goal**: Click to select nodes (Cherno Ep 96-99)

**What We'll Build:**

- Render entity IDs to framebuffer attachment
- Read pixel at mouse position
- Map ID to node
- Visual selection highlight

**Files**: Update `Editor/Viewport2DPanel.ts`

---

## Phase 27: Editor - Content Browser

**Goal**: Asset management (Cherno Ep 101-103)

**What We'll Build:**

- File system browser showing resources
- Thumbnail generation for textures
- Drag-drop into scene
- Resource inspection

**Files**: `Editor/Panels/ContentBrowserPanel.ts`

---

## Phase 28: Editor - Play/Stop Mode

**Goal**: Test game in editor

**What We'll Build:**

- Play button: serialize scene, load into game viewport
- Stop button: restore editor scene
- Runtime vs editor separation
- Hot reload support

**Files**: Update `Editor/EditorLayer.ts`

---

## Phase 29: Native Scripting

**Goal**: Attach behavior to nodes (Cherno Ep 82-83)

**What We'll Build:**

- `ScriptInstance` interface
- TypeScript class bindings to nodes
- `@node` decorator to define node scripts
- `_ready()`, `_process()`, `_physics_process()` overrides
- Access node from script: `this.getNode("Path/To/Node")`

**Files**: `Engine/Core/ScriptInstance.ts`, `Engine/Core/Decorators.ts`

---

## Phase 30: Groups & Batch Operations

**Goal**: Tag-based node management

**What We'll Build:**

- Groups already in Node/SceneTree
- `call_group()` to call method on all nodes in group
- `get_nodes_in_group()` to retrieve nodes
- Persistent groups (saved with scene)

**Files**: Already in `SceneTree.ts`, enhance functionality

---

## Phase 31: Audio System & AudioServer

**Goal**: Play sounds and music with Web Audio API

**What We'll Build:**

- `AudioServer` singleton (like `servers/audio_server.h`):
- Sample management with RID system
- Voice management (play, stop, volume, pan, pitch)
- Audio streams for music
- Global volume control
- Effects: reverb, chorus, filters
- `AudioSample` resource for sound effects (WAV, OGG)
- `AudioStream` resource for music/long audio
- Web Audio API integration:
- AudioContext management
- AudioBuffer for samples
- GainNode, PannerNode for effects
- Audio nodes:
- `AudioStreamPlayer` - plays AudioStream (music, ambience)
- `AudioStreamPlayer2D` - positional 2D audio with attenuation
- `SamplePlayer` - plays short sound effects
- `SamplePlayer2D` - positional 2D sound effects

**Godot Alignment:**

- Implements `servers/audio_server.h` and `servers/audio/audio_server_sw.h`
- Uses RID system for audio resources
- Matches `scene/resources/audio_stream.h` for audio resources
- Similar to 2D audio nodes

**Web Adaptation:**

- Use Web Audio API instead of native audio drivers
- AudioContext for audio processing
- AudioBuffer for sample data
- Spatial audio with PannerNode for 2D positioning

**Files**:

- `Engine/Servers/AudioServer.ts`
- `Engine/Resources/AudioSample.ts`
- `Engine/Resources/AudioStream.ts`
- `Engine/Nodes/AudioStreamPlayer.ts`
- `Engine/Nodes/AudioStreamPlayer2D.ts`

---

## Phase 32: Networking System

**Goal**: Multiplayer and network communication with WebSockets/WebRTC

**What We'll Build:**

- Network peer system:
- `PacketPeer` base class (like `core/io/packet_peer.h`)
- `StreamPeer` for stream-based connections
- `PacketPeerStream` wraps StreamPeer
- `WebSocketPeer` using browser WebSocket API
- `WebRTCPeer` for peer-to-peer connections
- High-level multiplayer:
- `NetworkedMultiplayerPeer` abstract interface
- `NetworkedMultiplayerWebSocket` implementation
- `NetworkedMultiplayerWebRTC` for P2P
- RPC (Remote Procedure Call) system:
- `@rpc` decorator for methods
- RPC modes: any, authority, sync
- Automatic replication of node properties
- `MultiplayerAPI` singleton:
- Manages connected peers
- Routes RPC calls
- Synchronizes scene state
- Peer connected/disconnected signals
- Network nodes:
- `NetworkedNode` mixin for network-aware nodes
- Automatic property synchronization
- Authority system (server/client ownership)

**Godot Alignment:**

- Implements `core/io/packet_peer.h` and `core/io/stream_peer.h`
- Similar to Godot's high-level multiplayer API
- RPC system mirrors Godot's `rpc()` and `rset()`
- Authority concept from Godot's network system

**Web Adaptation:**

- WebSocket for client-server (ws:// and wss://)
- WebRTC DataChannel for peer-to-peer
- JSON serialization for packets (could optimize with binary)
- Signaling server needed for WebRTC connection establishment

**Use Cases:**

- Multiplayer games (authoritative server)
- Real-time collaboration in editor
- Peer-to-peer gameplay
- Chat systems
- Leaderboards and matchmaking

**Files**:

- `Engine/Core/IO/PacketPeer.ts`
- `Engine/Core/IO/StreamPeer.ts`
- `Engine/Core/IO/WebSocketPeer.ts`
- `Engine/Core/IO/WebRTCPeer.ts`
- `Engine/Scene/MultiplayerAPI.ts`
- `Engine/Core/Decorators.ts` (add `@rpc`)

---

## Phase 33: Final Polish

**Goal**: Complete the engine

**What We'll Build:**

- Error handling and validation
- Performance profiling tools
- Documentation generation
- Example projects:
- Platformer (physics, animation, input)
- Top-down shooter (audio, particles)
- Multiplayer pong (networking)
- Export to standalone HTML
- PWA support for installable web apps

---

## Technology Stack

- **TypeScript** - Type safety
- **Vite** - Build tool & dev server
- **WebGL2** - Rendering
- **imgui-js** - Editor UI
- **Box2D.js or Matter.js** - 2D physics
- **ImGuizmo** - Transform gizmos

## Key Differences from Pure Cherno

- We use Godot's **Object/Node/Resource** hierarchy instead of ECS
- We implement **VisualServer** pattern (server architecture)
- We use Godot's **Signal system** instead of basic events
- We build **SceneTree** as the central manager
- Properties use Godot's **get/set + PropertyInfo** system

## Key Differences from Pure Godot

- TypeScript instead of C++
- WebGL2 instead of OpenGL/Vulkan
- JSON scenes instead of binary `.scn`
- Browser APIs instead of OS layer
- Simpler (no GDScript VM, no complex module system)

## Learning Path

This plan teaches you:

1. **Game loop fundamentals** (Cherno's strength)
2. **Scene graph architecture** (Godot's strength)
3. **Rendering pipelines** (Cherno's strength)
4. **Editor development** (Both)
5. **Property/type systems** (Godot's strength)
6. **Batch rendering optimization** (Cherno's strength)
7. **Server pattern** (Godot's strength)

### To-dos

- [ ] Phase 1: Set up project structure with TypeScript, Vite, Application class and entry point
- [ ] Phase 2: Implement logging system with severity levels and colored output