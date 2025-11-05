<!-- 4dcfa3bb-2130-4fce-8d9c-a6051f93821a 7bf24dbd-0de5-49c0-b6a6-eddc3e0676e1 -->
# Web Game Engine - Phase-by-Phase Implementation Roadmap

## Architecture Foundation (Godot Reference)

This plan implements Godot's proven patterns in TypeScript/WebGL:

- **Core hierarchy**: Object → Reference → Resource, Object → Node → CanvasItem → Node2D
- **Server architecture**: Separate concerns (VisualServer, PhysicsServer, AudioServer)
- **SceneTree**: Central lifecycle manager with notifications
- **Property system**: Dynamic get/set with type information
- **Signals**: Event system integrated into Object
- **RID system**: Lightweight handles for server resources

**Key Godot files referenced**: `core/object.h`, `core/variant.h`, `scene/main/node.h`, `servers/visual_server.h`

---

## Phase 1: Foundation & Application Loop

### Goal

Establish project structure and get a basic game loop running that can log output and update at 60 FPS.

### Godot Reference

- `main/main.cpp` - initialization sequence
- `core/os/os.h` - platform abstraction and main loop

### Files to Create

- `package.json` - dependencies (TypeScript, Vite, dev tools)
- `tsconfig.json` - TypeScript configuration with decorators enabled
- `vite.config.ts` - build tool setup
- `index.html` - entry HTML file
- `Engine/Core/Application.ts` - main application class
- `Sandbox/SandboxApp.ts` - test application
- `Sandbox/main.ts` - entry point

### Implementation Process

**1.1 Project Setup**

- Initialize npm project with TypeScript and Vite
- Configure TypeScript for ES2020+ with decorators and strict mode
- Set up Vite for hot module reload and dev server

**1.2 Application Architecture**

- Design Application class with lifecycle methods: `init()`, `run()`, `update()`, `shutdown()`
- Implement main loop using `requestAnimationFrame()`
- Add running state and frame timing
- Create abstract interface that Sandbox can extend

**1.3 Entry Point Pattern**

- Create factory function pattern `createApplication()` in Sandbox
- Bootstrap application from main.ts
- Handle initialization errors gracefully

### Success Criteria

- ✅ `npm run dev` starts development server
- ✅ Browser opens to blank page with no console errors
- ✅ Console logs "Application initialized" and frame updates
- ✅ Page title changes to "Game Engine"
- ✅ TypeScript compilation has no errors

### What You Should Understand

- How game loops work with requestAnimationFrame
- TypeScript module system and imports
- Vite's development workflow
- Factory pattern for application creation

---

## Phase 2: Logging System

### Goal

Implement multi-level logging with color-coded output for debugging engine vs game code.

### Godot Reference

- `core/print_string.h` - print functions with different severities
- `core/error_macros.h` - error reporting system

### Files to Create

- `Engine/Core/Log.ts` - logging utility class

### Files to Modify

- `Engine/Core/Application.ts` - integrate logging

### Implementation Process

**2.1 Log Class Design**

- Define log levels: Trace, Info, Warn, Error, Critical
- Implement static logger instances for Engine and Client
- Add timestamp formatting
- Implement color-coded console output using CSS

**2.2 Integration**

- Replace all console.log calls with Log API
- Add log level filtering (development vs production)
- Create helper macros/functions for common patterns

### Success Criteria

- ✅ Different log levels show in different colors
- ✅ Can distinguish Engine logs from Client logs
- ✅ Logs include timestamps
- ✅ Can filter log output by level
- ✅ Critical errors stand out visually

### What You Should Understand

- Logging importance in engine development
- Console API and CSS styling
- Static class patterns in TypeScript
- Conditional compilation for production builds

---

## Phase 3: Variant System

### Goal

Build a dynamic type system that can hold any value type, enabling Godot-style property flexibility.

### Godot Reference

- `core/variant.h` - dynamic type system (lines 74-453)
- `core/variant.cpp` - type conversion and operations

### Files to Create

- `Engine/Core/Variant.ts` - variant type class
- `Engine/Core/PropertyInfo.ts` - property metadata structure

### Implementation Process

**3.1 Variant Type Enum**

- Define all supported types: NIL, BOOL, INT, REAL, STRING, VECTOR2, RECT2, COLOR, OBJECT, etc.
- Match Godot's type enumeration

