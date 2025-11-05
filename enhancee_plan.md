# Enhanced Web Game Engine Plan (Godot Clone)

## 🎯 Executive Summary

Building a production-quality 2D game engine in TypeScript using Godot's architecture and The Cherno's teaching approach. 

**Target Timeline**: ~12-18 months for full implementation  
**Phases**: 52 organized into 8 major sections  
**Approach**: Incremental, testable, learning-focused

---

## ⚠️ CRITICAL ADDITIONS TO ORIGINAL PLAN

### Missing Core Systems Identified

#### 1. Layer System (Phase 18)
**Why Essential**: Render ordering and visibility control  
- `CanvasLayer` class for UI/game separation
- RenderingLayers property on CanvasItem
- Z-index and viewport layers
- **Files**: `Engine/Scene/CanvasLayer.ts`

#### 2. Resource Loading & Virtual File System (Phase 13)
**Why Essential**: Foundation for all asset management  
- ResourceLoader singleton with async loading
- Resource importing/conversion pipeline
- Path resolution (`res://`, `user://`)
- Loading progress/streaming
- **Files**: `Engine/Resources/ResourceLoader.ts`, `Engine/Core/FileSystem.ts`

#### 3. Timer & Timeout System (Phase 11)
**Why Essential**: Delayed callbacks and intervals  
- Timer node with signals
- `SceneTree.createTimer()` for one-shots
- **Files**: `Engine/Nodes/Timer.ts`

#### 4. Particle System (Phase 29)
**Why Essential**: Visual effects are table stakes  
- CPUParticles2D or GPUParticles2D
- Emitter shapes, attractors, colors over lifetime
- **Files**: `Engine/Nodes/Particles2D.ts`

#### 5. Collision & Raycasting (Phase 26)
**Why Essential**: Original physics phase too thin  
- `RayCast2D`, `Area2D` for triggers
- Collision events and query system
- `move_and_slide()` for KinematicBody2D
- **Files**: Enhanced in physics phases

#### 6. TileMap System (Phase 28)
**Why Essential**: Core requirement for 2D games  
- TileMap node with tileset resources
- Autotiling and collision generation
- Multiple layers per tilemap
- **Files**: `Engine/Nodes/TileMap.ts`, `Engine/Resources/TileSet.ts`