**3.2 Variant Class**

- Create union type storage
- Implement type checking methods: `getType()`, `is()`
- Add conversion methods: `asBool()`, `asInt()`, `asString()`, etc.
- Handle type coercion rules

**3.3 PropertyInfo Structure**

- Define property metadata: name, type, hint, hint_string, usage flags
- Create property hint enums: NONE, RANGE, ENUM, FILE, DIR, etc.
- Define usage flags: STORAGE, EDITOR, NETWORK

### Success Criteria

- ✅ Can create Variant from any value type
- ✅ Type checking works correctly
- ✅ Conversion between compatible types works
- ✅ Can describe properties with PropertyInfo
- ✅ Invalid conversions are caught

### What You Should Understand

- Dynamic typing in statically-typed languages
- Union types in TypeScript
- Type coercion strategies
- Metadata-driven systems

---

## Phase 4: Object Base Class & Type System

### Goal

Create the root Object class that all engine classes inherit, with reflection and property access.

### Godot Reference

- `core/object.h` - base object class (lines 29-649)
- `core/object_type_db.h` - type registration system

### Files to Create

- `Engine/Core/Object.ts` - base object class
- `Engine/Core/ObjectTypeDB.ts` - type database singleton

### Implementation Process

**4.1 Object ID System**

- Implement unique ID generation for all objects
- Create global object registry
- Add lookup by ID functionality

**4.2 Property System**

- Implement `get(name: string): Variant` method
- Implement `set(name: string, value: Variant): void` method
- Create property list management
- Add validation and change notifications

**4.3 Type Reflection**

- Implement type name system: `getType()`, `getTypeName()`
- Add inheritance checking: `isType(type)`
- Create type registration in ObjectTypeDB

**4.4 Metadata Storage**

- Add arbitrary metadata attachment
- Implement `getMeta()`, `setMeta()`, `hasMeta()`

### Success Criteria

- ✅ Every Object has unique ID
- ✅ Can look up any Object by ID
- ✅ Properties accessible via get/set
- ✅ Type system tracks inheritance
- ✅ Can check if object is of specific type
- ✅ Metadata storage works

### What You Should Understand

- Reflection and introspection
- Property-based architecture
- Type registration patterns
- Object lifecycle management

---

## Phase 5: Signal System

### Goal

Implement Godot's powerful signal system for event-driven communication between objects.

### Godot Reference

- `core/object.h` - signal methods (connect, emit, disconnect)
- Signal binding system in Object class

### Files to Create

- `Engine/Core/Signal.ts` - signal class

### Files to Modify

- `Engine/Core/Object.ts` - integrate signal support

### Implementation Process

**5.1 Signal Definition**

- Define signal as event emitter with typed arguments
- Create signal registration system
- Add signal metadata (name, parameter info)

**5.2 Connection System**

- Implement `connect(signal, target, method, binds, flags)` method
- Add connection flags: DEFERRED, ONESHOT, PERSIST
- Create connection tracking
- Implement `disconnect()` and `disconnectAll()`

**5.3 Emission System**

- Implement `emit(signal, ...args)` method
- Handle deferred vs immediate emission
- Process oneshot connections (auto-disconnect)
- Add argument validation

**5.4 Signal Introspection**

- Implement `getSignalList()` to list available signals
- Add `getSignalConnectionList()` for debugging
- Check if signal exists: `hasSignal()`

### Success Criteria

- ✅ Can define signals on any Object
- ✅ Can connect signals to methods
- ✅ Emit triggers all connected callbacks
- ✅ Oneshot connections disconnect after one call
- ✅ Deferred signals work correctly
- ✅ Can disconnect specific connections

### What You Should Understand

- Event-driven architecture
- Observer pattern
- Callback binding and context
- Deferred execution patterns

---

## Phase 6: Reference Counting & Resources

### Goal

Implement automatic memory management for resources using reference counting.

### Godot Reference

- `core/reference.h` - reference counted objects
- `core/resource.h` - loadable/saveable resources
- `core/ref_ptr.h` - smart pointer implementation

### Files to Create

- `Engine/Core/Reference.ts` - reference counted base
- `Engine/Core/Resource.ts` - resource base class
- `Engine/Resources/ResourceCache.ts` - resource manager
- `Engine/Core/Ref.ts` - smart pointer wrapper

### Implementation Process

**6.1 Reference Class**

- Extend Object with reference counter
- Implement `reference()` and `unreference()` methods
- Add automatic deletion when count reaches zero
- Handle initialization state

**6.2 Ref Smart Pointer**

- Create template/generic Ref<T> class
- Implement automatic reference/unreference in constructor/destructor
- Add operator overloading (or TypeScript equivalents)
- Handle null references safely

**6.3 Resource Class**

- Extend Reference with resource functionality
- Add resource path property
- Implement resource identification
- Add `duplicate()` method

**6.4 ResourceCache**

- Implement global resource cache by path
- Add `load()` and `preload()` methods
- Handle resource reloading
- Implement cache cleanup

### Success Criteria

- ✅ Resources automatically freed when no longer used
- ✅ Can load resource from cache by path
- ✅ Ref<T> properly manages reference counts
- ✅ No manual memory management needed
- ✅ Circular references handled (weak refs)

### What You Should Understand

- Reference counting vs garbage collection
- Smart pointer patterns
- Resource management strategies
- Caching and preloading

---

## Phase 7: Math Library

### Goal

Build comprehensive 2D math library with vectors, matrices, and transforms.

### Godot Reference

- `core/math/math_2d.h` - Vector2, Rect2, Matrix32
- `core/math/vector3.h` - Vector3
- `core/color.h` - Color class

### Files to Create

- `Engine/Math/Vector2.ts` - 2D vector
- `Engine/Math/Vector3.ts` - 3D vector (for future 3D)
- `Engine/Math/Rect2.ts` - 2D rectangle
- `Engine/Math/Matrix32.ts` - 2D 3x2 affine transform
- `Engine/Math/Transform2D.ts` - transform wrapper
- `Engine/Math/Color.ts` - RGBA color
- `Engine/Math/MathUtils.ts` - utility functions

### Implementation Process

**7.1 Vector2**

- Implement x, y properties
- Add arithmetic operations: add, subtract, multiply, divide
- Implement geometric operations: length, normalize, dot, cross
- Add utility methods: angle, rotate, reflect

**7.2 Matrix32 (2D Transform)**

- Implement 3x2 affine transformation matrix
- Add basis vectors and origin
- Implement matrix multiplication
- Add transform point/vector methods
- Implement inverse, orthonormalize

**7.3 Rect2**

- Implement position and size
- Add intersection testing
- Implement containment checks
- Add union and clip operations

**7.4 Color**

- Implement RGBA storage (0-1 float range)
- Add color space conversions (RGB, HSV)
- Implement color blending
- Add common color constants

### Success Criteria

- ✅ All math operations produce correct results
- ✅ Vector normalization works
- ✅ Matrix transformations apply correctly
- ✅ Rectangle operations work (contains, intersects)
- ✅ Color conversions accurate

### What You Should Understand

- 2D vector mathematics
- Affine transformations
- Matrix multiplication
- Color theory and spaces

---

## Phase 8: Node System & SceneTree

### Goal

Implement Godot's core node hierarchy system with lifecycle notifications.

### Godot Reference

- `scene/main/node.h` - node class (lines 29-291)
- `scene/main/scene_main_loop.h` - scene tree manager

### Files to Create

- `Engine/Scene/Node.ts` - node base class
- `Engine/Scene/SceneTree.ts` - tree manager

### Files to Modify

- `Engine/Core/Application.ts` - integrate SceneTree

### Implementation Process

**8.1 Node Hierarchy**

- Implement parent/children relationships
- Add `addChild()`, `removeChild()`, `getChild()` methods
- Implement node paths: `getNode(path)`
- Add owner system for scene tracking

**8.2 Lifecycle Notifications**

- Define notification constants: ENTER_TREE, EXIT_TREE, READY, PROCESS
- Implement `_notification()` method
- Add notification propagation through tree
- Implement `_ready()` callback

**8.3 Processing System**

- Add process mode: idle vs physics
- Implement `_process(delta)` callback
- Implement `_physicsProcess(delta)` callback
- Add enable/disable processing

**8.4 Groups System**

- Implement `addToGroup()`, `removeFromGroup()`
- Add group tracking in SceneTree
- Implement `getNodesInGroup()`
- Add `callGroup()` for batch operations

**8.5 SceneTree Manager**

- Create singleton tree manager
- Implement tree traversal
- Add frame processing loop
- Handle node activation/deactivation