#### 7. Error Handling & Validation (Phase 3)
**Why Essential**: Need early for debugging  
- Error codes enum (like Godot's Error enum)
- Assertions and runtime checks
- Stack trace utilities
- **Files**: `Engine/Core/Error.ts`

---

## 📋 REVISED PHASE SEQUENCE

### 🏗️ SECTION 1: Foundation (Phases 1-9)

#### Phase 1: Project Setup & Application Foundation

**Goal**: Basic project structure and application loop (Cherno Ep 4-5)

**What We'll Build:**
- Project structure: `Engine/`, `Sandbox/`, `Editor/` folders
- TypeScript + Vite configuration with proper paths
- `Application` class with main loop
- Entry point pattern: `createApplication()` function
- Hot reload configuration

**Godot Alignment:**
- Similar to `main/main.cpp` and `OS` class structure
- Application loop mirrors `MainLoop` class

**Files**: 
- `Engine/Core/Application.ts`
- `Sandbox/SandboxApp.ts`
- `package.json`
- `tsconfig.json`
- `vite.config.ts`

**Testing**:
- Verify app starts and runs loop
- Check hot reload works

---

#### Phase 2: Logging System

**Goal**: Debug output with severity levels (Cherno Ep 6)

**What We'll Build:**
- `Log` class with Trace/Info/Warn/Error/Critical levels
- Separate engine vs client loggers
- Color-coded console output
- Timestamp formatting
- Log filtering by level

**Godot Alignment:**
- Mirrors Godot's `print()`, `print_error()`, `print_warning()` functions

**Files**: `Engine/Core/Log.ts`

**Testing**:
- Log messages at each level
- Verify colors and formatting
- Test filtering

---

#### Phase 3: Error Handling & Validation 🆕

**Goal**: Robust error handling foundation

**What We'll Build:**
- `Error` enum matching Godot's error codes:
  - `OK`, `FAILED`, `ERR_INVALID_PARAMETER`
  - `ERR_FILE_NOT_FOUND`, `ERR_CANT_OPEN`
  - `ERR_OUT_OF_MEMORY`, etc. (~40 codes)
- `Assert` utilities:
  - `ASSERT(condition, message)`
  - `ASSERT_NOT_NULL(value)`
  - Development vs production modes
- Stack trace capture and formatting
- Error propagation patterns
- `Result<T, Error>` type for safe error handling

**Godot Alignment:**
- Implements `core/error_macros.h` concepts
- Matches Godot's `Error` enum values

**Files**: 
- `Engine/Core/Error.ts`
- `Engine/Core/Assert.ts`

**Testing**:
- Trigger assertions in dev mode
- Test error propagation
- Verify stack traces

---

#### Phase 4: Variant System & Property System

**Goal**: Dynamic typing foundation for Godot-style properties

**What We'll Build:**
- `Variant` class: can hold any type
  - Primitives: `null`, `bool`, `int`, `float`, `string`
  - Math types: `Vector2`, `Vector3`, `Rect2`, `Transform2D`, `Color`
  - Objects: `Object` references, `Array`, `Dictionary`
- Type enumeration: `Variant.Type`
- Type conversion and coercion
- `PropertyInfo` structure:
  - Name, type, hint, hint string
  - Usage flags (EDITOR, STORAGE, NETWORK)
- Property hints (RANGE, ENUM, FILE, etc.)

**Godot Alignment:**
- Directly implements `core/variant.h` concepts
- Foundation for inspector and serialization

**Files**: 
- `Engine/Core/Variant.ts`
- `Engine/Core/PropertyInfo.ts`

**Testing**:
- Convert between types
- Validate type checking
- Test property hints

---

#### Phase 5: Object Base Class & Type System

**Goal**: Root of all engine classes with reflection

**What We'll Build:**
- `Object` base class:
  - `get(name)` / `set(name, value)` for properties
  - `getProperty(name)` / `setProperty(name, value)` with validation
  - Type checking: `isType()`, `getClass()`
  - Object ID system (unique per instance)
  - Metadata storage: `setMeta()`, `getMeta()`
  - `_get()`, `_set()` virtual methods for custom properties
  - Property list generation: `_getPropertyList()`
  - Notification system: `notification(what)`
- `ObjectTypeDB` for type registration:
  - Register classes with inheritance
  - Query parent classes
  - Create instances by name
  - Property registration per class

**Godot Alignment:**
- Implements `core/object.h` architecture
- Property getter/setter pattern
- Type inheritance tracking

**Files**: 
- `Engine/Core/Object.ts`
- `Engine/Core/ObjectTypeDB.ts`

**Testing**:
- Register test classes
- Get/set properties
- Check type hierarchy

---

#### Phase 6: Signal System

**Goal**: Event-driven communication (Cherno Ep 8-9 + Godot signals)

**What We'll Build:**
- `Signal` class integrated into `Object`:
  - Signal definition with parameters
  - Type-safe signal emission
- Connection system:
  - `connect(signal, target, method, binds?, flags?)`
  - `disconnect(signal, target, method)`
  - `emit(signal, ...args)`
  - `isConnected(signal, target, method)`
- Signal binding:
  - Bind additional arguments
  - Unbind parameters
- Connection flags:
  - `DEFERRED` - emit on next frame
  - `ONESHOT` - auto-disconnect after first emit
  - `PERSIST` - save connection with scene
- Signal introspection:
  - `getSignalList()`
  - `getSignalConnectionList(signal)`

**Godot Alignment:**
- Directly implements Godot's signal system from `core/object.h`
- More powerful than Cherno's basic event system

**Files**: 
- `Engine/Core/Signal.ts`
- Update `Engine/Core/Object.ts`

**Testing**:
- Connect and emit signals
- Test deferred signals
- Verify oneshot disconnect

---

#### Phase 7: Reference Counting & Resource Base

**Goal**: Smart pointers for automatic memory management

**What We'll Build:**
- `Reference` class (extends Object):
  - Reference counter tracking
  - `reference()` / `unreference()` methods
  - Auto-delete when count reaches zero
  - `initRef()` for initialization
- `Ref<T>` smart pointer class:
  - RAII-style wrapper
  - Automatic ref/unref on assign
  - Null checking
  - Type-safe access
- `Resource` class (extends Reference):
  - Resource path: `res://path/to/resource`
  - Resource ID (RID) association
  - `_load()` and `_save()` virtuals
  - Resource metadata
  - Change notification
- `ResourceCache` manager:
  - Path-based caching
  - Reference tracking
  - Memory pressure handling

**Godot Alignment:**
- Implements `core/reference.h` and `core/resource.h`
- Automatic memory management for resources

**Files**: 
- `Engine/Core/Reference.ts`
- `Engine/Core/Resource.ts`
- `Engine/Resources/ResourceCache.ts`

**Testing**:
- Create refs and verify counting
- Test auto-deletion
- Cache resources

---

#### Phase 8: Math Library ⚠️ Enhanced

**Goal**: Vector and matrix math (Cherno Ep 21)

**What We'll Build:**
- `Vector2` class:
  - x, y properties
  - Operations: add, subtract, multiply, divide
  - Length, normalized, distance, dot, cross
  - Angle operations
  - `lerp()`, `slerp()`, `moveToward()`
- `Vector3`, `Vector4` (basic for 3D support later)
- `Rect2`:
  - Position and size
  - Intersection, contains, merge
  - `AABB` (Axis-Aligned Bounding Box) 🆕
- `Transform2D` (Matrix32):
  - 2D 3x2 transform matrix
  - Position, rotation, scale decomposition
  - Transform operations
  - Interpolation 🆕
- `Color`:
  - RGBA components
  - HSV conversion
  - Hex string parsing
  - Color operations (lerp, blend)
- Helper functions:
  - `lerp()`, `inverseLerp()` 🆕
  - `clamp()`, `wrap()`
  - Easing functions 🆕
  - Angle utilities

**Godot Alignment:**
- Matches `core/math/` classes
- `Transform2D` is Godot's 2D transform type

**Files**: 
- `Engine/Math/Vector2.ts`
- `Engine/Math/Vector3.ts`
- `Engine/Math/Rect2.ts`
- `Engine/Math/Transform2D.ts`
- `Engine/Math/Color.ts`
- `Engine/Math/MathUtils.ts` 🆕

**Testing**:
- Vector operations
- Transform composition
- Color conversions
- Interpolation accuracy

---

#### Phase 9: Window & Input System

**Goal**: Platform abstraction and input (Cherno Ep 11-12, 19-20)

**What We'll Build:**
- `Window` interface:
  - Create, destroy, resize
  - Event polling
  - Canvas context access
  - Fullscreen toggle
- HTML5 Window implementation:
  - Canvas element management
  - Browser event integration
  - Resize observer
- `InputEvent` hierarchy:
  - `InputEvent` base
  - `InputEventKey` (pressed, scancode, unicode)
  - `InputEventMouse` (position, button)
  - `InputEventMouseButton`
  - `InputEventMouseMotion`
  - Event modifiers (shift, ctrl, alt, meta)
- `Input` singleton:
  - Polling: `isKeyPressed()`, `isMouseButtonPressed()`
  - State: `getMousePosition()`, `getLastMouseVelocity()`
  - Action mapping: `isActionPressed(action)`
  - `InputMap` for action configuration
- Gamepad support (optional v1):
  - `InputEventJoypadButton`
  - `InputEventJoypadMotion`

**Godot Alignment:**
- Mirrors `core/os/input.h` and InputEvent system
- Action map like Godot's InputMap

**Files**: 
- `Engine/Core/Window.ts`
- `Engine/Core/Input.ts`
- `Engine/Core/InputEvent.ts`
- `Engine/Core/InputMap.ts`

**Testing**:
- Create window and canvas
- Handle keyboard input
- Handle mouse input
- Test action mappings

---

### 🌲 SECTION 2: Scene System (Phases 10-14)

#### Phase 10: Basic Node System

**Goal**: Core node without rendering yet

**What We'll Build:**
- `Node` class (extends Object):
  - Parent/children relationships:
    - `addChild(node, legibleUniqueName?)`
    - `removeChild(node)`
    - `getChild(index)`, `getChildCount()`
    - `getParent()`
  - Node tree:
    - `getTree()` returns SceneTree
    - `isInsideTree()` check
  - Lifecycle notifications:
    - `NOTIFICATION_ENTER_TREE` (10)
    - `NOTIFICATION_EXIT_TREE` (11)
    - `NOTIFICATION_READY` (13)
    - `NOTIFICATION_PAUSED` (14)
    - `NOTIFICATION_UNPAUSED` (15)
  - Notification methods:
    - `_enterTree()`, `_exitTree()`, `_ready()`
    - User override points
  - Processing:
    - `setProcess(enable)`, `isProcessing()`
    - `setPhysicsProcess(enable)`, `isPhysicsProcessing()`
    - `_process(delta)`, `_physicsProcess(delta)` virtuals
  - Groups:
    - `addToGroup(group, persistent?)`
    - `removeFromGroup(group)`
    - `isInGroup(group)`
    - `getGroups()`
  - Node paths:
    - `getName()`, `setName(name)`
    - `getPath()` returns absolute path
    - `getNode(path)` relative/absolute lookup
    - NodePath parsing
  - Ownership:
    - `setOwner(node)` for scene serialization
    - `getOwner()`
  - Pause mode:
    - `PAUSE_MODE_INHERIT`, `PAUSE_MODE_STOP`, `PAUSE_MODE_PROCESS`

**Godot Alignment:**
- Implements core of `scene/main/node.h`
- Defers rendering to CanvasItem later

**Files**: 
- `Engine/Scene/Node.ts`
- `Engine/Core/NodePath.ts`

**Testing**:
- Build node hierarchies
- Test notifications
- Verify node paths
- Group operations

---

#### Phase 11: Timer Node 🆕

**Goal**: Delayed execution and intervals

**What We'll Build:**
- `Timer` node (extends Node):
  - `waitTime` property (seconds)
  - `oneShot` boolean
  - `autostart` boolean
  - `timeLeft` read-only
  - Methods:
    - `start(timeSec?)` - start/restart
    - `stop()` - stop countdown
    - `isStopped()` check
  - Signals:
    - `timeout` - emitted when timer reaches zero
  - Processing:
    - Updates in `_process()` or `_physicsProcess()`
    - `processMode` property (IDLE, PHYSICS)
- SceneTree helper:
  - `createTimer(time)` - one-shot timer not in tree
  - Returns awaitable promise

**Godot Alignment:**
- Implements `scene/main/timer.h`

**Files**: `Engine/Nodes/Timer.ts`

**Testing**:
- One-shot timers
- Repeating timers
- SceneTree.createTimer()
- Pause behavior

---

#### Phase 12: Simple SceneTree

**Goal**: Central manager without rendering

**What We'll Build:**
- `SceneTree` class (extends Object):
  - Root node management:
    - `getRoot()` returns viewport
    - Root node is a Viewport (placeholder for now)
  - Frame processing:
    - `_process(delta)` - idle frame
    - `_physicsProcess(delta)` - fixed frame
    - Process all nodes in tree
  - Notification propagation:
    - `callGroup(group, method, ...args)`
    - Propagate to all nodes in group
    - `notifyGroup(group, notification)`
  - Group management:
    - Track groups and members
    - `getNodesInGroup(group)`
  - Pause system:
    - `paused` property
    - Respect node pause modes
  - Frame tracking:
    - `getFrame()` returns frame count
    - Frame time tracking
  - Quit handling:
    - `quit(exitCode?)`
  - Change notification:
    - Mark nodes as changed
    - Flush changes each frame

**Godot Alignment:**
- Implements `scene/main/scene_tree.h` (formerly SceneMainLoop)
- Central to Godot's architecture

**Files**: `Engine/Scene/SceneTree.ts`

**Testing**:
- Process nodes
- Call groups
- Pause/unpause
- Node lifecycle

---

#### Phase 13: Resource Loading System 🆕

**Goal**: Asset loading foundation

**What We'll Build:**
- Virtual File System:
  - Path protocols: `res://`, `user://`
  - Path normalization and resolution
  - Virtual directory mapping
  - Browser storage (localStorage, IndexedDB)
- `ResourceLoader` singleton:
  - `load(path, typeHint?)` - sync load (use sparingly)
  - `loadAsync(path, typeHint?)` - returns Promise
  - `loadInteractive(path)` - streaming with progress
  - Type checking and validation
  - Format detection (by extension)
- Resource Format System:
  - `ResourceFormatLoader` base class
  - Register loaders per extension
  - `getRecognizedExtensions()`
  - `load(path)` implementation per format
- Loading Queue:
  - Priority-based queuing
  - Parallel loading (configurable limit)
  - Progress tracking
  - Cancel support
- Resource Cache integration:
  - Check cache before loading
  - Add to cache after loading
  - Path remapping
- Import System (basic):
  - `.import` files for metadata
  - Import configuration
  - Source asset tracking

**Godot Alignment:**
- Implements `core/io/resource_loader.h`
- Matches Godot's resource system

**Files**: 
- `Engine/Core/FileSystem.ts`
- `Engine/Resources/ResourceLoader.ts`
- `Engine/Resources/ResourceFormatLoader.ts`

**Testing**:
- Load files from res://
- Async loading
- Progress tracking
- Cache hits

---

#### Phase 14: WebGL Rendering Foundation

**Goal**: First triangle and renderer API (Cherno Ep 27-33)

**What We'll Build:**
- WebGL2 Context:
  - Context creation with options
  - Extension loading
  - Capability queries
- `Shader` class:
  - Vertex and fragment shaders
  - Compilation and linking
  - Error handling with line numbers
  - Uniform location caching
  - Uniform setting (float, vec2, vec3, vec4, mat4)
  - Attribute binding
- `VertexBuffer` class:
  - VBO creation
  - Data upload (static, dynamic, stream)
  - Bind/unbind
- `IndexBuffer` class:
  - EBO creation
  - Index data upload
- `VertexArray` (VAO):
  - Vertex attribute specification
  - Layout description
  - Bind VBO + IBO
- `BufferLayout`:
  - Describe vertex attributes
  - Type, count, normalized
  - Stride calculation
- `RenderCommand` API:
  - `clear(color)`
  - `setClearColor(color)`
  - `drawIndexed(vao, indexCount)`
  - `setViewport(x, y, width, height)`
  - State management wrappers

**Godot Alignment:**
- Implements concepts from `drivers/gles2/` and `servers/visual/rasterizer.h`

**Files**: 
- `Engine/Renderer/WebGLContext.ts`
- `Engine/Renderer/Shader.ts`
- `Engine/Renderer/Buffer.ts`
- `Engine/Renderer/VertexArray.ts`
- `Engine/Renderer/RenderCommand.ts`

**Testing**:
- Clear screen to color
- Render single triangle
- Verify shader compilation
- Test buffer uploads

---

### 🎨 SECTION 3: Rendering Architecture (Phases 15-19)

#### Phase 15: RID System

**Goal**: Lightweight resource handles

**What We'll Build:**
- `RID` class:
  - Opaque handle (just an ID number)
  - Lightweight (8 bytes)
  - Type-safe (no implicit conversion)
  - Comparison operators
- `RID_Owner<T>` template:
  - Maps RID to actual object
  - Thread-safe ID allocation
  - Free list for reuse
  - Owner tracking per object
  - Validation (check if RID valid)
- RID debugging:
  - Track allocation sources
  - Leak detection in dev mode

**Godot Alignment:**
- Implements `core/rid.h`
- Foundation for server architecture

**Files**: 
- `Engine/Servers/RID.ts`
- `Engine/Servers/RIDOwner.ts`

**Testing**:
- Create and destroy RIDs
- Validate RIDs
- Test free list reuse

---

#### Phase 16: VisualServer Architecture

**Goal**: Server-based rendering (Godot's key pattern)

**What We'll Build:**
- `VisualServer` singleton:
  - Canvas management:
    - `canvas_create()` returns RID
    - `canvas_set_parent(canvas, parent)`
  - Canvas item management:
    - `canvas_item_create()` returns RID
    - `canvas_item_set_parent(item, parent)`
    - `canvas_item_set_transform(item, transform)`
    - `canvas_item_set_clip(item, clip)`
    - `canvas_item_set_visible(item, visible)`
    - `canvas_item_set_modulate(item, color)`
    - `canvas_item_set_self_modulate(item, color)`
    - `canvas_item_set_z_index(item, zIndex)`
    - `canvas_item_clear(item)` - clear draw commands
  - Drawing commands:
    - `canvas_item_add_line(item, from, to, color, width)`
    - `canvas_item_add_rect(item, rect, color)`
    - `canvas_item_add_circle(item, pos, radius, color)`
    - `canvas_item_add_texture_rect(item, rect, texture, tile?, modulate?)`
    - `canvas_item_add_polygon(item, points, colors)`
  - Texture management:
    - `texture_create()` returns RID
    - `texture_allocate(texture, width, height, format)`
    - `texture_set_data(texture, data)`
  - Material system (basic):
    - `material_create()` returns RID
    - `material_set_shader(material, shader)`
    - `canvas_item_set_material(item, material)`
- Command Buffer:
  - Store draw commands per canvas item
  - Sort by z-index and material
  - Flush to renderer
- Rendering Thread Concept:
  - Prepare: build command buffers
  - Render: execute commands on GPU
  - (Single-threaded in browser, but architecture supports it)

**Godot Alignment:**
- Implements `servers/visual/visual_server.h` pattern
- Decouples scene graph from renderer

**Files**: 
- `Engine/Servers/VisualServer.ts`
- `Engine/Servers/VisualServerCommands.ts`

**Testing**:
- Create canvas items
- Add draw commands
- Verify RID management
- Test transform updates

---

#### Phase 17: CanvasItem Base Class

**Goal**: 2D drawable nodes

**What We'll Build:**
- `CanvasItem` (extends Node):
  - RID integration:
    - Canvas item RID created on construction
    - `getCanvasItem()` returns RID
    - Destroyed with node
  - Transform:
    - Local transform (set by Node2D)
    - Global transform (cached)
    - `_updateTransform()` propagates to children
    - `getGlobalTransform()`, `getTransform()`
    - Transform notification when changed
  - Drawing API:
    - `drawLine(from, to, color, width?)`
    - `drawRect(rect, color, filled?)`
    - `drawCircle(pos, radius, color)`
    - `drawTexture(texture, pos, modulate?)`
    - `drawTextureRect(texture, rect, tile?, modulate?)`
    - `drawPolygon(points, colors)`
    - `drawString(font, pos, text, color)` (later)
  - Virtual draw method:
    - `_draw()` - override for custom drawing
    - Call `update()` to mark dirty
    - Redrawn automatically next frame
  - Visibility:
    - `visible` property
    - `show()`, `hide()`, `isVisible()`
    - `isVisibleInTree()` checks parents
    - Propagate to VisualServer
  - Modulation:
    - `modulate` - multiplies with children
    - `selfModulate` - only this item
    - Color propagation down tree
  - Blend mode:
    - `BLEND_MODE_MIX`, `ADD`, `SUB`, `MUL`
    - Set on VisualServer
  - Layering 🆕:
    - `zIndex` property (-4096 to 4096)
    - `zAsRelative` boolean
    - Sorting by z-index
  - Clipping:
    - `clipChildren` boolean
    - Scissor rect setup
  - Material:
    - Custom shader material
    - Override draw behavior
  - Notifications:
    - `NOTIFICATION_DRAW` (30)
    - `NOTIFICATION_VISIBILITY_CHANGED` (31)
    - `NOTIFICATION_TRANSFORM_CHANGED` (29)
    - Propagate to VisualServer on changes
  - Performance:
    - Dirty flag to avoid redundant updates
    - Transform caching
    - Batch updates

**Godot Alignment:**
- Implements `scene/2d/canvas_item.h`
- Godot's 2D foundation

**Files**: `Engine/Scene/CanvasItem.ts`

**Testing**:
- Create canvas items
- Draw shapes
- Test visibility toggle
- Transform updates
- Z-index sorting

---

#### Phase 18: CanvasLayer System 🆕

**Goal**: Layer stacking for UI/game separation

**What We'll Build:**
- `CanvasLayer` (extends Node):
  - Layer property:
    - `layer` integer (-128 to 127)
    - Default is 0
    - Higher layers drawn on top
  - Transform:
    - `offset` - pixel offset
    - `rotation` - layer rotation
    - `scale` - layer scale
    - Independent from parent transforms
  - Viewport:
    - `followViewportEnable` boolean
    - Follow viewport camera or not
    - `followViewportScale` multiplier
  - Custom viewport:
    - `customViewport` node reference
    - Render to specific viewport
  - Canvas RID:
    - Creates canvas in VisualServer
    - Children render to this canvas
    - Composited by layer order
  - Use cases:
    - Layer 0: Game world
    - Layer 100: HUD
    - Layer 200: Pause menu
    - Parallax backgrounds

**Godot Alignment:**
- Implements `scene/2d/canvas_layer.h`

**Files**: `Engine/Scene/CanvasLayer.ts`

**Testing**:
- Multiple layers
- Layer ordering
- Follow viewport
- Transform independence

---

#### Phase 19: Node2D Foundation

**Goal**: 2D transforms made easy

**What We'll Build:**
- `Node2D` (extends CanvasItem):
  - Transform properties:
    - `position` (Vector2)
    - `rotation` (radians)
    - `rotationDegrees` (helper)
    - `scale` (Vector2, default 1,1)
    - `globalPosition` (computed)
    - `globalRotation` (computed)
    - `globalScale` (computed)
  - Transform matrix:
    - Compute `Transform2D` from properties
    - `getTransform()` local transform
    - `getGlobalTransform()` with caching
    - `setGlobalTransform(transform)` inverse set
  - Transform helpers:
    - `translate(offset)` - move relative
    - `rotate(radians)` - rotate relative
    - `globalTranslate(offset)` - move in global space
    - `lookAt(point)` - point toward position
    - `getAngleTo(point)` - angle to point
  - Relative transform:
    - `getRelativeTransformToParent(parent)`
    - `toLocal(globalPoint)` - world to local
    - `toGlobal(localPoint)` - local to world
  - Z-index:
    - `zIndex` property (inherited from CanvasItem)
    - `zAsRelative` boolean
  - Transform propagation:
    - Dirty flag on change
    - Propagate to children
    - Update VisualServer
    - Cache global transform
    - Invalidate on parent change
  - Performance optimization:
    - Only update if dirty
    - Batch updates per frame
    - Notification-driven

**Godot Alignment:**
- Implements `scene/2d/node_2d.h`
- Base for all 2D game objects

**Files**: `Engine/Scene/Node2D.ts`

**Testing**:
- Set position, rotation, scale
- Test global transforms
- Transform hierarchy
- lookAt() method
- Transform propagation

---

### 🖼️ SECTION 4: Visual Content (Phases 20-24)

#### Phase 20: Texture System

**Goal**: Load and manage images

**What We'll Build:**
- `Texture` resource (extends Resource):
  - `getWidth()`, `getHeight()`
  - `getSize()` returns Vector2
  - WebGL texture RID
  - Flags:
    - Mipmaps enabled
    - Repeat/clamp
    - Filter (nearest, linear)
  - Methods:
    - `draw(canvas_item, pos, modulate?)`
    - `drawRect(canvas_item, rect, tile?, modulate?)`
- `ImageTexture` (extends Texture):
  - Create from Image data
  - `create(width, height, format)`
  - `setData(image)`
  - Upload to GPU
- `Image` class:
  - Raw pixel data
  - Format: RGBA8, RGB8, etc.
  - `load(path)` async loading
  - Resize, crop, flip operations
  - Generate mipmaps
- `TextureLoader` (ResourceFormatLoader):
  - Load PNG, JPG, WebP
  - Browser Image API integration
  - Canvas-based decoding
  - Format detection
- Texture Atlas Support:
  - `AtlasTexture` (extends Texture)
  - Region in larger texture
  - UVs calculation
  - Foundation for sprite sheets

**Godot Alignment:**
- Implements `scene/resources/texture.h` and `core/image.h`

**Files**: 
- `Engine/Resources/Texture.ts`
- `Engine/Resources/Image.ts`
- `Engine/Resources/ImageTexture.ts`
- `Engine/Resources/AtlasTexture.ts`
- `Engine/Loaders/TextureLoader.ts`

**Testing**:
- Load PNG images
- Create textures
- Draw textures
- Test filtering modes
- Atlas regions

---

#### Phase 21: Sprite & AnimatedSprite

**Goal**: Display images and animations

**What We'll Build:**
- `Sprite` node (extends Node2D):
  - `texture` property (Texture resource)
  - `centered` boolean (default true)
  - `offset` for fine positioning
  - `flipH`, `flipV` booleans
  - Region:
    - `regionEnabled` boolean
    - `regionRect` for sprite sheets
  - Implementation:
    - Override `_draw()`
    - Call VisualServer draw commands
    - Use transform from Node2D
    - Apply modulate from CanvasItem
- `AnimatedSprite` node (extends Node2D):
  - Animation system:
    - `frames` property (SpriteFrames resource)
    - `animation` string (current animation name)
    - `frame` integer (current frame index)
    - `playing` boolean
    - `fps` (frames per second)
  - Methods:
    - `play(animName?, backwards?)`
    - `stop()`
    - `isPlaying()`
  - Signals:
    - `animationFinished` - emitted at end
    - `frameChanged` - emitted each frame change
  - Processing:
    - Update frame based on delta time
    - Loop or stop at end
  - Sprite flipping and centering like Sprite
- `SpriteFrames` resource:
  - Store multiple named animations
  - Each animation is array of textures
  - `addAnimation(name)`
  - `addFrame(animation, texture, atPos?)`
  - `setAnimationSpeed(animation, fps)`
  - `setAnimationLoop(animation, loop)`

**Godot Alignment:**
- Implements `scene/2d/sprite.h` and `scene/2d/animated_sprite.h`

**Files**: 
- `Engine/Nodes/Sprite.ts`
- `Engine/Nodes/AnimatedSprite.ts`
- `Engine/Resources/SpriteFrames.ts`

**Testing**:
- Display sprite
- Flip sprite
- Region rect
- Play animations
- Animation looping
- Frame signals

---

#### Phase 22: Camera2D

**Goal**: View control and following

**What We'll Build:**
- `Camera2D` node (extends Node2D):
  - Camera activation:
    - `current` boolean - is this the active camera
    - `makeCurrent()` - activate this camera
  - Transform:
    - Use position from Node2D
    - `zoom` (Vector2, default 1,1)
    - `rotation` from Node2D
    - Calculate view matrix
  - Anchoring:
    - `anchor` property (CENTER, TOP_LEFT, etc.)
    - Offset from position
  - Limits:
    - `limitLeft`, `limitTop`, `limitRight`, `limitBottom`
    - Constrain camera position
    - `limitSmoothed` boolean
  - Following:
    - Automatically follows its position
    - Smoothing:
      - `smoothingEnabled` boolean
      - `smoothingSpeed` float
      - Lerp to target position
  - Drag margins (optional v1):
    - Dead zone in center
    - Camera only moves when target leaves zone
  - Screen shake (helper methods):
    - `addTrauma(amount)`
    - Shake based on trauma level
  - Viewport integration:
    - Updates Viewport's view matrix
    - Multiple cameras = switch active

**Godot Alignment:**
- Implements `scene/2d/camera_2d.h`

**Files**: `Engine/Nodes/Camera2D.ts`

**Testing**:
- Set as current camera
- Pan camera
- Zoom in/out
- Camera limits
- Smoothing

---

#### Phase 23: Viewport System

**Goal**: Render target abstraction

**What We'll Build:**
- `Viewport` node (extends Node):
  - Root of scene tree:
    - SceneTree owned by root Viewport
    - Can nest viewports for render-to-texture
  - Size:
    - `size` (Vector2)
    - `setSize(width, height)`
    - `setSizeOverride(enabled, size)`
  - Clear mode:
    - `clearMode` (ALWAYS, NEVER, ONLY_NEXT_FRAME)
    - `transparent` boolean
  - Rendering:
    - Own framebuffer (optional)
    - Render children to framebuffer
    - `getTexture()` returns viewport texture
  - Camera:
    - Track active Camera2D
    - Apply camera transform
    - View and projection matrices
  - Input:
    - Viewport receives input events
    - Transform input to viewport space
    - Propagate to nodes
  - Canvas:
    - Viewport is root of canvas tree
    - Multiple CanvasLayers render here
  - Update mode:
    - `ALWAYS`, `WHEN_VISIBLE`, `DISABLED`
  - Stretch:
    - Stretch mode (DISABLED, 2D, VIEWPORT)
    - Aspect mode (IGNORE, KEEP, etc.)
    - Handle window resizing

**Godot Alignment:**
- Implements `scene/main/viewport.h`

**Files**: `Engine/Scene/Viewport.ts`

**Testing**:
- Root viewport rendering
- Nested viewports
- Render to texture
- Camera integration
- Size override

---

#### Phase 24: 2D Batch Renderer

**Goal**: Efficient rendering of many sprites (Cherno Ep 46, 61-64)

**What We'll Build:**
- `Renderer2D` class:
  - Quad batching:
    - Single vertex buffer (dynamic)
    - Single index buffer
    - Max quads per batch (10,000+)
    - Automatic flushing when full
  - Texture slots:
    - Bind multiple textures (16-32 slots)
    - Shader samples array of textures
    - Pass texture index per vertex
    - Flush on texture overflow
  - Batch management:
    - Start batch
    - Add quad (position, size, texture, color, UV)
    - Flush batch to GPU
    - Statistics (draw calls, quad count)
  - Vertex format:
    - Position (vec3 for z-layering)
    - Color (vec4)
    - TexCoord (vec2)
    - TexIndex (float)
  - Shader:
    - Vertex shader transforms quads
    - Fragment shader samples correct texture
    - Color tinting
  - Sorting:
    - Sort by texture to minimize batches
    - Z-index for layering
    - Transparency (opaque first, then alpha)
  - Camera integration:
    - View-projection matrix uniform
    - Transform all quads
- `SubTexture2D` resource:
  - Reference to region in atlas
  - Stores UV coordinates
  - `createFromCoords(atlas, coords, cellSize)`
  - Use in batching
- Integration with VisualServer:
  - VisualServer uses Renderer2D for flushing
  - Canvas items -> draw commands -> batches

**Godot Alignment:**
- Implements batching concepts from `servers/visual/visual_server_raster.cpp`

**Files**: 
- `Engine/Renderer/Renderer2D.ts`
- `Engine/Resources/SubTexture2D.ts`
- `Engine/Renderer/Shaders/BatchQuad.ts`

**Testing**:
- Render 1000+ sprites
- Check draw call count
- Test texture atlases
- Verify sorting
- Performance profiling

---

### ⚛️ SECTION 5: Physics & Collision (Phases 25-27)

#### Phase 25: Physics2DServer Setup

**Goal**: Server-based physics architecture

**What We'll Build:**
- Choose physics engine:
  - **Box2D.js** (port of Box2D) - recommended
  - Or **Matter.js** (pure JS)
- `Physics2DServer` singleton:
  - World management:
    - `world_create()` returns RID
    - `world_set_active(world, active)`
    - Multiple worlds support
  - Space:
    - `space_create()` returns RID
    - Equivalent to physics world
    - `space_set_active(space, active)`
    - `space_step(space, delta)` - simulate
    - `space_set_param(space, param, value)` - gravity, etc.
  - Body management:
    - `body_create(mode)` returns RID
    - Modes: STATIC, KINEMATIC, RIGID, CHARACTER
    - `body_set_space(body, space)`
    - `body_set_shape(body, shapeRID)`
    - `body_set_param(body, param, value)` - mass, friction, etc.
    - `body_set_state(body, state, value)` - transform, velocity, etc.
    - `body_get_state(body, state)` - query state
  - Shape management:
    - `shape_create(type)` returns RID
    - Types: RECTANGLE, CIRCLE, CAPSULE, POLYGON
    - `shape_set_data(shape, data)` - size, radius, points, etc.
  - Collision detection:
    - `body_set_collision_layer(body, layer)` - 32-bit mask
    - `body_set_collision_mask(body, mask)` - what to detect
    - Layer/mask intersection check
  - Queries:
    - `space_intersect_point(space, point, maxResults)`
    - `space_intersect_shape(space, shape, transform, maxResults)`
    - `space_cast_motion(space, shape, transform, motion)`
  - Callbacks:
    - Collision callbacks to notify bodies
    - Contact information (point, normal, depth)
  - Integration with SceneTree:
    - Step physics in `_physicsProcess()`
    - Fixed timestep (60 Hz default)
- Physics material:
  - `PhysicsMaterial` resource
  - Friction, bounce, absorption
- Direct space state:
  - `Physics2DDirectSpaceState` for queries
  - Accessed via `getWorld2D().getDirectSpaceState()`

**Godot Alignment:**
- Implements `servers/physics_2d/physics_2d_server.h`
- Server pattern separates simulation from scene

**Files**: 
- `Engine/Servers/Physics2DServer.ts`
- `Engine/Resources/PhysicsMaterial.ts`

**Testing**:
- Create bodies and shapes
- Simulate world
- Test collisions
- Query system

---

#### Phase 26: Collision System 🆕

**Goal**: Collision detection and raycasting

**What We'll Build:**
- `CollisionObject2D` (extends Node2D):
  - Base class for physics bodies
  - Shape management:
    - `shapeOwnerAddShape(ownerId, shape)`
    - Multiple shapes per body
    - Shape transforms
  - Collision layers:
    - `collisionLayer` (32-bit mask) - what I am
    - `collisionMask` (32-bit mask) - what I detect
    - Helper methods: `getCollisionLayerBit()`, `setCollisionLayerBit()`
  - Signals:
    - `inputEvent` - when clicked
  - RID:
    - Body RID in Physics2DServer
    - Created on `_enterTree()`
- `CollisionShape2D` (extends Node2D):
  - Visual editor for shapes
  - `shape` property (Shape2D resource)
  - `disabled` boolean
  - `oneWayCollision` boolean
  - Debug drawing in editor
- Shape resources:
  - `Shape2D` base (extends Resource)
  - `RectangleShape2D` - size property
  - `CircleShape2D` - radius property
  - `CapsuleShape2D` - radius and height
  - `PolygonShape2D` - points array
  - `SegmentShape2D` - two points (edge)
  - Each creates corresponding Physics2DServer shape
- `RayCast2D` node (extends Node2D):
  - Raycasting:
    - `enabled` boolean
    - `castTo` (Vector2) - endpoint relative to position
    - `collideWithAreas`, `collideWithBodies` booleans
    - Updates each frame
  - Results:
    - `isColliding()` - did it hit something
    - `getCollider()` - what it hit (Object)
    - `getColliderShape()` - shape index
    - `getCollisionPoint()` - world position
    - `getCollisionNormal()` - surface normal
  - Filtering:
    - `collisionMask` - what to detect
    - `excludeParent` boolean
    - `addException(node)` - ignore specific bodies
  - Manual casting:
    - `forceRaycastUpdate()` - cast immediately
- `Area2D` node (extends CollisionObject2D):
  - Trigger volumes (no physics):
    - Detects overlapping bodies/areas
    - Doesn't affect physics simulation
  - Monitoring:
    - `monitoring` boolean - detect others
    - `monitorable` boolean - can be detected
  - Signals:
    - `bodyEntered(body)` / `bodyExited(body)`
    - `areaEntered(area)` / `areaExited(area)`
  - Properties:
    - `space_override` - can override gravity in area
    - `gravity`, `gravityVector` if overriding
    - `linearDamp`, `angularDamp` - damping in area
  - Use cases:
    - Trigger zones (level exit, checkpoint)
    - Damage areas
    - Detection zones for AI

**Godot Alignment:**
- Implements `scene/2d/collision_object_2d.h`
- `scene/2d/collision_shape_2d.h`
- `scene/2d/ray_cast_2d.h`
- `scene/2d/area_2d.h`

**Files**: 
- `Engine/Scene/CollisionObject2D.ts`
- `Engine/Nodes/CollisionShape2D.ts`
- `Engine/Resources/Shape2D.ts` (and subclasses)
- `Engine/Nodes/RayCast2D.ts`
- `Engine/Nodes/Area2D.ts`

**Testing**:
- Create collision shapes
- Test layer/mask filtering
- Raycast detection
- Area triggers
- Multiple shapes per body

---

#### Phase 27: Physics Bodies

**Goal**: Physical simulation nodes

**What We'll Build:**
- `PhysicsBody2D` (extends CollisionObject2D):
  - Common base for all physics bodies
  - Collision handling
- `StaticBody2D` (extends PhysicsBody2D):
  - Non-moving solid objects:
    - Walls, floors, platforms
    - Infinite mass
  - Properties:
    - `constantLinearVelocity` - moving platforms
    - `constantAngularVelocity` - rotating platforms
    - `physicsMaterial` - friction and bounce
  - Physics2DServer mode: STATIC
- `RigidBody2D` (extends PhysicsBody2D):
  - Fully simulated physics:
    - Gravity, forces, impulses
    - Collision response
  - Properties:
    - `mass` (kg)
    - `weight` (computed from mass and gravity)
    - `physicsMaterial`
    - `gravityScale` - multiply gravity
    - `linearVelocity`, `angularVelocity`
    - `linearDamp`, `angularDamp`
    - `sleeping` - can sleep when at rest
  - Mode:
    - `MODE_RIGID` - full simulation
    - `MODE_CHARACTER` - controlled but affected by forces
  - Methods:
    - `applyImpulse(impulse, position?)`
    - `applyCentralImpulse(impulse)`
    - `applyTorqueImpulse(torque)`
    - `addForce(force, position?)`
    - `addCentralForce(force)`
    - `setAxisVelocity(axisVelocity)`
  - Integration:
    - `integrateForces(state)` callback
    - Direct state access for custom physics
  - Signals:
    - `bodyShapeEntered(bodyRid, body, bodyShape, localShape)`
    - `bodyShapeExited(...)`
    - `bodyEntered(body)` / `bodyExited(body)` (simplified)
    - `sleeping_state_changed`
  - Contact monitoring:
    - `contactMonitor` boolean
    - `contactsReported` - max contacts to report
- `KinematicBody2D` (extends PhysicsBody2D): 🆕
  - User-controlled movement:
    - Not affected by forces
    - Detects collisions
    - Slides along surfaces
  - Movement:
    - `moveAndCollide(motion)` - basic move
      - Returns collision info
      - Stops on collision
    - `moveAndSlide(linearVelocity, upDirection?, ...)` - slide movement 🆕
      - Slides along surfaces
      - Returns velocity after sliding
      - Perfect for platformers
      - Parameters:
        - `stopOnSlope`, `maxSlides`, `floorMaxAngle`
    - `testMove(from, motion)` - test without moving
  - Collision info:
    - `getSlideCount()` - how many collisions
    - `getSlideCollision(index)` - get collision data
    - `isOnFloor()`, `isOnWall()`, `isOnCeiling()` 🆕
    - `getFloorVelocity()` - for moving platforms 🆕
  - Properties:
    - `safeMargin` - collision margin
  - Use cases:
    - Player characters
    - Controlled NPCs
    - Moving platforms (with collision)
- `KinematicCollision2D` class:
  - Collision result data
  - Collider, normal, position, etc.

**Godot Alignment:**
- Implements `scene/2d/physics_body_2d.h`
- All three body types match Godot

**Files**: 
- `Engine/Nodes/PhysicsBody2D.ts`
- `Engine/Nodes/StaticBody2D.ts`
- `Engine/Nodes/RigidBody2D.ts`
- `Engine/Nodes/KinematicBody2D.ts`
- `Engine/Physics/KinematicCollision2D.ts`

**Testing**:
- Static collision
- RigidBody falling
- Apply impulses
- KinematicBody movement
- move_and_slide()
- Area triggers
- Layer filtering

---

### 🎮 SECTION 6: Game Features (Phases 28-32)

#### Phase 28: TileMap System 🆕

**Goal**: Efficient tile-based levels

**What We'll Build:**
- `TileSet` resource (extends Resource):
  - Tile management:
    - `createTile(id)` - create tile ID
    - `tileSetTexture(id, texture)`
    - `tileSetRegion(id, rect)` - sprite sheet region
    - `tileSetName(id, name)`
  - Collision:
    - `tileSetShape(id, shapeIndex, shape)`
    - `tileAddShape(id, shape, transform, oneWay?)`
    - Multiple shapes per tile
  - Autotiling:
    - `tileSetTileMode(id, mode)` - SINGLE_TILE, AUTO_TILE, ATLAS_TILE
    - Bitmask for autotile matching
    - `tileSetAutotileBitmask(id, coord, bitmask)`
    - 3x3 neighbor matching
  - Properties:
    - Z-index per tile
    - Modulate color
    - Material override
  - Tile flags:
    - FLIP_H, FLIP_V, TRANSPOSE
- `TileMap` node (extends Node2D):
  - Grid properties:
    - `cellSize` (Vector2, e.g., 16x16)
    - `cellQuadrantSize` - chunk size for optimization
    - `tileSet` reference
  - Map data:
    - Sparse storage (dictionary of positions)
    - `setCell(x, y, tile, flipX?, flipY?, transpose?)`
    - `getCellv(position)` - get tile at position
    - `clearCell(x, y)`
    - `clear()` - clear all
  - World queries:
    - `worldToMap(worldPos)` - position to grid coords
    - `mapToWorld(gridPos)` - grid coords to position
    - `getCellv(position)` - get tile at position
  - Multiple layers:
    - Multiple TileMap nodes at different z-indices
    - Or multiple tile layers in one TileMap
  - Rendering:
    - Quadrant-based rendering (chunk optimization)
    - Only draw visible quadrants
    - Batch quads per material
    - Update dirty quadrants only
  - Collision:
    - Generate collision shapes from TileSet
    - Create StaticBody2D per quadrant
    - Update when tiles change
    - One-way collision support
  - Baking:
    - `updateBitmaskArea(position)` - update autotiles
    - `updateBitmaskRegion(rect)` - update region
    - `updateDirtyQuadrants()` - regenerate rendering
  - Use cases:
    - Level layout
    - Platforms
    - Walls and terrain
    - Background decoration

**Godot Alignment:**
- Implements `scene/2d/tile_map.h` and `scene/resources/tile_set.h`
- Essential for 2D games

**Files**: 
- `Engine/Resources/TileSet.ts`
- `Engine/Nodes/TileMap.ts`

**Testing**:
- Create tileset
- Place tiles
- Collision generation
- Autotiling
- Multiple layers
- Performance with large maps

---

#### Phase 29: Particle System 🆕

**Goal**: Visual effects (explosions, smoke, sparkles)

**What We'll Build:**
- `CPUParticles2D` (extends Node2D):
  - Particle system on CPU (easier, start here):
  - Emission:
    - `emitting` boolean
    - `amount` - max particles alive
    - `lifetime` - particle lifespan (seconds)
    - `oneShot` - emit once or continuously
    - `explosiveness` (0-1) - burst vs. steady
    - `randomness` (0-1) - timing variation
  - Emission shape:
    - POINT, SPHERE, BOX, POINTS, DIRECTED_POINTS
    - `emissionSphereRadius`, `emissionRectExtents`
    - `emissionPoints` array
    - `emissionNormals` array (for directed)
  - Direction:
    - `direction` (Vector3) - initial direction
    - `spread` (degrees) - cone angle
  - Velocity:
    - `initialVelocity` min/max
    - `linearAccel` - acceleration
    - `radialAccel` - toward/away from origin
    - `tangentialAccel` - perpendicular to radial
    - `damping` - slow down over lifetime
  - Angle:
    - `angle` min/max - initial rotation
    - `angleVelocity` - rotation speed
    - `angleAcceleration` - angular acceleration
  - Scale:
    - `scale` min/max - initial size
    - `scaleCurve` - size over lifetime
  - Color:
    - `color` - initial color
    - `colorRamp` - color gradient over lifetime
    - `colorInitialRamp` - random initial colors
  - Other:
    - `gravityPoint` and `gravityAmount` - attraction
    - `scaleAmount`, `scaleAmountRandom`
    - `hueVariation` - randomize hue
  - Rendering:
    - `texture` - particle sprite
    - Draw as quads with colors and sizes
    - Use Renderer2D batching
  - Processing:
    - Update all particles in `_process()`
    - Spawn new particles
    - Age particles, remove dead
    - Apply forces and movement
- `GPUParticles2D` (optional for v1) (extends Node2D):
  - Particle system on GPU (more particles):
  - Uses compute shaders or transform feedback
  - WebGL2 limitations (no compute shaders)
  - Could use transform feedback or instancing
  - Similar properties to CPUParticles2D
  - Much higher particle counts (100k+)
  - Consider for v2.0
- Particle materials:
  - `ParticlesMaterial` resource
  - Configure all particle parameters
  - Reusable across particle systems
- Use cases:
  - Fire, smoke, explosions
  - Magic effects
  - Weather (rain, snow)
  - Debris and gibs
  - UI effects (sparkles)

**Godot Alignment:**
- Implements `scene/2d/cpu_particles_2d.h`
- Matches property names and behavior

**Files**: 
- `Engine/Nodes/CPUParticles2D.ts`
- `Engine/Resources/ParticlesMaterial.ts` (optional)

**Testing**:
- Create explosion effect
- Continuous emitter (smoke)
- Color gradients
- Scale curves
- Different emission shapes
- Performance with many particles

---

#### Phase 30: Animation System

**Goal**: Animate properties over time

**What We'll Build:**
- `Tween` node (extends Node):
  - Simple property animations:
  - Methods:
    - `interpolateProperty(object, property, initialVal, finalVal, duration, transType, easeType, delay?)`
    - `interpolateMethod(object, method, initialVal, finalVal, duration, transType, easeType, delay?)`
    - `interpolateCallback(object, duration, callback)`
    - `start()` / `stop()` / `reset()`
    - `resume()` / `pause()`
    - `isActive()` / `isRunning()`
    - `stopAll()`, `resetAll()`
  - Transition types:
    - LINEAR, SINE, QUINT, QUART, QUAD, EXPO, ELASTIC, CUBIC, CIRC, BOUNCE, BACK
  - Ease types:
    - IN, OUT, IN_OUT, OUT_IN
  - Properties:
    - `repeat` boolean
    - `playbackProcessMode` (PHYSICS, IDLE)
    - `speedScale` - time scale
  - Signals:
    - `tweenStarted(object, key)`
    - `tweenStep(object, key, elapsed, value)`
    - `tweenCompleted(object, key)`
    - `tweenAllCompleted`
  - Use cases:
    - UI animations (fade, slide)
    - Smooth movement
    - Scaling effects
- `AnimationPlayer` node (extends Node):
  - Keyframe-based animations:
  - Animation library:
    - Multiple named animations
    - `addAnimation(name, animation)`
    - `getAnimation(name)`
    - `hasAnimation(name)`
    - `removeAnimation(name)`
  - Playback:
    - `play(name, customBlend?, customSpeed?, fromEnd?)`
    - `stop(reset?)`
    - `isPlaying()`
    - `getCurrentAnimation()`
    - `queue(name)` - queue animation after current
  - Tracks:
    - Multiple track types per animation
    - Value tracks (animate properties)
    - Method tracks (call methods at keyframes)
    - Audio tracks (play sounds)
    - Animation tracks (trigger other animations)
  - Position:
    - `currentAnimationPosition` - seek position
    - `currentAnimationLength`
    - `seek(position, update?)`
  - Speed:
    - `playbackSpeed` - time scale
    - Reverse playback (negative speed)
  - Blending:
    - `playbackDefaultBlendTime`
    - Smooth transitions between animations
  - Root motion:
    - `rootNode` - path to animated node
  - Signals:
    - `animationStarted(animName)`
    - `animationFinished(animName)`
    - `animationChanged(oldName, newName)`
- `Animation` resource:
  - Track data:
    - `addTrack(type)` - returns track index
    - `removeTrack(index)`
    - `getTrackCount()`
  - Track types:
    - VALUE - animate property
    - METHOD - call method
    - BEZIER - bezier curve value
    - AUDIO - play audio
    - ANIMATION - trigger animation
  - Track properties:
    - `trackSetPath(index, path)` - NodePath to property/method
    - `trackInsertKey(index, time, value, transition?)`
    - `trackRemoveKey(index, keyIndex)`
    - `trackGetKeyCount(index)`
    - `trackGetKeyTime(index, keyIndex)`
    - `trackGetKeyValue(index, keyIndex)`
  - Properties:
    - `length` - duration in seconds
    - `loop` boolean
    - `step` - keyframe snap resolution
  - Interpolation:
    - Nearest, linear, cubic per track
- Animation tree (optional v1):
  - `AnimationTree` node
  - Blend multiple animations
  - State machine
  - Consider for v2.0

**Godot Alignment:**
- Implements `scene/animation/tween.h` and `scene/animation/animation_player.h`

**Files**: 
- `Engine/Nodes/Tween.ts`
- `Engine/Nodes/AnimationPlayer.ts`
- `Engine/Resources/Animation.ts`

**Testing**:
- Tween position and color
- Easing functions
- Keyframe animations
- Multiple tracks
- Animation blending
- Method calls from animation

---

#### Phase 31: Audio System

**Goal**: Play sounds and music with Web Audio API

**What We'll Build:**
- `AudioServer` singleton:
  - Web Audio setup:
    - AudioContext management
    - Master bus (output)
    - Bus hierarchy with effects
  - Bus system:
    - `addBus(atPosition?)`, `removeBus(index)`
    - `getBusCount()`, `getBusName(index)`
    - `setBusSend(busIndex, sendBus)` - route to bus
    - `setBusVolume(busIndex, volumeDb)` - decibels
    - `setBusMute(busIndex, enable)`
    - `setBusSolo(busIndex, enable)`
  - Effects:
    - `addBusEffect(busIndex, effect)` - add AudioEffect
    - Effects: reverb, chorus, delay, filters, compressor
    - GainNode, BiquadFilterNode, etc.
  - Sample management:
    - `sample_create()` returns RID
    - `sample_set_data(rid, audioBuffer)` - AudioBuffer from Web Audio
    - Internal map: RID -> AudioBuffer
  - Voice (playback instance):
    - `voice_create(sample)` returns RID
    - `voice_play(voice)`
    - `voice_stop(voice)`
    - `voice_set_volume(voice, volume)`
    - `voice_set_pitch(voice, pitch)` - playback rate
    - `voice_set_pan(voice, pan)` - stereo pan (-1 to 1)
    - `voice_is_playing(voice)` check
  - 2D positional audio:
    - `voice_set_position(voice, position)` - world position
    - `voice_set_attenuation(voice, attenuation)` - distance model
    - PannerNode for spatialization
  - Global control:
    - `setGlobalVolume(volumeDb)`
    - `getGlobalVolume()`
  - Mixing:
    - Happens automatically via Web Audio graph
- `AudioSample` resource:
  - Short sound effects:
  - `data` - AudioBuffer
  - `load(path)` - load from WAV/OGG/MP3
  - `format`, `length`, `sampleRate` properties
  - RID to AudioServer sample
- `AudioStream` resource:
  - Streamed audio (music, long sounds):
  - `stream` - HTMLAudioElement or AudioBufferSourceNode
  - `load(path)` - load file
  - Streaming playback (doesn't load entire file)
- `AudioStreamPlayer` node (extends Node):
  - Non-positional playback:
  - Properties:
    - `stream` - AudioStream resource
    - `volumeDb` - volume in decibels
    - `pitch` - playback rate
    - `bus` - which bus to play on (default "Master")
    - `autoplay` - play on enter tree
  - Methods:
    - `play(fromPosition?)` - start playback
    - `stop()` - stop playback
    - `isPlaying()` check
    - `getPlaybackPosition()` - seconds
    - `seek(position)` - seek to time
  - Signals:
    - `finished` - emitted when done
  - Implementation:
    - Create AudioBufferSourceNode
    - Connect to bus gain node
    - Connect bus to destination
  - Use cases:
    - Music
    - UI sounds
    - Ambience
- `AudioStreamPlayer2D` node (extends Node2D):
  - Positional 2D audio:
  - Same properties as AudioStreamPlayer plus:
    - `maxDistance` - attenuation distance
    - `attenuation` - falloff curve (linear, inverse, exponential)
    - `pitchVariation` - randomize pitch slightly
  - Implementation:
    - Use PannerNode for spatialization
    - Update position based on Node2D transform
    - Listener position from Camera2D
    - Distance attenuation
  - Use cases:
    - Footsteps
    - Weapon sounds
    - Environmental sounds
- `SamplePlayer` node (simplified):
  - Just plays AudioSample (short sounds)
  - Similar API to AudioStreamPlayer
  - Optimized for short, repeated sounds
- Audio effects (optional for v1):
  - `AudioEffect` base resource
  - `AudioEffectReverb`, `AudioEffectChorus`, `AudioEffectDelay`
  - Web Audio nodes (ConvolverNode, DelayNode, etc.)

**Godot Alignment:**
- Implements `servers/audio_server.h`
- Similar bus architecture
- Matches audio node behavior

**Web Adaptation:**
- Use Web Audio API (AudioContext, AudioBuffer, etc.)
- HTMLAudioElement for streaming
- PannerNode for 2D audio
- No low-level driver code needed

**Files**: 
- `Engine/Servers/AudioServer.ts`
- `Engine/Resources/AudioSample.ts`
- `Engine/Resources/AudioStream.ts`
- `Engine/Nodes/AudioStreamPlayer.ts`
- `Engine/Nodes/AudioStreamPlayer2D.ts`
- `Engine/Audio/AudioEffect.ts` (optional)

**Testing**:
- Load and play sound
- Play music with looping
- Volume and pitch control
- 2D positional audio
- Multiple sounds at once
- Bus system and effects

---

#### Phase 32: Networking System

**Goal**: Multiplayer and network communication

**What We'll Build:**
- `PacketPeer` base class:
  - Abstract packet-based communication:
  - Methods:
    - `getAvailablePacketCount()` - packets in queue
    - `getPacket()` - get next packet (Uint8Array)
    - `putPacket(packet)` - send packet
  - Blocking vs. non-blocking
- `StreamPeer` base class:
  - Stream-based communication:
  - Methods:
    - `getAvailableBytes()`
    - `getU8()`, `getU16()`, `getU32()`, `getFloat()`, etc.
    - `putU8()`, `putU16()`, `putU32()`, `putFloat()`, etc.
    - `getString(bytes)`
    - `putString(string)`
  - Endianness handling
- `PacketPeerStream`:
  - Wraps StreamPeer as PacketPeer
  - Length prefix for packets
- `WebSocketPeer` (extends PacketPeer):
  - Browser WebSocket wrapper:
  - `connectToUrl(url)` - connect to server
  - `close(code?, reason?)`
  - `getConnectionState()` - connecting, open, closing, closed
  - `send(data)` - send packet
  - `poll()` - check for incoming data
  - Signals:
    - `connected`, `disconnected`, `dataReceived`, `error`
- `WebRTCPeer`:
  - WebRTC DataChannel wrapper:
  - Peer-to-peer connections
  - Requires signaling server for setup
  - Similar API to WebSocketPeer
  - `createOffer()`, `setRemoteDescription()`, etc.
- High-level multiplayer:
  - `NetworkedMultiplayerPeer` interface:
    - Abstract network backend
    - Methods: `poll()`, `getPacket()`, `putPacket()`
    - Properties: `transferMode` (reliable, unreliable)
  - `NetworkedMultiplayerWebSocket` implementation:
    - Client-server architecture
    - One server, multiple clients
    - Built on WebSocketPeer
  - `NetworkedMultiplayerWebRTC` implementation:
    - Peer-to-peer architecture
    - Mesh or star topology
    - Built on WebRTCPeer
- RPC system:
  - `@rpc` decorator:
    - Mark methods as RPC-callable
    - Modes: `any`, `authority`, `sync`
    - Examples:
      - `@rpc('any')` - anyone can call
      - `@rpc('authority')` - only server can call
  - RPC call:
    - `rpc(method, ...args)` - call on all peers
    - `rpcId(peerId, method, ...args)` - call on specific peer
    - `rpcUnreliable(method, ...args)` - unreliable mode
  - Property replication:
    - `@replicate` decorator (optional)
    - Automatically sync properties
    - Authority determines who can set
- `MultiplayerAPI` singleton:
  - Manages network state:
  - Properties:
    - `networkPeer` - current NetworkedMultiplayerPeer
    - `isNetworkServer()` - am I server
    - `getNetworkUniqueId()` - my peer ID
    - `getNetworkConnectedPeers()` - all peer IDs
  - RPC routing:
    - Parse incoming packets
    - Dispatch to correct node and method
    - Validation (can this peer call this method?)
  - Signals:
    - `networkPeerConnected(id)`
    - `networkPeerDisconnected(id)`
    - `connectedToServer` (client only)
    - `connectionFailed` (client only)
    - `serverDisconnected` (client only)
  - Authority system:
    - `getNetworkMaster()` on Node - who controls this node
    - `setNetworkMaster(peerId)`
    - Check authority for RPC calls
- Networked nodes:
  - `NetworkedNode` mixin (or base class):
  - Automatic property sync
  - RPC method registration
  - Authority checks
- Serialization:
  - Use JSON for packets (simple, compatible)
  - Binary format optional (more efficient)
  - Marshal/unmarshal Variant types

**Godot Alignment:**
- Implements `core/io/packet_peer.h` and `core/io/stream_peer.h`
- Similar to Godot's high-level multiplayer API
- RPC system mirrors Godot's `rpc()` and `rset()`

**Web Adaptation:**
- WebSocket for client-server (ws:// and wss://)
- WebRTC for peer-to-peer
- JSON for serialization (could add binary later)
- Signaling server needed for WebRTC

**Use Cases:**
- Multiplayer games (authoritative server)
- Real-time collaboration in editor
- Peer-to-peer gameplay (WebRTC)
- Chat systems
- Leaderboards and matchmaking

**Files**: 
- `Engine/Core/IO/PacketPeer.ts`
- `Engine/Core/IO/StreamPeer.ts`
- `Engine/Core/IO/WebSocketPeer.ts`
- `Engine/Core/IO/WebRTCPeer.ts`
- `Engine/Core/IO/NetworkedMultiplayerPeer.ts`
- `Engine/Scene/MultiplayerAPI.ts`
- Update `Engine/Core/Decorators.ts` (add `@rpc`)

**Testing**:
- WebSocket connection
- Send and receive packets
- RPC method calls
- Multiplayer game (pong)
- Authority system
- Peer connect/disconnect

---

### 🎨 SECTION 7: UI System (Phases 33-36)

#### Phase 33: Control Base Class

**Goal**: Foundation for all UI elements

**What We'll Build:**
- `Control` (extends CanvasItem):
  - Rect and sizing:
    - `rect_position`, `rect_size`
    - `rect_min_size` - minimum allowed size
    - `rect_global_position` (computed)
    - `get_rect()` returns Rect2
  - Anchors:
    - `anchor_left`, `anchor_right`, `anchor_top`, `anchor_bottom` (0.0 to 1.0)
    - Anchor to parent edges
    - Responsive positioning
  - Margins:
    - `margin_left`, `margin_right`, `margin_top`, `margin_bottom`
    - Offset from anchors
    - Together with anchors, define final rect
  - Anchor presets:
    - `set_anchors_preset(preset)` - TOP_LEFT, CENTER, FULL_RECT, etc.
    - Helper for common layouts
  - Size flags:
    - `size_flags_horizontal`, `size_flags_vertical`
    - FLAGS: FILL, EXPAND, SHRINK_CENTER, SHRINK_END
    - Used by containers for layout
  - Minimum size:
    - `get_minimum_size()` - virtual, override per control
    - `get_combined_minimum_size()` - with margins
    - `set_custom_minimum_size(size)` - manual override
  - Focus:
    - `focus_mode` - NONE, CLICK, ALL
    - `has_focus()`, `grab_focus()`, `release_focus()`
    - `focus_next`, `focus_previous` - tab order
    - `focus_neighbor_left`, `focus_neighbor_right`, etc. - directional navigation
  - Mouse:
    - `mouse_filter` - STOP, PASS, IGNORE
    - `mouse_default_cursor_shape`
    - `_gui_input(event)` virtual - handle input
    - `accept_event()` - stop propagation
  - Tooltip:
    - `hint_tooltip` - tooltip text
    - `_make_custom_tooltip(text)` virtual - custom tooltip
  - Theme:
    - `theme` - Theme resource
    - `add_color_override(name, color)`
    - `add_constant_override(name, constant)`
    - `add_font_override(name, font)`
    - `add_stylebox_override(name, stylebox)`
    - `get_color(name, type?)` - resolve from theme
  - Notifications:
    - `NOTIFICATION_RESIZED` (40)
    - `NOTIFICATION_MOUSE_ENTER` (41)
    - `NOTIFICATION_MOUSE_EXIT` (42)
    - `NOTIFICATION_FOCUS_ENTER` (43)
    - `NOTIFICATION_FOCUS_EXIT` (44)
    - `NOTIFICATION_THEME_CHANGED` (45)
  - Signals:
    - `gui_input(event)`
    - `mouse_entered` / `mouse_exited`
    - `focus_entered` / `focus_exited`
    - `resized`
    - `minimum_size_changed`
  - Layout:
    - `_notification(RESIZED)` - handle resize
    - Anchors recalculate position on parent resize
    - Margins adjust size

**Godot Alignment:**
- Implements `scene/gui/control.h`
- Anchor/margin system is Godot's key feature

**Files**: `Engine/Scene/Control.ts`

**Testing**:
- Create control
- Set anchors and margins
- Parent resize behavior
- Focus system
- Mouse input

---

#### Phase 34: Basic UI Nodes

**Goal**: Display-only UI elements

**What We'll Build:**
- `Label` (extends Control):
  - Text display:
    - `text` property (string)
    - `_draw()` implementation - render text
  - Alignment:
    - `align` - LEFT, CENTER, RIGHT
    - `valign` - TOP, CENTER, BOTTOM
  - Text properties:
    - `autowrap` - wrap to width
    - `clip_text` - clip overflow
    - `uppercase` - convert to uppercase
    - `percent_visible` - animate reveal (0.0 to 1.0)
    - `lines_skipped`, `max_lines_visible` - scroll
  - Font:
    - Get font from theme or override
    - `add_font_override("font", font)`
  - Color:
    - Get color from theme
    - `add_color_override("font_color", color)`
  - Minimum size:
    - Calculate from text size
  - Use canvas text rendering (for now):
    - `CanvasRenderingContext2D.fillText()`
    - Later: bitmap font system for better control
- `TextureRect` (extends Control):
  - Display texture:
  - `texture` property (Texture resource)
  - Stretch mode:
    - SCALE_ON_EXPAND, SCALE, TILE, KEEP, KEEP_CENTERED, KEEP_ASPECT, KEEP_ASPECT_CENTERED, KEEP_ASPECT_COVERED
  - Flip:
    - `flip_h`, `flip_v` booleans
  - Modulate:
    - `modulate` color tint (from CanvasItem)
  - `_draw()` implementation - draw texture rect
- `ColorRect` (extends Control):
  - Solid color fill:
  - `color` property
  - `_draw()` implementation - fill rect
- `Panel` (extends Control):
  - Styled container background:
  - Use `StyleBox` from theme
  - `panel` stylebox override
  - Draws background, can have border
  - Automatically provides theme context for children
- `ReferenceRect` (extends Control):
  - Editor-only rectangle outline
  - Shows layout boundaries
  - `border_color` property

**Godot Alignment:**
- Implements basic UI nodes from `scene/gui/`

**Files**: 
- `Engine/Nodes/UI/Label.ts`
- `Engine/Nodes/UI/TextureRect.ts`
- `Engine/Nodes/UI/ColorRect.ts`
- `Engine/Nodes/UI/Panel.ts`

**Testing**:
- Display text
- Text wrapping
- Display textures
- Stretch modes
- Color fill
- Panel styling

---

#### Phase 35: Interactive UI

**Goal**: User input controls

**What We'll Build:**
- `BaseButton` (extends Control):
  - Button base class:
  - States:
    - Normal, hovered, pressed, disabled
    - `pressed` boolean (for toggles)
    - `disabled` boolean
  - Button behavior:
    - `toggle_mode` - toggle on/off vs. momentary
    - `action_mode` - press on BUTTON_DOWN or BUTTON_UP
    - `button_mask` - which mouse buttons activate (left, right, etc.)
  - Groups:
    - `group` - ButtonGroup resource
    - Radio button behavior (only one pressed in group)
  - Input handling:
    - `_gui_input()` override
    - Mouse hover, press, release
    - Emit signals
  - Signals:
    - `pressed` - clicked
    - `button_down`, `button_up`
    - `toggled(buttonPressed)` - for toggle mode
  - Methods:
    - `is_hovered()`, `is_pressed()`
    - `set_pressed(pressed)`, `set_disabled(disabled)`
- `Button` (extends BaseButton):
  - Standard button:
  - `text` property
  - `icon` property (Texture)
  - Alignment:
    - `align` - left, center, right
    - `icon_align` - left or right of text
  - Styling:
    - StyleBox for each state (normal, hover, pressed, disabled)
    - Get from theme or override
    - `add_stylebox_override("normal", stylebox)`
  - Flat mode:
    - `flat` boolean - no background, only on hover
  - `_draw()` implementation:
    - Draw stylebox background
    - Draw icon
    - Draw text
    - Apply modulate based on state
- `CheckBox` (extends Button):
  - Checkbox with checkmark icon:
  - `toggle_mode` = true
  - `pressed` is checked state
  - `_draw()` draws checkbox icon
  - Get icons from theme (checked, unchecked, checked_disabled, unchecked_disabled)
- `CheckButton` (extends Button):
  - Toggle button (on/off switch):
  - Like CheckBox but styled differently
  - Icon on right side
- `OptionButton` (extends Button):
  - Dropdown selector:
  - Items:
    - `add_item(label, id?)`
    - `set_item_text(index, text)`
    - `set_item_metadata(index, metadata)`
    - `get_item_count()`, `get_item_text(index)`
    - `select(index)`, `get_selected()`
  - Popup:
    - PopupMenu for dropdown (Phase 36 or later)
    - Show on click
  - Signals:
    - `item_selected(index)`
- `LineEdit` (extends Control):
  - Single-line text input:
  - Text:
    - `text` property
    - `placeholder_text` - shown when empty
    - `max_length` - character limit
  - Editing:
    - `editable` boolean
    - `secret` boolean - password mode (show *)
    - `caret_position` - cursor position
    - `selection_from`, `selection_to`
  - Input handling:
    - `_gui_input()` - keyboard input
    - Handle text entry, backspace, delete
    - Cursor movement (arrows, home, end)
    - Selection (shift + arrows)
    - Copy/paste (ctrl+C, ctrl+V)
  - Methods:
    - `select_all()`, `clear()`
    - `append_at_cursor(text)`
  - Signals:
    - `text_changed(newText)`
    - `text_entered(text)` - on Enter key
  - `_draw()`:
    - Draw background stylebox
    - Draw text with cursor
    - Draw selection highlight
- `TextEdit` (extends Control):
  - Multi-line text editor (optional for v1):
  - Similar to LineEdit but multiple lines
  - Scrolling support
  - Syntax highlighting (later)
- `HSlider`, `VSlider` (extends Range):
  - Slider controls:
  - Inherit from `Range` base class:
    - `min_value`, `max_value`, `step`, `value`
    - `ratio` (0.0 to 1.0)
  - Dragging:
    - `_gui_input()` - mouse drag
    - Update value
  - `_draw()`:
    - Draw background (grabber area)
    - Draw grabber (handle)
  - Signals:
    - `value_changed(value)` (from Range)
    - `drag_started`, `drag_ended`

**Godot Alignment:**
- Implements interactive controls from `scene/gui/`

**Files**: 
- `Engine/Nodes/UI/BaseButton.ts`
- `Engine/Nodes/UI/Button.ts`
- `Engine/Nodes/UI/CheckBox.ts`
- `Engine/Nodes/UI/OptionButton.ts`
- `Engine/Nodes/UI/LineEdit.ts`
- `Engine/Nodes/UI/Range.ts`
- `Engine/Nodes/UI/HSlider.ts`, `Engine/Nodes/UI/VSlider.ts`

**Testing**:
- Click buttons
- Toggle checkboxes
- Text input and editing
- Slider dragging
- Disabled state
- Button groups (radio)

---

#### Phase 36: Layout Containers

**Goal**: Automatic child layout

**What We'll Build:**
- `Container` (extends Control):
  - Base class for all containers:
  - Queue sort:
    - `queue_sort()` - mark layout dirty
    - `_notification(SORT_CHILDREN)` - rebuild layout
  - Fit child in rect:
    - `fit_child_in_rect(child, rect)` - resize and position child
  - Virtual methods:
    - `_notification(SORT_CHILDREN)` - override to layout children
  - Signals:
    - `sort_children` - emitted when layout needed
  - Mouse filter:
    - Pass through by default (don't block clicks)
- `BoxContainer` base (extends Container):
  - Stack children horizontally or vertically:
  - Alignment:
    - `alignment` - BEGIN, CENTER, END
  - Separation:
    - `add_constant_override("separation", pixels)` - spacing between children
  - Layout algorithm:
    - Calculate minimum size from children
    - Distribute remaining space to EXPAND children
    - Apply size flags (FILL, EXPAND, SHRINK_CENTER, SHRINK_END)
    - Position children in sequence
  - `_notification(SORT_CHILDREN)` implementation
- `VBoxContainer` (extends BoxContainer):
  - Vertical stacking (top to bottom)
- `HBoxContainer` (extends BoxContainer):
  - Horizontal stacking (left to right)
- `GridContainer` (extends Container):
  - Grid layout:
  - `columns` - number of columns
  - Children fill grid left-to-right, top-to-bottom
  - Equal cell sizes (largest child determines size)
  - Separation between cells
- `MarginContainer` (extends Container):
  - Add margins around single child:
  - `margin_left`, `margin_right`, `margin_top`, `margin_bottom` constants
  - Get from theme or override
  - Shrinks child rect by margins
- `CenterContainer` (extends Container):
  - Center single child:
  - `use_top_left` - align to top-left instead of center
  - Centers child in available space
- `ScrollContainer` (extends Container):
  - Scrollable area for large content:
  - Scroll bars:
    - `h_scroll`, `v_scroll` - HScrollBar, VScrollBar nodes
    - `scroll_horizontal`, `scroll_vertical` - current scroll values
    - `scroll_horizontal_enabled`, `scroll_vertical_enabled`
  - Automatic scrollbars:
    - Show when content larger than container
  - Methods:
    - `get_h_scrollbar()`, `get_v_scrollbar()`
    - `set_h_scroll(value)`, `set_v_scroll(value)`
  - Input:
    - Mouse wheel scrolling
    - Touch scrolling (optional)
  - Clipping:
    - Clip children to container rect
- `SplitContainer`, `HSplitContainer`, `VSplitContainer` (optional for v1):
  - Resizable split between two children
  - Drag divider to resize
  - Consider for v2.0
- `TabContainer` (optional for v1):
  - Tabbed interface
  - Switch between children
  - Consider for v2.0

**Godot Alignment:**
- Implements container nodes from `scene/gui/`
- Layout algorithm matches Godot's

**Files**: 
- `Engine/Scene/Container.ts`
- `Engine/Nodes/UI/BoxContainer.ts`
- `Engine/Nodes/UI/VBoxContainer.ts`
- `Engine/Nodes/UI/HBoxContainer.ts`
- `Engine/Nodes/UI/GridContainer.ts`
- `Engine/Nodes/UI/MarginContainer.ts`
- `Engine/Nodes/UI/CenterContainer.ts`
- `Engine/Nodes/UI/ScrollContainer.ts`

**Testing**:
- VBox and HBox layout
- Size flags (expand, fill)
- Grid layout
- Margins and centering
- Scrolling large content
- Nested containers

---

### 📦 SECTION 8: Scene Management (Phases 37-38)

#### Phase 37: Scene Serialization

**Goal**: Save and load scenes to/from JSON

**What We'll Build:**
- `SceneSerializer` class:
  - Scene to JSON:
    - `serialize(node)` - convert node tree to JSON
    - Recursive traversal of children
    - For each node:
      - Type (class name)
      - Name
      - Properties (using PropertyInfo)
      - Children (recursive)
      - Groups
      - Owner reference
  - Property serialization:
    - Use `_getPropertyList()` from Object
    - Filter by STORAGE usage flag
    - Serialize by type:
      - Primitives: direct value
      - Vector2, Color, etc.: object notation
      - Resource: path reference (external) or inline (internal)
      - Object: NodePath reference
  - Resource handling:
    - External resources (separate files): `"res://path/to/resource"`
    - Internal resources (embedded): inline with ID
    - Sub-resources: resources used only by this scene
  - JSON format:
    - Root object with metadata
    - Nodes array (flat list with parent indices)
    - Or nested structure (children as array property)
  - Example JSON structure:
    ```json
    {
      "type": "Node2D",
      "name": "Player",
      "properties": {
        "position": {"x": 100, "y": 200},
        "scale": {"x": 1, "y": 1}
      },
      "children": [
        {
          "type": "Sprite",
          "name": "Sprite",
          "properties": {
            "texture": "res://assets/player.png",
            "centered": true
          }
        }
      ]
    }
    ```
- `SceneDeserializer` class:
  - JSON to scene:
    - `deserialize(json)` - returns Node
    - Create nodes by type name (use ObjectTypeDB)
    - Set properties
    - Restore parent-child relationships
    - Set owner references
    - Add to groups
  - Resource loading:
    - Load external resources via ResourceLoader
    - Reconstruct internal resources
    - Share resources by path (cache)
  - Error handling:
    - Missing node types
    - Missing resources
    - Invalid property values
  - Instance modifications:
    - Track changes from base scene
    - Apply modifications after instancing
- Scene format considerations:
  - Human-readable JSON (vs. binary)
  - Version number for compatibility
  - Metadata: Godot version, date saved
  - Load hints for resources

**Godot Alignment:**
- JSON version of Godot's `.tscn` text format
- Similar structure and concepts
- Property system enables automatic serialization

**Files**: 
- `Engine/Scene/SceneSerializer.ts`
- `Engine/Scene/SceneDeserializer.ts`

**Testing**:
- Serialize simple scene
- Deserialize and verify structure
- Save and load from file
- External resources
- Nested nodes
- Property types

---

#### Phase 38: PackedScene Resource

**Goal**: Instancing and scene inheritance

**What We'll Build:**
- `PackedScene` resource (extends Resource):
  - Scene data:
    - Internal representation (JSON or optimized format)
    - Store serialized scene data
  - Methods:
    - `pack(node)` - pack node tree into PackedScene
    - `instance(editState?)` - create instance from PackedScene
    - `canInstance()` - check if valid
    - `getState()` - get SceneState object
  - Loading:
    - ResourceLoader can load `.scene.json` files
    - Returns PackedScene resource
  - Instancing:
    - Create new node tree from data
    - Each instance is independent
    - But shares resources (textures, etc.)
- `SceneState` class:
  - Low-level scene representation:
  - Node data arrays:
    - Node types, names, parents, owners
    - Property names and values
    - Groups
  - Connection data:
    - Signal connections to save/restore
  - Methods:
    - `getNodeCount()`, `getNodeType(index)`, `getNodeName(index)`
    - `getNodePropertyCount(index)`, `getNodePropertyName(index, propIndex)`
    - `getNodePropertyValue(index, propIndex)`
    - `getConnectionCount()`, `getConnectionSource(index)`
  - Used by PackedScene internally
- Scene inheritance (optional for v1):
  - Base scene:
    - Create base scene (e.g., Enemy.scene.json)
  - Inherited scene:
    - Inherits from base
    - Modifications tracked
    - Only save differences
  - Instancing inherited scene:
    - Load base scene
    - Apply modifications
  - Editable instances:
    - Instance made editable in editor
    - Can modify instance children
  - Consider for v2.0 if time permits
- Change tracking:
  - Track modifications to instance:
    - Property changes
    - Added/removed nodes
    - Connection changes
  - Used for inherited scenes
  - Used for scene diffing

**Godot Alignment:**
- Implements `scene/resources/packed_scene.h`
- Core feature for scene system

**Files**: 
- `Engine/Resources/PackedScene.ts`
- `Engine/Scene/SceneState.ts`

**Testing**:
- Pack and instance scene
- Multiple instances
- Modifications to instances
- Save PackedScene to file
- Load from file
- Scene inheritance (if implemented)

---

### 🛠️ SECTION 9: Editor Foundation (Phases 39-44)

#### Phase 39: ImGui Integration

**Goal**: Editor UI framework (Cherno Ep 15-16, 22)

**What We'll Build:**
- ImGui setup:
  - Install `imgui-js` package
  - Initialize ImGui context
  - Setup WebGL renderer for ImGui
  - Font loading (default + custom fonts)
- `ImGuiLayer` class:
  - Layer in application:
    - Render after game
    - Handle input events
    - Update ImGui state
  - Frame management:
    - `newFrame()` - start ImGui frame
    - `render()` - render ImGui to screen
    - `endFrame()` - finish frame
  - Input handling:
    - Convert engine input to ImGui input
    - Keyboard, mouse events
    - Set IO state
  - Context management:
    - Create and destroy context
    - Multiple contexts if needed
- Docking and viewports:
  - Enable docking:
    - `ConfigFlags.DockingEnable`
    - Dockable windows
    - Save/load dock layout
  - Main menu bar:
    - `BeginMainMenuBar()` / `EndMainMenuBar()`
    - File, Edit, View menus
  - DockSpace:
    - Central docking area
    - Dock windows into space
    - Save layout to file
  - Multi-viewport (optional):
    - `ConfigFlags.ViewportsEnable`
    - Pop windows out to OS windows
    - May have browser limitations
- Dark theme:
  - `StyleColorsDark()`
  - Custom color scheme
  - Match Godot's look (optional)
- Input blocking:
  - Check if ImGui wants input:
    - `IO.WantCaptureMouse` - don't send to game
    - `IO.WantCaptureKeyboard`
  - Block game input when editor focused

**Godot Alignment:**
- Different from Godot (Godot uses own UI)
- But similar to many engines (Unity, Unreal debug UI)

**Files**: 
- `Engine/ImGui/ImGuiLayer.ts`
- `Engine/ImGui/ImGuiRenderer.ts`
- `Editor/EditorApplication.ts`

**Testing**:
- Render ImGui window
- Docking functionality
- Input handling
- Save/load layout
- Multiple windows

---

#### Phase 40: Framebuffer & Editor Viewport

**Goal**: Render game to texture for editor (Cherno Ep 71, 73)

**What We'll Build:**
- `Framebuffer` class:
  - WebGL framebuffer:
    - Create FBO
    - Attach color texture
    - Attach depth/stencil renderbuffer (optional)
    - Check completeness
  - Multiple attachments:
    - Color attachment 0, 1, 2, etc.
    - Depth attachment
    - Stencil attachment
  - Methods:
    - `bind()` / `unbind()`
    - `resize(width, height)` - recreate textures
    - `getColorAttachment(index)` - get texture
    - `readPixel(x, y, attachment)` - read single pixel (for picking)
  - Specifications:
    - Width, height
    - Color format (RGBA8, RGBA16F, etc.)
    - Depth/stencil format
    - Sample count (for MSAA, if supported)
- Editor viewport rendering:
  - Render game to framebuffer:
    - Set framebuffer as render target
    - Render scene tree
    - Unbind framebuffer
  - Display in ImGui:
    - Get texture from framebuffer
    - `ImGui.Image(texture, size)`
    - Display in viewport panel
  - Resize handling:
    - Detect viewport panel size change
    - Resize framebuffer
    - Update game viewport size
    - Maintain aspect ratio (optional)
- Entity ID buffer (for picking):
  - Second color attachment:
    - Render entity IDs as colors
    - Integer format (R32I)
  - Shader modification:
    - Output entity ID to second attachment
    - Unique ID per node
  - Reading:
    - `readPixel()` at mouse position
    - Convert color back to ID
    - Map ID to node

**Godot Alignment:**
- Similar to Godot's editor viewport
- Uses same framebuffer concepts

**Files**: 
- `Engine/Renderer/Framebuffer.ts`
- `Editor/Panels/Viewport2DPanel.ts`

**Testing**:
- Create framebuffer
- Render to texture
- Display in ImGui
- Resize handling
- Read pixels
- Entity ID rendering

---

#### Phase 41: Editor Camera

**Goal**: Separate camera for editor view

**What We'll Build:**
- `EditorCamera` class:
  - Camera for editor:
    - Position, zoom, rotation
    - Independent from game cameras
    - Not a Node (doesn't live in scene tree)
  - Controls:
    - Pan:
      - Middle mouse drag or Space + Left mouse
      - Move camera position
    - Zoom:
      - Mouse wheel
      - Adjust zoom level
      - Zoom toward mouse cursor
    - Rotation (optional):
      - Rarely needed for 2D editor
  - View matrix:
    - Calculate view matrix
    - Apply to renderer
    - Transform viewport rendering
  - Focus:
    - `focusOn(node)` - center on node
    - `frameSelection()` - fit selected nodes in view
  - Constraints:
    - Limit zoom (min/max)
    - Snap to pixels (optional, for pixel art)
  - Gizmo rendering:
    - Render grid
    - Render origin axes
    - Render rulers (optional)
- Grid rendering:
  - Draw grid in viewport:
    - Major and minor lines
    - Spacing based on zoom
    - Fade at distance
    - Configurable color
  - Snap to grid:
    - Round positions to grid
    - Configurable grid size
    - Toggle on/off
- Viewport overlay:
  - Draw on top of game:
    - Node outlines
    - Selection highlights
    - Gizmos
    - Safe areas (optional)

**Godot Alignment:**
- Similar to Godot's 2D editor camera
- Panning and zooming behavior

**Files**: 
- `Editor/EditorCamera.ts`
- `Editor/EditorGrid.ts`

**Testing**:
- Pan camera
- Zoom in/out
- Zoom toward cursor
- Focus on node
- Grid rendering
- Grid snapping

---

#### Phase 42: Scene Tree Panel

**Goal**: Hierarchy view and node management (Cherno Ep 84)

**What We'll Build:**
- `SceneTreePanel` class:
  - Tree view:
    - `ImGui.TreeNode()` for hierarchy
    - Recursive rendering of nodes
    - Indent levels for children
    - Expand/collapse nodes
    - Save expand state
  - Node display:
    - Icon per node type (optional)
    - Node name
    - Type indicator (grayed, smaller font)
    - Warning icons (missing resources, etc.)
  - Selection:
    - Click to select node
    - Multi-select (Ctrl+Click, Shift+Click)
    - Highlight selected
    - Sync with viewport selection
  - Context menu:
    - Right-click node
    - Add Child Node
    - Duplicate
    - Delete
    - Rename
    - Change Type (advanced)
    - Copy Node Path
    - Show in File System
  - Drag-drop reordering:
    - `ImGui.BeginDragDropSource()`
    - Drag node to new parent
    - Reorder siblings
    - Visual feedback during drag
  - Add node dialog:
    - Search for node type
    - Tree of all node types
    - Create and add to tree
    - `CreateNodeDialog` class
  - Rename dialog:
    - Inline rename or popup
    - Validate name (no duplicates at same level)
  - Filtering:
    - Search box to filter by name
    - Show only matching nodes and ancestors
  - Scene root:
    - Display scene root node
    - Load different scene
    - New scene

**Godot Alignment:**
- Matches Godot's Scene Tree dock
- Same functionality and behavior

**Files**: 
- `Editor/Panels/SceneTreePanel.ts`
- `Editor/Dialogs/CreateNodeDialog.ts`

**Testing**:
- Display node hierarchy
- Select nodes
- Add/remove nodes
- Rename nodes
- Drag-drop reordering
- Context menu actions
- Multi-selection

---

#### Phase 43: Inspector Panel

**Goal**: Property editing (Cherno Ep 85-89)

**What We'll Build:**
- `InspectorPanel` class:
  - Property display:
    - Show properties of selected node
    - Group properties by category
    - `ImGui.CollapsingHeader()` for groups
  - Auto-generate UI from PropertyInfo:
    - Iterate `_getPropertyList()`
    - Create editor for each property type:
      - Bool: Checkbox
      - Int: DragInt or InputInt
      - Float: DragFloat or InputFloat
      - String: InputText
      - Vector2: DragFloat2
      - Color: ColorEdit4
      - Enum: Combo
      - Resource: ResourcePicker
      - Object reference: NodePicker
      - File path: file browser button
  - Property editors:
    - `PropertyEditor` base class
    - Subclass per type
    - `draw(property, object)` method
    - Custom editors for complex types
  - Property hints:
    - Use hint from PropertyInfo:
      - RANGE: slider with min/max
      - ENUM: dropdown with options
      - FILE: file picker
      - DIR: directory picker
      - MULTILINE_TEXT: multiline input
      - COLOR_NO_ALPHA: RGB color picker
  - `@export` decorator:
    - Mark properties for editor export:
      - `@export() position: Vector2 = new Vector2();`
      - Automatically adds PropertyInfo
      - Specify hint: `@export({hint: PropertyHint.RANGE, hintString: "0,100"})`
    - Implemented in decorators
  - Value changes:
    - Set property on object immediately
    - Or apply on EndEdit for undo/redo
    - Mark node as modified
  - Undo/redo:
    - Track property changes
    - Create undo/redo actions
    - `UndoRedo` system
  - Resource editing:
    - Edit resource properties inline
    - Expand/collapse resource section
    - Quick load resource file
- `UndoRedo` class:
  - Action system:
    - `createAction(name)`
    - `addDoMethod(object, method, ...args)`
    - `addUndoMethod(object, method, ...args)`
    - `addDoProperty(object, property, value)`
    - `addUndoProperty(object, property, value)`
    - `commitAction()` - finalize action
  - Undo/redo:
    - `undo()` - undo last action
    - `redo()` - redo undone action
    - `clear()` - clear history
    - `getVersion()` - current version number (for dirty check)
  - History:
    - Action stack
    - Limit history size
    - Action merging (combine similar actions)
  - Shortcuts:
    - Ctrl+Z: Undo
    - Ctrl+Shift+Z / Ctrl+Y: Redo

**Godot Alignment:**
- Matches Godot's Inspector dock
- @export decorator like GDScript export

**Files**: 
- `Editor/Panels/InspectorPanel.ts`
- `Editor/PropertyEditors/PropertyEditor.ts` (and subclasses)
- `Editor/UndoRedo.ts`
- `Engine/Core/Decorators.ts` (add @export)

**Testing**:
- Display node properties
- Edit properties
- Property hints (range, enum)
- @export decorator
- Undo/redo property changes
- Resource editing
- Multi-node editing (advanced)

---

#### Phase 44: Transform Gizmos

**Goal**: Visual manipulation in viewport (Cherno Ep 93)

**What We'll Build:**
- Gizmo integration:
  - ImGuizmo library (optional):
    - Install `imguizmo` package
    - Or custom implementation
  - Gizmo rendering:
    - Overlay on viewport
    - Render after game
    - Interactive handles
- `TransformGizmo` class:
  - Gizmo modes:
    - Translate: move position
    - Rotate: change rotation
    - Scale: adjust scale
    - Toggle with toolbar buttons (Q, W, E, R keys)
  - Gizmo space:
    - Local: relative to object rotation
    - Global: world space aligned
    - Toggle with keyboard (X key)
  - Handles:
    - X axis (red), Y axis (green), Z axis (blue for 3D)
    - Center handle (move in all directions)
    - Rotation circle
    - Scale squares on axes
  - Interaction:
    - Mouse hover highlights handle
    - Click and drag to transform
    - Apply to selected node(s)
    - Update in real-time
  - Snapping:
    - Snap to grid for translation
    - Snap to angle for rotation (e.g., 15°)
    - Snap for scale (e.g., 0.1 increments)
    - Hold Ctrl to enable/disable snap
    - Configure snap values
  - Multi-selection:
    - Transform multiple nodes together
    - Use center of selection as pivot
    - Or transform each around own pivot
  - Undo/redo:
    - Create action on drag start
    - Store initial transforms
    - Commit action on drag end
    - Store final transforms
- Gizmo rendering (custom):
  - Draw axes as lines/arrows:
    - Render to viewport
    - Scale based on camera zoom
    - Always same screen size
  - Hit testing:
    - Check mouse over handle
    - Raycast or screen space check
  - Visual feedback:
    - Highlight on hover
    - Change cursor
    - Show snap points

**Godot Alignment:**
- Similar to Godot's transform tools
- Translate, rotate, scale modes

**Files**: 
- `Editor/Gizmos/TransformGizmo.ts`
- Update `Editor/Panels/Viewport2DPanel.ts`

**Testing**:
- Translate nodes with gizmo
- Rotate nodes
- Scale nodes
- Local vs. global space
- Snapping
- Multi-selection transform
- Undo/redo

---

### ✨ SECTION 10: Editor Polish (Phases 45-48)

#### Phase 45: Content Browser

**Goal**: Asset management (Cherno Ep 101-103)

**What We'll Build:**
- `ContentBrowserPanel` class:
  - File system view:
    - Directory tree on left (optional)
    - File grid/list on right
    - Navigate folders
    - Breadcrumb navigation
  - File display:
    - Icon per file type
    - File name
    - File size, date modified (details view)
    - Grid view vs. list view toggle
  - Thumbnails:
    - Generate for textures:
      - Load texture
      - Render to small canvas
      - Cache thumbnail
    - Show texture preview
    - Placeholder for other types
  - File operations:
    - Create new folder
    - Create new resource (scene, script, etc.)
    - Rename file/folder
    - Delete file/folder
    - Move/copy files (drag-drop or cut/paste)
    - Reveal in file explorer (if possible)
  - Context menu:
    - Right-click file:
      - Open
      - Rename
      - Delete
      - Copy Path
      - Show in File System
      - Reimport (for imported assets)
  - Drag-drop to scene:
    - Drag texture to viewport: creates Sprite
    - Drag scene to viewport: instances scene
    - Drag audio to scene: creates AudioStreamPlayer
    - `ImGui.BeginDragDropSource()` and target
  - Resource inspection:
    - Click resource to select
    - Show in inspector
    - Quick preview panel (optional)
  - Search and filtering:
    - Search box for file names
    - Filter by file type
  - Import settings:
    - Import dialog for new assets
    - Configure import options
    - Reimport on settings change
  - Favorites:
    - Mark folders as favorites
    - Quick access list

**Godot Alignment:**
- Similar to Godot's FileSystem dock
- Asset import system

**Files**: 
- `Editor/Panels/ContentBrowserPanel.ts`
- `Editor/Thumbnails/ThumbnailGenerator.ts`
- `Editor/Import/ImportDialog.ts`

**Testing**:
- Browse folders
- Display files with icons
- Thumbnails for textures
- Create/rename/delete files
- Drag-drop to scene
- Import assets
- Search and filter

---

#### Phase 46: Play/Stop Mode

**Goal**: Test game in editor

**What We'll Build:**
- Play mode system:
  - Play button:
    - Serialize current scene to temp
    - Create separate "game" SceneTree
    - Load scene into game tree
    - Start game loop
    - Switch viewport to game view
  - Stop button:
    - Stop game loop
    - Destroy game SceneTree
    - Restore editor scene from temp
    - Switch viewport to editor view
  - Pause button:
    - Pause game SceneTree
    - Keep editor running
    - Resume on unpause
  - Scene running indicator:
    - Highlight play button
    - Show FPS counter
    - Show running time
  - Runtime vs. editor separation:
    - Editor scene: being edited
    - Game scene: running game
    - No crosstalk between them
    - Editor camera vs. game camera
  - Input routing:
    - Game mode: input goes to game
    - Editor mode: input goes to editor
    - Toggle focus
  - Hot reload (advanced):
    - Reload scripts while running
    - Preserve game state (tricky)
    - Consider for v2.0
  - Play from scene:
    - Play current scene
    - Or play main scene (project setting)
    - Quick launch specific scene
  - Play from here (advanced):
    - Play scene with specific node as root
    - Editor feature for testing parts
- Project settings:
  - `ProjectSettings` singleton:
    - Main scene path
    - Window size
    - Input actions
    - Physics settings
    - Rendering settings
  - Load from `project.json` file
  - Save changes from editor
  - Settings dialog in editor

**Godot Alignment:**
- Similar to Godot's play/stop system
- Matches project settings concept

**Files**: 
- `Editor/PlayMode.ts`
- `Engine/Core/ProjectSettings.ts`
- Update `Editor/EditorApplication.ts`

**Testing**:
- Play scene
- Stop and restore
- Pause game
- Scene modifications not affected
- Input routing
- Project settings

---

#### Phase 47: Mouse Picking & Selection

**Goal**: Click to select nodes in viewport (Cherno Ep 96-99)

**What We'll Build:**
- Entity ID rendering:
  - Already have from Phase 40:
    - Framebuffer with entity ID attachment
    - Shader outputs entity ID
  - Entity ID assignment:
    - Each node gets unique ID
    - Object ID from Object class
    - Pass ID to shader
    - Render to ID buffer
- Mouse picking:
  - Click in viewport:
    - Get mouse position in viewport
    - Convert to framebuffer coordinates
    - Read pixel from entity ID attachment
    - Get entity ID from pixel color
    - Map ID to node object
    - Select that node
  - Picking implementation:
    - `readPixel(x, y, attachment)` from Framebuffer
    - Async read (WebGL limitation)
    - Or sync read with `readPixels()` + blocking
  - Edge cases:
    - Clicked on empty space: deselect
    - Clicked on multiple overlapping: topmost
    - Invalid ID: ignore
- Selection system:
  - Selection manager:
    - Track selected nodes (array)
    - Single or multi-selection
    - `select(node, additive?)`
    - `deselect(node)`
    - `clearSelection()`
    - `getSelectedNodes()`
  - Selection signals:
    - `selectionChanged` signal
    - Update Inspector panel
    - Update Scene Tree panel
  - Selection highlighting:
    - Draw outline around selected nodes:
      - Render selection box
      - Thickness, color
      - Dashed line (optional)
    - Render after game
- Rectangle selection (optional):
  - Click and drag to draw rect:
    - Select all nodes within rect
    - Check node bounds vs. rect
    - Additive with Shift
  - Visual rect during drag:
    - Draw selection rectangle
    - Update in real-time

**Godot Alignment:**
- Similar to Godot's node selection
- Entity ID technique common in game editors

**Files**: 
- `Editor/Selection.ts`
- Update `Editor/Panels/Viewport2DPanel.ts`
- `Editor/Rendering/SelectionRenderer.ts`

**Testing**:
- Click nodes to select
- Multi-select with Ctrl
- Deselect by clicking empty
- Selection highlight
- Selection sync with Scene Tree
- Rectangle selection (if implemented)

---

#### Phase 48: Project Settings

**Goal**: Configure project

**What We'll Build:**
- Project structure:
  - `project.json` file:
    - Project metadata (name, version)
    - Main scene path
    - Window settings
    - Input map
    - Physics settings
    - Rendering settings
    - Audio settings
    - Network settings
  - Load on project open
  - Save on change
- Project settings dialog:
  - ImGui window:
    - Tabs for categories:
      - General
      - Display
      - Input Map
      - Physics
      - Rendering
      - Audio
      - Network
  - General settings:
    - Project name
    - Main scene
    - Icon (optional)
  - Display settings:
    - Window size (width, height)
    - Fullscreen, borderless
    - VSync
    - FPS limit
  - Input Map editor:
    - List of actions
    - Add/remove actions
    - Assign keys/buttons to actions
    - Multiple inputs per action
    - Deadzone for analog
  - Physics settings:
    - Default gravity
    - Physics FPS (fixed timestep)
    - Solver iterations
  - Rendering settings:
    - MSAA samples
    - Anisotropic filtering
    - Max lights (if applicable)
    - Batch size
  - Audio settings:
    - Master volume
    - Bus configuration
  - Network settings:
    - Default ports
    - Encryption
  - Import settings:
    - Texture import defaults
    - Audio import defaults
- Export settings:
  - Export presets:
    - HTML5 export
    - Desktop (Electron wrapper, optional)
    - Mobile (Cordova, optional)
  - Optimization:
    - Minification
    - Tree shaking
    - Asset compression
  - PWA settings:
    - Manifest file
    - Service worker
    - Offline support

**Godot Alignment:**
- Similar to Godot's Project Settings dialog
- Matches structure and options

**Files**: 
- `Engine/Core/ProjectSettings.ts`
- `Editor/Dialogs/ProjectSettingsDialog.ts`
- `Editor/Export/ExportDialog.ts`

**Testing**:
- Open settings dialog
- Edit settings
- Save and reload
- Input map configuration
- Export project
- PWA generation

---

### 🎯 SECTION 11: Scripting & Advanced (Phases 49-52)

#### Phase 49: TypeScript Node Scripts

**Goal**: Attach code to nodes (Cherno Ep 82-83)

**What We'll Build:**
- Script system:
  - `ScriptInstance` interface:
    - Methods: `_ready()`, `_process(delta)`, `_physicsProcess(delta)`
    - Property access
    - Method calls
  - Node script attachment:
    - `script` property on Node
    - Set script instance
    - Lifecycle methods called automatically
- `@node` decorator:
  - Mark class as node script:
    ```typescript
    @node()
    class PlayerController extends Node2D {
      @export() speed: number = 200;
      
      _ready() {
        console.log("Player ready!");
      }
      
      _process(delta: number) {
        const input = Input.getInstance();
        if (input.isActionPressed("move_right")) {
          this.position.x += this.speed * delta;
        }
      }
    }
    ```
  - Register with ObjectTypeDB
  - Available in editor node list
- Node access from script:
  - `this` is the node:
    - Access node properties directly
    - `this.position`, `this.visible`, etc.
  - Get other nodes:
    - `this.getNode("Path/To/Node")` - by path
    - `this.getParent()`, `this.getChild(0)` - hierarchy
  - Access tree:
    - `this.getTree()` - SceneTree
    - `this.getTree().getRoot()` - root
- Signal connections:
  - Connect signals in code:
    ```typescript
    _ready() {
      this.connect("body_entered", this, "_onBodyEntered");
    }
    
    _onBodyEntered(body: Node) {
      console.log("Hit:", body.getName());
    }
    ```
  - Type-safe signal definitions (advanced)
- Hot reload:
  - Reload script on change:
    - Watch script files
    - Reload module
    - Re-instantiate scripts
    - Preserve state (tricky)
  - Development mode feature
- Script editor integration (optional):
  - Open script in external editor
  - Or embedded code editor (Monaco, CodeMirror)
  - Syntax highlighting
  - Auto-complete (from engine API)
  - Consider for v2.0

**Godot Alignment:**
- Similar to GDScript attached to nodes
- TypeScript instead of GDScript

**Files**: 
- `Engine/Core/ScriptInstance.ts`
- `Engine/Core/Decorators.ts` (add @node)
- `Editor/ScriptEditor.ts` (optional)

**Testing**:
- Create script class
- Attach to node
- _ready() and _process() called
- Access node properties
- Get other nodes
- Connect signals
- @export properties in inspector

---

#### Phase 50: Visual Shaders (Optional)

**Goal**: Node-based shader creation

**What We'll Build:**
- Visual shader system (v2.0 feature):
  - Node graph for shaders:
    - Input nodes (vertex position, UV, color, etc.)
    - Output nodes (position, color, normal, etc.)
    - Operation nodes (add, multiply, mix, etc.)
    - Function nodes (sin, cos, noise, etc.)
    - Texture sample nodes
  - Graph editor:
    - Visual node editor in ImGui
    - Connect nodes with lines
    - Preview output
  - Code generation:
    - Generate GLSL from graph
    - Compile to shader
    - Apply to materials
  - Built-in node types:
    - Math, Vector, Color operations
    - Textures, samplers
    - Vertex and fragment stage nodes
  - Presets:
    - Common shader effects
    - Toon shading, outline, dissolve, etc.

**Note**: This is complex and optional for v1.0. Consider for v2.0 if there's time.

**Godot Alignment:**
- Similar to Godot's VisualShader resource

**Files**: 
- `Engine/Resources/VisualShader.ts`
- `Editor/Panels/VisualShaderEditor.ts`

**Testing**: (If implemented)
- Create visual shader
- Connect nodes
- Generate GLSL
- Apply to sprite

---

#### Phase 51: Profiler & Debugger

**Goal**: Performance and debugging tools

**What We'll Build:**
- Profiler:
  - FPS counter:
    - Display current FPS
    - Frame time (ms)
    - Update rate
  - Performance graphs:
    - FPS over time
    - Frame time graph
    - Memory usage (if available)
    - Draw calls, triangle count
  - Profiling markers:
    - `Profiler.begin(name)` / `Profiler.end(name)`
    - Measure code sections
    - Display timing breakdown
    - Flame graph (optional)
  - Node count statistics:
    - Total nodes in tree
    - Nodes by type
    - Processing nodes count
  - Physics statistics:
    - Active bodies
    - Collision pairs
    - Physics time
  - Renderer statistics:
    - Draw calls
    - Triangles rendered
    - Texture switches
    - Batch efficiency
- Debugger:
  - Remote debugger (optional):
    - Connect to running game
    - Inspect scene tree remotely
    - Set breakpoints in scripts
    - Step through code
    - View variables
  - Console:
    - Output log in editor
    - Show all print() calls
    - Error messages
    - Filter by level
  - Node inspector:
    - Select running node
    - View properties live
    - Modify for testing
- Performance overlay:
  - In-game overlay:
    - Toggle with key (F3)
    - FPS counter
    - Memory usage
    - Node count
    - Custom stats
  - Customizable display

**Godot Alignment:**
- Similar to Godot's debugger and profiler
- Monitoring features

**Files**: 
- `Engine/Core/Profiler.ts`
- `Editor/Panels/ProfilerPanel.ts`
- `Editor/Debugger/Debugger.ts`
- `Engine/Debug/PerformanceOverlay.ts`

**Testing**:
- Display FPS and frame time
- Profile code sections
- View statistics
- Performance graphs
- Memory monitoring

---

#### Phase 52: Export System

**Goal**: Package game for distribution

**What We'll Build:**
- HTML5 export:
  - Bundle all assets:
    - Pack scenes, scripts, resources
    - Generate asset manifest
    - Embed or separate files
  - Build optimization:
    - Minify JavaScript
    - Tree shaking (remove unused code)
    - Compress assets (textures, audio)
    - Bundle splitting (code, assets)
  - Index.html generation:
    - Canvas setup
    - Loading screen
    - Engine initialization
    - Game start
  - Asset loading:
    - Preload critical assets
    - Streaming for large assets
    - Progress bar
- PWA support:
  - Progressive Web App:
    - `manifest.json` file:
      - App name, description, icon
      - Display mode (fullscreen, standalone)
      - Theme colors
    - Service worker:
      - Cache assets for offline play
      - Update strategy
      - Background sync (optional)
    - Install prompt:
      - "Add to Home Screen"
      - App-like experience
  - Installability:
    - Works offline
    - Runs in separate window
    - App icon on device
- Optimization:
  - Texture atlasing:
    - Combine small textures
    - Reduce draw calls
    - Generate at export time
  - Audio compression:
    - Convert to web formats (Opus, AAC)
    - Optimize file sizes
  - Code splitting:
    - Lazy load editor code (don't include in game)
    - Separate engine from game code
  - Compression:
    - Gzip or Brotli compression
    - Served by web server
- Export templates:
  - Customizable export:
    - Custom HTML template
    - Custom CSS styling
    - Custom loading screen
    - Custom splash screen
- Desktop export (optional):
  - Electron wrapper:
    - Package as desktop app
    - Windows, Mac, Linux
    - Native file system access
    - Window management
  - Tauri alternative (Rust-based, lighter)
- Mobile export (optional):
  - Cordova wrapper:
    - iOS and Android apps
    - Access device features
    - App store distribution
  - CapacitorJS alternative

**Godot Alignment:**
- Similar to Godot's export system
- HTML5 export specifically

**Files**: 
- `Editor/Export/HTML5Exporter.ts`
- `Editor/Export/PWAExporter.ts`
- `Editor/Export/AssetPacker.ts`
- `Editor/Export/ExportTemplates/*` (HTML/CSS templates)

**Testing**:
- Export simple game
- Run exported HTML
- Test offline (PWA)
- Install as PWA
- Check file sizes
- Performance of exported game

---

## 📚 Appendix

### Technology Stack Summary

- **Core Language**: TypeScript
- **Build Tool**: Vite
- **Rendering**: WebGL2
- **Editor UI**: imgui-js
- **Physics**: Box2D.js or Matter.js
- **Audio**: Web Audio API
- **Networking**: WebSocket, WebRTC
- **Gizmos**: ImGuizmo (or custom)

### Key Differences from Pure Cherno

1. **Godot's Object/Node/Resource hierarchy** instead of ECS
2. **VisualServer pattern** (server architecture)
3. **Godot's Signal system** instead of basic events
4. **SceneTree** as the central manager
5. **get/set + PropertyInfo** property system

### Key Differences from Pure Godot

1. **TypeScript** instead of C++/GDScript
2. **WebGL2** instead of OpenGL/Vulkan
3. **JSON scenes** instead of binary `.scn`
4. **Browser APIs** instead of OS layer
5. **Simpler** (no GDScript VM, no complex module system)

### Learning Path

This plan teaches you:

1. **Game loop fundamentals** (Cherno's strength)
2. **Scene graph architecture** (Godot's strength)
3. **Rendering pipelines** (Cherno's strength)
4. **Editor development** (Both)
5. **Property/type systems** (Godot's strength)
6. **Batch rendering optimization** (Cherno's strength)
7. **Server pattern** (Godot's strength)
8. **UI systems** (Godot's strength)
9. **Physics integration**
10. **Audio and networking**
11. **Tooling and workflow**

### Estimated Timeline

- **Phases 1-14 (Foundation + Scene System)**: 3-4 months
- **Phases 15-24 (Rendering)**: 3-4 months
- **Phases 25-32 (Physics + Game Features)**: 3-4 months
- **Phases 33-48 (UI + Editor)**: 4-5 months
- **Phases 49-52 (Polish)**: 1-2 months

**Total**: 12-18 months (working part-time) or 6-12 months (full-time)

### Success Metrics

By the end, you should be able to:

- ✅ Create a 2D game entirely in your engine
- ✅ Use the visual editor for scene design
- ✅ Write TypeScript scripts for game logic
- ✅ Implement physics-based gameplay
- ✅ Add UI and menus
- ✅ Include audio and particle effects
- ✅ Export to web (HTML5/PWA)
- ✅ Support basic multiplayer (with networking)

### Example Projects to Build

1. **Platformer**: Physics, animation, input, camera
2. **Top-down shooter**: Audio, particles, pathfinding
3. **Multiplayer pong**: Networking, sync, RPC
4. **Tower defense**: UI, tilemap, pathfinding
5. **Visual novel**: UI, scripting, save system

---

## 🎯 Next Steps

1. **Start with Phase 1**: Project setup
2. **Work incrementally**: Complete each phase before moving on
3. **Test thoroughly**: Each phase should have working examples
4. **Document as you go**: Code comments and README files
5. **Build small games**: Test features in real scenarios
6. **Iterate and refine**: Don't aim for perfection in v1.0
7. **Community**: Share progress, get feedback
8. **Have fun!**: This is a learning journey

---

**Good luck building your game engine! 🚀**