### Success Criteria

- ✅ Can build node hierarchies
- ✅ Node paths work correctly
- ✅ _ready() called in correct order
- ✅ _process() called every frame
- ✅ Groups work for batch operations
- ✅ Removing nodes cleans up properly

### What You Should Understand

- Tree data structures
- Scene graph architecture
- Lifecycle management
- Notification patterns

---

## Phase 9: Window & Input System

### Goal

Abstract platform windowing and implement comprehensive input handling.

### Godot Reference

- `core/os/input.h` - input singleton
- `core/os/input_event.h` - input event hierarchy
- `core/input_map.h` - action mapping

### Files to Create

- `Engine/Core/Window.ts` - window abstraction
- `Engine/Core/Input.ts` - input singleton
- `Engine/Core/InputEvent.ts` - event hierarchy
- `Engine/Core/InputMap.ts` - action mapping

### Files to Modify

- `Engine/Core/Application.ts` - create window and input

### Implementation Process

**9.1 Window Abstraction**

- Create Window interface
- Implement HTML5Window using canvas
- Handle resize events
- Add fullscreen support

**9.2 InputEvent Hierarchy**

- Create base InputEvent class
- Implement KeyEvent, MouseButtonEvent, MouseMotionEvent
- Add event properties and methods
- Implement event consumption

**9.3 Input Singleton**

- Implement polling: `isKeyPressed()`, `isMouseButtonPressed()`
- Add `getMousePosition()`, `getMouseDelta()`
- Implement input buffering
- Add keyboard and mouse state tracking

**9.4 Input Action Mapping**

- Implement action definitions
- Add `addAction()`, `actionAddEvent()`
- Implement `isActionPressed()`, `isActionJustPressed()`
- Add action strength (for analog inputs)

### Success Criteria

- ✅ Window creation works
- ✅ Canvas fills window
- ✅ Keyboard input detected
- ✅ Mouse position tracked
- ✅ Actions map to inputs correctly
- ✅ Input events propagate to nodes

### What You Should Understand

- Event handling architectures
- Input abstraction layers
- Action mapping systems
- Browser input APIs

---

## Phase 10: RID System & VisualServer

### Goal

Implement server-based rendering architecture separating logic from graphics.

### Godot Reference

- `core/rid.h` - resource ID system
- `servers/visual_server.h` - rendering server interface
- `servers/visual/visual_server_raster.cpp` - implementation

### Files to Create

- `Engine/Servers/RID.ts` - resource ID handle
- `Engine/Servers/VisualServer.ts` - visual server API
- `Engine/Servers/RenderingServer.ts` - WebGL backend

### Implementation Process

**10.1 RID System**

- Implement lightweight resource handle
- Create RID allocation system
- Add owner tracking
- Implement resource lookup by RID

**10.2 VisualServer Interface**

- Define canvas item API: create, destroy, transform, visibility
- Add texture API: create, upload, bind
- Define rendering commands
- Implement command buffer

**10.3 RenderingServer Backend**

- Initialize WebGL2 context
- Implement texture management
- Add shader compilation
- Create render command processor

**10.4 Integration**

- Connect VisualServer to RenderingServer
- Implement command submission
- Add render loop integration with Application

### Success Criteria

- ✅ Can create RIDs for resources
- ✅ VisualServer API is functional
- ✅ WebGL context initializes
- ✅ Can create textures via server
- ✅ Rendering commands execute
- ✅ Clear screen works

### What You Should Understand

- Server architecture pattern
- Handle-based resource management
- Separation of concerns
- Command buffer patterns

---

## Phase 11: CanvasItem & Node2D

### Goal

Create drawable 2D nodes with transform hierarchy.

### Godot Reference

- `scene/2d/canvas_item.h` - base drawable (lines 29-213)
- `scene/2d/node_2d.h` - 2D positioned node (lines 29-89)

### Files to Create

- `Engine/Scene/CanvasItem.ts` - drawable base
- `Engine/Scene/Node2D.ts` - 2D transform node

### Implementation Process

**11.1 CanvasItem**

- Extend Node with rendering capabilities
- Create RID for VisualServer canvas item
- Implement visibility system
- Add opacity and blend modes
- Implement `draw()` method and drawing API
- Add global transform caching

**11.2 Node2D**

- Extend CanvasItem with 2D properties
- Add position, rotation, scale properties
- Implement local Matrix32 transform
- Add `getGlobalTransform()` with caching
- Implement transform change notifications

**11.3 Transform Propagation**

- Implement dirty flag system
- Add transform update on property change
- Propagate global transform invalidation
- Optimize transform calculations

### Success Criteria

- ✅ Can create Node2D hierarchy
- ✅ Local transforms work
- ✅ Global transform calculated correctly
- ✅ Transform changes propagate
- ✅ Visibility inheritance works

### What You Should Understand

- Transform hierarchies
- Dirty flag optimization
- Local vs global coordinates
- Render tree vs scene tree

---

## Phase 12: WebGL Rendering Setup

### Goal

Implement low-level rendering API with shaders, buffers, and draw calls.

### Godot Reference

- `drivers/gles2/` - OpenGL ES 2.0 driver
- `servers/visual/rasterizer.h` - rasterizer interface

### Files to Create

- `Engine/Renderer/Shader.ts` - shader program wrapper
- `Engine/Renderer/VertexBuffer.ts` - vertex data buffer
- `Engine/Renderer/IndexBuffer.ts` - index buffer
- `Engine/Renderer/VertexArray.ts` - vertex array object
- `Engine/Renderer/RenderCommand.ts` - rendering commands
- `Engine/Renderer/Renderer.ts` - high-level renderer

### Implementation Process

**12.1 Shader Class**

- Implement shader compilation
- Add uniform binding
- Handle shader linking errors
- Create shader library

**12.2 Buffer Classes**

- Implement VertexBuffer with layout
- Implement IndexBuffer
- Create VertexArray state binding
- Add buffer update methods

**12.3 Renderer API**

- Implement `beginScene(camera)`
- Add `submit(shader, vertexArray, transform)`
- Implement `endScene()` to flush commands
- Create render command queue

**12.4 First Triangle**

- Create simple colored triangle shader
- Build vertex data
- Submit and render
- Verify on screen

### Success Criteria

- ✅ Shaders compile successfully
- ✅ Can create and bind buffers
- ✅ Triangle appears on screen
- ✅ Different colors work
- ✅ Transform applied to triangle

### What You Should Understand

- WebGL pipeline
- Shaders (vertex and fragment)
- Vertex attributes and layouts
- Graphics API command pattern

---

## Phase 13: Texture & Sprite Nodes

### Goal

Load and display textured sprites.

### Godot Reference

- `scene/resources/texture.h` - texture resource
- `scene/2d/sprite.h` - sprite node (lines 29-89)

### Files to Create

- `Engine/Resources/Texture.ts` - texture resource
- `Engine/Resources/TextureLoader.ts` - image loading
- `Engine/Nodes/Sprite.ts` - sprite node

### Implementation Process

**13.1 Texture Resource**

- Extend Resource class
- Implement image data storage
- Add WebGL texture creation
- Implement texture upload to GPU

**13.2 Texture Loading**

- Implement image file loading (PNG, JPG)
- Use browser Image API
- Handle async loading
- Add to ResourceCache

**13.3 Sprite Node**

- Extend Node2D
- Add texture property
- Implement textured quad rendering
- Add region rectangle support
- Implement centering and offset

### Success Criteria

- ✅ Can load PNG/JPG images
- ✅ Sprite displays texture
- ✅ Sprite respects transform
- ✅ Multiple sprites can render
- ✅ Texture regions work

### What You Should Understand

- Texture mapping
- UV coordinates
- Quad rendering
- Async resource loading

---

## Phase 14: Camera & Viewport

### Goal

Implement view control and rendering targets.

### Godot Reference

- `scene/2d/camera_2d.h` - 2D camera
- `scene/main/viewport.h` - viewport node

### Files to Create

- `Engine/Nodes/Camera2D.ts` - camera node
- `Engine/Scene/Viewport.ts` - viewport node

### Implementation Process

**14.1 Camera2D**

- Extend Node2D with camera functionality
- Implement position, zoom, rotation
- Add view matrix calculation
- Implement camera bounds

**14.2 Viewport**

- Create root viewport node
- Implement render target management
- Add clear color
- Connect to SceneTree
- Calculate projection matrix

**14.3 Integration**

- Find active camera in scene
- Apply camera transform to renderer
- Update viewport on window resize
- Render world-to-screen transformations

### Success Criteria

- ✅ Camera affects view
- ✅ Zoom works correctly
- ✅ Camera follows nodes
- ✅ Viewport resizes properly
- ✅ Multiple cameras can exist

### What You Should Understand

- View and projection matrices
- Camera systems
- Render targets
- Coordinate space transformations

---

## Phase 15: Timestep & Frame Timing

### Goal

Implement frame-rate independent updates.

### Godot Reference

- Godot's fixed_process vs idle_process separation
- `main/main.cpp` - frame timing logic

### Files to Create

- `Engine/Core/Timestep.ts` - time management

### Files to Modify

- `Engine/Core/Application.ts` - integrate timestep
- `Engine/Scene/SceneTree.ts` - separate physics/idle

### Implementation Process

**15.1 Timestep Class**

- Track delta time between frames
- Implement FPS calculation
- Add frame rate limiting
- Handle time scaling

**15.2 Fixed Timestep**

- Implement fixed physics updates
- Add timestep accumulator
- Handle spiral of death
- Separate idle from physics processing

**15.3 Integration**

- Update SceneTree with two update passes
- Call `_physicsProcess()` at fixed rate
- Call `_process()` every frame
- Display FPS counter

### Success Criteria

- ✅ Physics runs at fixed 60 Hz
- ✅ Rendering runs at actual FPS
- ✅ Motion is smooth regardless of FPS
- ✅ Can measure performance
- ✅ Time scaling works

### What You Should Understand

- Fixed vs variable timestep
- Delta time usage
- Frame rate independence
- Performance monitoring

---

## Phase 16: 2D Batch Renderer

### Goal

Optimize rendering to draw thousands of sprites efficiently.

### Godot Reference

- `servers/visual/visual_server_raster.cpp` - batching logic

### Files to Create

- `Engine/Renderer/Renderer2D.ts` - batch renderer
- `Engine/Resources/SubTexture2D.ts` - sprite sheets

### Implementation Process

**16.1 Batch System**

- Create vertex batch buffer
- Implement sprite submission
- Add automatic batching by texture
- Flush batches at end of frame

**16.2 Quad Rendering**

- Generate quad vertex data
- Calculate UV coordinates
- Apply transforms in CPU
- Submit to batch

**16.3 Texture Atlas Support**

- Implement SubTexture2D for sprite sheets
- Add UV rectangle calculation
- Support texture packing
- Add sprite sheet loader

**16.4 Statistics**

- Track draw calls
- Count rendered quads
- Display performance metrics

### Success Criteria

- ✅ Can render 10,000+ sprites at 60 FPS
- ✅ Multiple textures batch separately
- ✅ Draw call count minimized
- ✅ Sprite sheets work
- ✅ No performance regression

### What You Should Understand

- Batch rendering optimization
- Dynamic vertex buffers
- Sprite sheets and atlases
- Performance profiling

---

## Phase 17: Physics Server & Bodies

### Goal

Integrate 2D physics simulation.

### Godot Reference

- `servers/physics_2d/physics_2d_server.h` - physics server
- `scene/2d/physics_body_2d.h` - physics bodies

### Files to Create

- `Engine/Servers/Physics2DServer.ts` - physics server
- `Engine/Nodes/PhysicsBody2D.ts` - physics base
- `Engine/Nodes/StaticBody2D.ts` - static bodies
- `Engine/Nodes/RigidBody2D.ts` - dynamic bodies
- `Engine/Nodes/CollisionShape2D.ts` - shapes

### Implementation Process

**17.1 Physics Engine Integration**

- Choose physics library (Box2D.js or Matter.js)
- Wrap in Physics2DServer
- Implement RID system for bodies/shapes
- Create update loop

**17.2 Body Nodes**

- Implement PhysicsBody2D base
- Add StaticBody2D (doesn't move)
- Add RigidBody2D (dynamics)
- Implement KinematicBody2D (controlled)

**17.3 Collision Shapes**

- Create CollisionShape2D node
- Implement RectangleShape2D
- Implement CircleShape2D
- Add shape visualization in editor

**17.4 Integration**

- Sync transforms node ↔ physics
- Implement collision layers/masks
- Add body signals: body_entered, body_exited
- Handle physics step in Application

### Success Criteria

- ✅ Rigid bodies fall with gravity
- ✅ Collisions detected
- ✅ Static bodies block dynamic
- ✅ Collision signals fire
- ✅ Physics runs at fixed timestep

### What You Should Understand

- Physics engines
- Collision detection
- Rigid body dynamics
- Physics/render synchronization

---

## Phase 18: Animation System

### Goal

Animate node properties over time.

### Godot Reference

- `scene/animation/tween.h` - simple animations
- `scene/animation/animation_player.h` - keyframe animation

### Files to Create

- `Engine/Nodes/Tween.ts` - tween node
- `Engine/Nodes/AnimationPlayer.ts` - animation player
- `Engine/Resources/Animation.ts` - animation data

### Implementation Process

**18.1 Tween Node**

- Implement property interpolation
- Add easing functions
- Support multiple simultaneous tweens
- Implement tween chaining

**18.2 AnimationPlayer**

- Create keyframe track system
- Implement track types: value, method, bezier
- Add animation blending
- Support animation speeds

**18.3 Animation Resource**

- Define animation data structure
- Implement keyframe storage
- Add track management
- Create animation library

### Success Criteria

- ✅ Can tween position, rotation, scale
- ✅ Easing functions work
- ✅ Keyframe animations play
- ✅ Can loop animations
- ✅ Multiple animations blend

### What You Should Understand

- Interpolation and easing
- Keyframe animation
- Animation blending
- Timeline systems

---

## Phase 19: UI System (Control Nodes)

### Goal

Build user interface system with layout containers.

### Godot Reference

- `scene/gui/control.h` - UI base class
- `scene/gui/` folder - all UI nodes

### Files to Create

- `Engine/Nodes/Control.ts` - UI base
- `Engine/Nodes/Label.ts` - text display
- `Engine/Nodes/Button.ts` - clickable button
- `Engine/Nodes/TextureRect.ts` - image display
- `Engine/Nodes/Container.ts` - layout base
- `Engine/Nodes/BoxContainer.ts` - VBox/HBox
- `Engine/Resources/Theme.ts` - UI styling

### Implementation Process

**19.1 Control Base**

- Implement anchors and margins
- Add minimum size system
- Implement focus system
- Handle UI input events

**19.2 Basic Controls**

- Implement Label with text rendering
- Create Button with hover/press states
- Add TextureRect for images
- Implement Panel for backgrounds

**19.3 Layout Containers**

- Create Container base with layout
- Implement BoxContainer (vertical/horizontal)
- Add MarginContainer for padding
- Implement CenterContainer

**19.4 Theme System**

- Define theme resource
- Add style boxes for controls
- Implement font management
- Add color schemes

### Success Criteria

- ✅ Can create UI hierarchies
- ✅ Buttons respond to clicks
- ✅ Labels display text
- ✅ Layouts arrange children
- ✅ Themes apply styling

### What You Should Understand

- UI layout systems
- Event bubbling/capturing
- Focus management
- Theme and styling

---

## Phase 20: Scene Serialization

### Goal

Save and load scenes to/from JSON files.

### Godot Reference

- `scene/resources/packed_scene.h` - scene resource
- Scene format (.tscn files in Godot)

### Files to Create

- `Engine/Scene/SceneSerializer.ts` - serialization
- `Engine/Resources/PackedScene.ts` - scene resource

### Implementation Process

**20.1 Serialization**

- Traverse node tree
- Extract properties using PropertyInfo
- Handle resource references
- Generate JSON structure

**20.2 Deserialization**

- Parse JSON scene format
- Instantiate nodes by type
- Restore property values
- Reconnect signals

**20.3 PackedScene Resource**

- Implement scene instance creation
- Add scene caching
- Support scene inheritance

### Success Criteria

- ✅ Can save scene to JSON
- ✅ Can load scene from JSON
- ✅ Properties restored correctly
- ✅ Node hierarchy preserved
- ✅ Resources referenced properly

### What You Should Understand

- Serialization strategies
- JSON schema design
- Object instantiation
- Resource management

---

## Phase 21-28: Editor Implementation

### Goal

Build visual editor for scene creation and manipulation.

### Process Overview

Each phase builds one editor component:

- **Phase 21**: ImGui integration
- **Phase 22**: Scene tree panel
- **Phase 23**: Inspector panel
- **Phase 24**: Viewport rendering
- **Phase 25**: Transform gizmos
- **Phase 26**: Mouse picking
- **Phase 27**: Asset browser
- **Phase 28**: Play/stop mode

### Godot Reference

- `tools/editor/` - entire editor implementation

### Key Files Structure

```
Editor/
├── EditorLayer.ts         (main editor)
├── EditorSelection.ts     (selection manager)
├── Panels/
│   ├── SceneTreePanel.ts
│   ├── InspectorPanel.ts
│   ├── ContentBrowserPanel.ts
│   └── Viewport2DPanel.ts
└── Gizmos/
    └── TransformGizmo.ts
```

### Success Criteria for Editor

- ✅ Can create/delete nodes visually
- ✅ Can modify properties in inspector
- ✅ Can see game running in viewport
- ✅ Can select nodes by clicking
- ✅ Can move/rotate/scale with gizmos
- ✅ Can browse and add assets
- ✅ Play mode works

---

## Phase 29: Native Scripting

### Goal

Attach TypeScript behavior to nodes.

### Files to Create

- `Engine/Core/ScriptInstance.ts` - script interface
- `Engine/Core/Decorators.ts` - @node decorator

### Process

- Create decorator to bind scripts to node types
- Allow overriding _ready, _process methods
- Enable property exports
- Implement hot reloading

---

## Phase 30: Audio System

### Goal

Play sounds and music using Web Audio API.

### Godot Reference

- `servers/audio_server.h` - audio server

### Files to Create

- `Engine/Servers/AudioServer.ts`
- `Engine/Resources/AudioStream.ts`
- `Engine/Nodes/AudioStreamPlayer.ts`
- `Engine/Nodes/AudioStreamPlayer2D.ts`

---

## Phase 31: Networking

### Goal

Multiplayer with WebSocket/WebRTC.

### Godot Reference

- `core/io/packet_peer.h`
- High-level multiplayer API

### Files to Create

- `Engine/Core/IO/PacketPeer.ts`
- `Engine/Core/IO/WebSocketPeer.ts`
- `Engine/Scene/MultiplayerAPI.ts`

---

## Phase 32: Polish & Examples

### Goal

Complete the engine with examples and documentation.

### Deliverables

- Example game: Platformer
- Example game: Shooter
- Example game: Multiplayer Pong
- Performance profiling tools
- Documentation generation
- Export to standalone HTML
- PWA support

---

## Success Metrics

**Performance Targets:**

- Render 10,000 sprites at 60 FPS
- Physics with 500 bodies at stable 60 FPS
- Editor at 60 FPS with complex scenes

**Feature Completeness:**

- All 32 phases implemented
- 3 example games working
- Editor fully functional
- Documentation complete

**Code Quality:**

- TypeScript strict mode, no any types
- Full type safety
- No console warnings
- Clean architecture

### To-dos

- [ ] Set up project with TypeScript, Vite, and basic Application loop
- [ ] Implement multi-level logging system with color-coded output
- [ ] Build Variant dynamic type system and PropertyInfo
- [ ] Create Object base class with reflection and property system
- [ ] Implement signal system for event-driven communication
- [ ] Add reference counting and Resource management
- [ ] Build comprehensive 2D math library
- [ ] Implement Node system and SceneTree with lifecycle
- [ ] Create Window and Input abstraction with action mapping
- [ ] Build RID system and VisualServer architecture
- [ ] Implement CanvasItem and Node2D with transforms
- [ ] Set up WebGL rendering with shaders and buffers
- [ ] Add texture loading and Sprite nodes
- [ ] Implement Camera2D and Viewport system
- [ ] Add frame-rate independent timestep
- [ ] Optimize with 2D batch renderer
- [ ] Integrate 2D physics with bodies and collision
- [ ] Build animation system with Tween and AnimationPlayer
- [ ] Create UI system with Control nodes and layouts
- [ ] Implement scene serialization and PackedScene
- [ ] Integrate ImGui for editor UI
- [ ] Build scene tree panel for editor
- [ ] Create inspector panel for property editing
- [ ] Add framebuffer and editor viewport rendering
- [ ] Implement transform gizmos for manipulation
- [ ] Add mouse picking for node selection
- [ ] Build content browser for assets
- [ ] Add play/stop mode to test games in editor
- [ ] Implement native TypeScript scripting system
- [ ] Add audio system with Web Audio API
- [ ] Implement networking with WebSocket/WebRTC
- [ ] Create example games and complete documentation