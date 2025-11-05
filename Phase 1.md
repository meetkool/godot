# 🎮 Web Game Engine - Complete Beginner Tutorial

## 👋 Welcome, Complete Beginner!

**Never written TypeScript? Never made a game engine? Perfect! This guide is for YOU.**

This tutorial will teach you:
- ✅ TypeScript basics (as we go)
- ✅ How game engines work
- ✅ Godot's architecture patterns
- ✅ Building something REAL

**Time Investment:** ~2-3 hours per phase
**Difficulty:** Starts EASY → Gets Gradually Harder

---

## 📖 How to Use This Tutorial

### Rules for Success:
1. **Don't skip steps!** Each builds on the last
2. **Type the code yourself** (don't just copy-paste)
3. **Read the "💡 What This Does" sections** - they explain WHY
4. **Test after EVERY step** - catch mistakes early
5. **Take breaks** - learning is a marathon, not a sprint

### When You Get Stuck:
1. Read error messages carefully
2. Check you didn't miss a step
3. Look at the 🐛 Troubleshooting sections
4. Google the error (it's okay!)
5. Ask for help (everyone does!)

---

# 🚀 PHASE 1: Hello World → Game Loop → Application Core

## What We're Building in Phase 1:

```
START: Nothing
    ↓
STEP 1: "Hello World" webpage
    ↓
STEP 2: TypeScript setup
    ↓
STEP 3: Simple game loop (counts frames)
    ↓
STEP 4: Application class (Godot pattern!)
    ↓
STEP 5: Canvas drawing
    ↓
STEP 6: Your first game app
    ↓
END: Working game engine core with "Hello Engine!" showing at 60 FPS!
```

**Total Time:** 60-90 minutes

Let's start! 🎉

---

## 📍 STEP 1: Hello World (5 minutes) - The Absolute Beginning

### 🎯 Goal
Create a simple webpage. Prove your computer works. Build confidence!

### What You Need:
- A computer (Windows/Mac/Linux)
- A web browser (Chrome/Firefox/Edge)
- A text editor (VS Code recommended, Notepad works too!)

---

### Step 1.1: Create Your Project Folder

**On Windows:**
1. Open File Explorer
2. Go to `C:\Users\LENOVO\open-source`
3. Right-click → New → Folder
4. Name it: `web-game-engine`

**Or use Command Line:**
```powershell
cd C:\Users\LENOVO\open-source
mkdir web-game-engine
cd web-game-engine
```

---

### Step 1.2: Create Your First File

Inside `web-game-engine`, create a file called `index.html`

**Copy this exactly:**
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>My First Game Engine!</title>
</head>
<body>
  <h1>🎮 Hello World!</h1>
  <p>This is my game engine starting point.</p>
  <p>If you can see this, you're ready to build!</p>
</body>
</html>
```

**💡 What This Does:**
- `<!DOCTYPE html>` - Tells browser "this is a modern webpage"
- `<head>` - Settings (invisible to user)
- `<body>` - Content you can see
- `<h1>` - Big heading
- `<p>` - Paragraph of text

---

### Step 1.3: Open It!

**Method 1:** Double-click `index.html`
**Method 2:** Right-click → Open With → Chrome

**✅ SUCCESS!** You should see a webpage with:
```
🎮 Hello World!
This is my game engine starting point.
If you can see this, you're ready to build!
```

**🎉 You Made Your First File!** 

---

### 🐛 Troubleshooting Step 1

| Problem | Solution |
|---------|----------|
| File won't open | Make sure it's named `index.html` (not `index.html.txt`) |
| Shows weird characters | Re-save with UTF-8 encoding |
| Nothing shows | Check you copied the HTML exactly |

---

## 📍 STEP 2: TypeScript Setup (15 minutes) - Getting Professional

### 🎯 Goal
Set up TypeScript and a development server. This lets us write modern code that catches mistakes BEFORE we run it.

### 📚 Mini-Lesson: What is TypeScript?

**JavaScript:**
```javascript
let x = 5;
x = "hello";  // Oops, changed from number to string! Bugs happen!
```

**TypeScript:**
```typescript
let x: number = 5;
x = "hello";  // ❌ TypeScript ERROR: Can't assign string to number!
```

**TypeScript = JavaScript + Type Safety = Fewer Bugs**

---

### Step 2.1: Install Node.js

**Check if you have it:**
```bash
node --version
```

**If you see `v18.x.x` or higher:** ✅ You're good! Skip to Step 2.2

**If not:**
1. Go to https://nodejs.org
2. Download LTS version (left button)
3. Install it (accept all defaults)
4. Restart your terminal
5. Try `node --version` again

**💡 What is Node.js?**
- JavaScript runtime (runs JavaScript outside browser)
- Comes with NPM (package manager - like an app store for code libraries)

---

### Step 2.2: Open Terminal in Your Project

**VS Code (Recommended):**
1. Open VS Code
2. File → Open Folder → Select `web-game-engine`
3. Terminal → New Terminal (or Ctrl + `)

**Windows PowerShell:**
```powershell
cd C:\Users\LENOVO\open-source\web-game-engine
```

**You should see:**
```
C:\Users\LENOVO\open-source\web-game-engine>
```

---

### Step 2.3: Initialize NPM

Type this command:
```bash
npm init -y
```

**💡 What This Does:**
- Creates `package.json` file
- This file is like a "shopping list" of libraries your project needs
- `-y` means "yes to all questions" (quick setup)

**✅ Verification:** You now have a `package.json` file in your folder

---

### Step 2.4: Install Development Tools

**Copy this EXACT command:**
```bash
npm install --save-dev typescript vite @types/node @types/web
```

**Wait for it to finish...** (30 seconds to 2 minutes depending on internet)

**You'll see progress bars and text scrolling by - this is normal!**

**💡 What This Installs:**

| Package | What It Does |
|---------|-------------|
| `typescript` | The TypeScript compiler (converts TS → JS) |
| `vite` | Super-fast development server (auto-refresh!) |
| `@types/node` | Tells TypeScript about Node.js APIs |
| `@types/web` | Tells TypeScript about browser APIs (canvas, etc.) |

**✅ Verification:** 
- You see `node_modules` folder (has thousands of files - ignore it!)
- `package.json` now has a `devDependencies` section

---

### Step 2.5: Configure TypeScript

Create a file called `tsconfig.json` in your project root:

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "lib": ["ES2020", "DOM"],
    "moduleResolution": "node",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true
  },
  "include": ["Engine/**/*", "Sandbox/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

**💡 What These Settings Mean:**

- `"target": "ES2020"` - Use modern JavaScript features
- `"strict": true"` - TypeScript checks code carefully (catches mistakes!)
- `"lib": ["DOM"]"` - We can use browser APIs (document, canvas, etc.)
- `"include"` - Only check files in Engine/ and Sandbox/ folders

**✅ Verification:** File is saved without errors

---

### Step 2.6: Configure Vite (Dev Server)

Create `vite.config.ts`:

```typescript
import { defineConfig } from 'vite';

export default defineConfig({
  root: '.',
  server: {
    port: 3000,
  },
});
```

**💡 What This Does:**
- Configures dev server to run on `localhost:3000`
- `root: '.'` means serve files from current folder

---

### Step 2.7: Add NPM Scripts

Open `package.json` and find the `"scripts"` section. 

**Replace it with:**
```json
"scripts": {
  "dev": "vite",
  "build": "vite build"
},
```

**💡 What This Does:**
- `npm run dev` - Starts development server
- `npm run build` - Creates final production files

**Your full `package.json` should look like:**
```json
{
  "name": "web-game-engine",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build"
  },
  "devDependencies": {
    "@types/node": "^20.10.0",
    "@types/web": "^0.0.120",
    "typescript": "^5.3.0",
    "vite": "^5.0.0"
  }
}
```

---

### Step 2.8: Test TypeScript Works!

**Create a test file:** `test.ts`

```typescript
// My first TypeScript file!

console.log('✅ TypeScript is working!');

// TypeScript catches type errors:
const playerName: string = 'Mario';
const playerScore: number = 100;

console.log(`Player: ${playerName}, Score: ${playerScore}`);

// This would cause an error (uncomment to see):
// const testError: number = 'not a number'; // ❌ TypeScript error!

document.body.innerHTML = '<h1>✅ TypeScript Setup Complete!</h1>';
```

**Update `index.html`:**
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>TypeScript Test</title>
</head>
<body>
  <h1>Testing TypeScript...</h1>
  <script type="module" src="/test.ts"></script>
</body>
</html>
```

**Run the dev server:**
```bash
npm run dev
```

**You should see:**
```
VITE v5.x.x  ready in 500 ms

➜  Local:   http://localhost:3000/
➜  press h + enter to show help
```

**Open browser:** http://localhost:3000/

**✅ SUCCESS!**
- Page shows: "✅ TypeScript Setup Complete!"
- Console (F12) shows: 
  ```
  ✅ TypeScript is working!
  Player: Mario, Score: 100
  ```

**🎉 TypeScript is Working!**

Now **delete `test.ts`** - we don't need it anymore.

Press `Ctrl + C` in terminal to stop the server.

---

### 🐛 Troubleshooting Step 2

| Problem | Solution |
|---------|----------|
| `npm` command not found | Install Node.js, restart terminal |
| Port 3000 already in use | Change port in `vite.config.ts` to 3001 |
| Blank screen | Check browser console (F12) for errors |
| TypeScript errors in VS Code | Make sure `tsconfig.json` exists |

---

## 📍 STEP 3: Simple Game Loop (20 minutes) - The Heart of Every Game

### 🎯 Goal
Create code that runs 60 times per second. This is the FOUNDATION of EVERY game!

### 📚 Mini-Lesson: How Games Work

**Non-Game Program:**
```
Start → Do stuff → End
```

**Game/Engine:**
```
Start → Loop Forever:
  ├─ Update (move player, check collisions)
  ├─ Draw (render graphics)
  └─ Wait for next frame (1/60 second)
```

**Every game engine (Unity, Unreal, Godot, your engine!) does this!**

---

### Step 3.1: Create Demo HTML

Create/update `index.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Game Loop Demo</title>
  <style>
    body {
      margin: 0;
      padding: 0;
      background: #1e1e1e;
      color: #4ec9b0;
      font-family: 'Consolas', 'Monaco', monospace;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
    }
    #app {
      text-align: center;
    }
    #fps {
      font-size: 72px;
      font-weight: bold;
      color: #4ec9b0;
    }
    #frame {
      font-size: 24px;
      color: #d4d4d4;
    }
  </style>
</head>
<body>
  <div id="app">
    <h1>🎮 Game Loop Running!</h1>
    <div id="fps">FPS: 0</div>
    <div id="frame">Frame: 0</div>
    <p style="color: #888; font-size: 14px;">This updates 60 times per second!</p>
  </div>
  <script type="module" src="/game-loop-demo.ts"></script>
</body>
</html>
```

---

### Step 3.2: Create Game Loop Code

Create `game-loop-demo.ts`:

```typescript
/**
 * GAME LOOP DEMO
 * 
 * This demonstrates the core concept of every game engine:
 * A loop that runs continuously, updating and drawing.
 */

// Variables to track our loop
let frameCount = 0;           // How many frames have we drawn?
let lastTime = performance.now();  // What time was the last frame?
let fps = 0;                  // Frames per second

/**
 * This function runs EVERY FRAME (60 times per second!)
 * 
 * Think of it like a flipbook animation - each call is one page.
 */
function gameLoop() {
  // ====================
  // 1. CALCULATE TIME
  // ====================
  
  // Get current time (in milliseconds)
  const currentTime = performance.now();
  
  // Calculate how long since last frame (in milliseconds)
  const deltaTime = currentTime - lastTime;
  
  // Save for next frame
  lastTime = currentTime;

  // ====================
  // 2. UPDATE LOGIC
  // ====================
  
  // Increment frame counter
  frameCount++;
  
  // Calculate FPS (Frames Per Second)
  // If deltaTime is 16.67ms → fps = 1000 / 16.67 = 60 FPS
  fps = Math.round(1000 / deltaTime);

  // ====================
  // 3. DRAW/RENDER
  // ====================
  
  // Update the display
  const fpsElement = document.getElementById('fps');
  const frameElement = document.getElementById('frame');
  
  if (fpsElement) {
    fpsElement.textContent = `FPS: ${fps}`;
  }
  
  if (frameElement) {
    frameElement.textContent = `Frame: ${frameCount}`;
  }

  // ====================
  // 4. REQUEST NEXT FRAME
  // ====================
  
  // This tells the browser: "Call me again next frame!"
  // Browser typically does this 60 times per second
  requestAnimationFrame(gameLoop);
}

// ====================
// START THE LOOP!
// ====================

console.log('🚀 Starting game loop...');
console.log('Watch the numbers change - this is running 60 times per second!');

// Kickstart the loop
gameLoop();
```

---

### Step 3.3: Run It!

```bash
npm run dev
```

Open http://localhost:3000/

**✅ SUCCESS!** You should see:
- **Big green number:** "FPS: 60" (might be 58-62, that's okay!)
- **Frame counter:** Rapidly increasing (60, 120, 180, 240...)
- **Numbers update smoothly**

**💡 What You're Seeing:**
- The **game loop** running!
- **FPS** (Frames Per Second) - how fast it's running
  - 60 FPS = smooth (like butter!)
  - 30 FPS = okay (noticeable)
  - 15 FPS = choppy (ugh!)
- **Frame count** - how many times the loop has run

---

### Step 3.4: Understand Delta Time

Open browser console (F12) and type:

```javascript
// Add logging to see delta time
```

Add this to your `game-loop-demo.ts` inside the gameLoop function after calculating deltaTime:

```typescript
// Log every 60 frames
if (frameCount % 60 === 0) {
  console.log(`Frame ${frameCount}: deltaTime = ${deltaTime.toFixed(2)}ms, FPS = ${fps}`);
}
```

**Console output:**
```
Frame 60: deltaTime = 16.67ms, FPS = 60
Frame 120: deltaTime = 16.67ms, FPS = 60
Frame 180: deltaTime = 16.67ms, FPS = 60
```

**💡 Delta Time Explained:**
- **16.67ms** = time between frames at 60 FPS
- If your game lags, deltaTime increases (33ms = 30 FPS)
- We use deltaTime to make movement smooth on any FPS:
  ```typescript
  // Move at 100 pixels per second, regardless of FPS:
  playerX += 100 * deltaTime;
  ```

**🎉 You Understand Game Loops Now!**

This is THE MOST IMPORTANT CONCEPT in game engines!

---

## 📍 STEP 4: Application Class (30 minutes) - Godot Architecture

### 🎯 Goal
Turn our game loop into a **reusable class** following Godot's architecture pattern.

### 📚 Mini-Lesson: Godot Architecture

**Godot Engine Structure:**
```
main.cpp (entry point)
  ↓
OS class (platform abstraction)
  ↓
MainLoop class (game loop)
  ↓
SceneTree (manages scenes/nodes)
  ↓
Nodes (your game objects)
```

**What we're building NOW:**
```
main.ts (entry point) ← We'll make this in Step 6
  ↓
Application class (game loop) ← WE'RE HERE!
  ↓
(Later: SceneTree, Nodes, etc.)
```

**Why a Class?**
- **Reusable:** Any game can extend it
- **Organized:** All engine code in one place
- **Professional:** How real engines work
- **Godot Pattern:** Learning real engine architecture!

---

### Step 4.1: Create Folder Structure

Create these folders:
```bash
mkdir Engine
mkdir Engine/Core
mkdir Sandbox
```

**Your project now:**
```
web-game-engine/
├── Engine/              ← ENGINE CODE (reusable)
│   └── Core/
├── Sandbox/             ← YOUR GAME CODE (testing area)
├── index.html
├── package.json
└── ... (config files)
```

**💡 Why This Structure?**
- **Engine/** - Code that ANY game can use (like Godot's source code)
- **Sandbox/** - YOUR specific game (like a Godot project)
- This separates "engine" from "game" - professional pattern!

---

### Step 4.2: Create Application.ts - The Heart!

Create `Engine/Core/Application.ts`:

```typescript
/**
 * Application - The Core of the Game Engine
 * 
 * Inspired by Godot's MainLoop and OS classes.
 * Every game extends this and implements the lifecycle methods.
 * 
 * RESPONSIBILITIES:
 * - Run the game loop (60 FPS)
 * - Calculate delta time
 * - Call update/render methods
 * - Manage canvas/window
 * 
 * GODOT EQUIVALENT:
 * This is like Godot's MainLoop + OS classes combined.
 */
export abstract class Application {
  // ========================================
  // PRIVATE PROPERTIES (internal use only)
  // ========================================
  
  /** Is the engine currently running? */
  private running: boolean = false;
  
  /** Time of last frame (for delta calculation) */
  private lastFrameTime: number = 0;
  
  // ========================================
  // PROTECTED PROPERTIES (subclass can use)
  // ========================================
  
  /** The HTML canvas element where we draw graphics */
  protected canvas: HTMLCanvasElement;

  // ========================================
  // CONSTRUCTOR
  // ========================================
  
  /**
   * Constructor runs when you create a new Application
   * Sets up canvas and window resizing
   */
  constructor() {
    console.log('⚙️ Application: Initializing...');
    
    // Find the canvas element in your HTML
    const canvas = document.getElementById('canvas') as HTMLCanvasElement;
    
    if (!canvas) {
      throw new Error('❌ Canvas element not found! Add <canvas id="canvas"></canvas> to your HTML');
    }
    
    this.canvas = canvas;
    
    // Make canvas fill the entire window
    this.resizeCanvas();
    
    // When window resizes, resize canvas too
    window.addEventListener('resize', () => this.resizeCanvas());
    
    console.log('✅ Application: Initialized');
  }

  // ========================================
  // PUBLIC METHODS (anyone can call)
  // ========================================

  /**
   * Start the engine!
   * Call this to begin the game loop
   */
  public run(): void {
    console.log('🚀 Application: Starting...');
    
    this.running = true;
    this.lastFrameTime = performance.now();
    
    // Call user's initialization code
    this.onInit();
    
    // Start the game loop!
    this.gameLoop();
    
    console.log('✅ Application: Running');
  }

  /**
   * Stop the engine
   * Call this to stop the game loop
   */
  public stop(): void {
    console.log('🛑 Application: Stopping...');
    this.running = false;
  }

  // ========================================
  // PRIVATE METHODS (internal use only)
  // ========================================

  /**
   * The Game Loop - Runs 60 Times Per Second!
   * 
   * This is the HEART of the engine. It:
   * 1. Calculates time since last frame (deltaTime)
   * 2. Calls onUpdate() - game logic
   * 3. Calls onRender() - drawing
   * 4. Requests next frame
   * 
   * GODOT EQUIVALENT: MainLoop::iteration()
   */
  private gameLoop = (): void => {
    // If stopped, don't continue
    if (!this.running) return;

    // ===== 1. CALCULATE TIME =====
    const currentTime = performance.now();
    const deltaTime = (currentTime - this.lastFrameTime) / 1000; // Convert to seconds
    this.lastFrameTime = currentTime;

    // ===== 2. UPDATE LOGIC =====
    this.onUpdate(deltaTime);
    
    // ===== 3. RENDER GRAPHICS =====
    this.onRender();

    // ===== 4. REQUEST NEXT FRAME =====
    requestAnimationFrame(this.gameLoop);
  };

  /**
   * Resize canvas to fill browser window
   * 
   * GODOT EQUIVALENT: OS::window_set_size()
   */
  private resizeCanvas(): void {
    this.canvas.width = window.innerWidth;
    this.canvas.height = window.innerHeight;
    this.onResize(this.canvas.width, this.canvas.height);
  }

  // ========================================
  // LIFECYCLE METHODS
  // (Your game MUST implement these!)
  // ========================================

  /**
   * Called ONCE when engine starts
   * 
   * Use this to:
   * - Load resources (images, sounds)
   * - Create game objects
   * - Initialize state
   * 
   * GODOT EQUIVALENT: _ready()
   */
  protected abstract onInit(): void;

  /**
   * Called EVERY FRAME (60 times per second)
   * 
   * Use this for game logic:
   * - Move player
   * - Check collisions
   * - Update AI
   * - Process input
   * 
   * @param deltaTime - Time since last frame in SECONDS (usually ~0.016)
   * 
   * GODOT EQUIVALENT: _process(delta)
   */
  protected abstract onUpdate(deltaTime: number): void;

  /**
   * Called EVERY FRAME (60 times per second)
   * 
   * Use this to draw graphics:
   * - Clear screen
   * - Draw sprites
   * - Draw UI
   * 
   * GODOT EQUIVALENT: VisualServer render call
   */
  protected abstract onRender(): void;

  /**
   * Called when window is resized
   * 
   * @param width - New canvas width
   * @param height - New canvas height
   * 
   * GODOT EQUIVALENT: _notification(NOTIFICATION_WM_SIZE_CHANGED)
   */
  protected onResize(width: number, height: number): void {
    // Optional to override - default implementation does nothing
    console.log(`📐 Application: Window resized to ${width}x${height}`);
  }
}
```

**💡 Key TypeScript Concepts:**

| Keyword | Meaning | Example |
|---------|---------|---------|
| `abstract class` | Can't create directly, must extend it | Can't do `new Application()` |
| `abstract method` | MUST be implemented by subclass | Must write `onInit()` in your game |
| `protected` | Subclass can access | Your game can use `this.canvas` |
| `private` | Only this class can use | Only Application uses `running` |
| `public` | Anyone can call | You call `app.run()` |

**💡 Godot Connections:**

| Application Method | Godot Equivalent | What It Does |
|-------------------|------------------|-------------|
| `onInit()` | `_ready()` | Initialize once at start |
| `onUpdate(delta)` | `_process(delta)` | Update game logic every frame |
| `onRender()` | VisualServer | Draw graphics every frame |
| `onResize()` | `NOTIFICATION_WM_SIZE_CHANGED` | Handle window resize |

**✅ Verification:** No red squiggles (TypeScript errors) in the file

---

### Step 4.3: Understand What We Built

**Let's break down the key parts:**

#### The Game Loop
```typescript
private gameLoop = (): void => {
  if (!this.running) return;
  
  const deltaTime = /* calculate time */;
  this.onUpdate(deltaTime);  // ← Your game logic
  this.onRender();            // ← Your drawing code
  
  requestAnimationFrame(this.gameLoop);  // ← Loop!
};
```

This runs 60 times per second, calling YOUR code each frame!

#### Abstract Methods
```typescript
protected abstract onInit(): void;
```

`abstract` means: "I'm not implementing this - YOU must!"

When you extend Application, you MUST write:
```typescript
protected onInit(): void {
  // Your initialization code here
}
```

#### Constructor
```typescript
constructor() {
  const canvas = document.getElementById('canvas');
  this.canvas = canvas;
  // ...
}
```

This runs when you create the Application. Sets everything up!

**🎉 You've Built the Engine Core!**

Now let's make a game that uses it!

---

## 📍 STEP 5: Canvas Drawing (15 minutes) - Adding Graphics

### 🎯 Goal
Update our Application to actually DRAW something using HTML5 Canvas.

### 📚 Mini-Lesson: HTML5 Canvas

The Canvas is like a blank painting canvas:

```typescript
// Get the 2D drawing context
const ctx = canvas.getContext('2d');

// Draw a rectangle
ctx.fillStyle = '#ff0000';  // Red color
ctx.fillRect(10, 10, 100, 50);  // x, y, width, height

// Draw text
ctx.fillStyle = '#ffffff';  // White color
ctx.font = '24px Arial';
ctx.fillText('Hello!', 50, 50);
```

We'll use this to render our engine!

---

### Step 5.1: Update index.html for Canvas

Replace `index.html` with:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Web Game Engine</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }
    
    body {
      overflow: hidden;
      background: #000;
    }
    
    #canvas {
      display: block;
      background: #1e1e1e;
    }
  </style>
</head>
<body>
  <!-- The canvas where we'll draw everything -->
  <canvas id="canvas"></canvas>
  
  <!-- This will be our entry point (we'll create it next!) -->
  <script type="module" src="/Sandbox/main.ts"></script>
</body>
</html>
```

**💡 What Changed:**
- Added `<canvas id="canvas">` - our drawing surface
- Removed margins/padding - canvas fills screen
- Added `<script src="/Sandbox/main.ts">` - our entry point (next step!)

---

## 📍 STEP 6: Your First Game App! (20 minutes) - Putting It All Together

### 🎯 Goal
Create a game that extends Application and draws "Hello Engine!" with FPS counter.

### Step 6.1: Create SandboxApp.ts

Create `Sandbox/SandboxApp.ts`:

```typescript
/**
 * SandboxApp - Your Test Game!
 * 
 * This extends Application and implements the required methods.
 * This is where YOU write your game code!
 * 
 * Think of this like a Godot scene/project using the engine.
 */

// Import the Application class from our engine
import { Application } from '../Engine/Core/Application';

/**
 * SandboxApp extends Application
 * We must implement: onInit, onUpdate, onRender
 */
export class SandboxApp extends Application {
  // ========================================
  // GAME STATE
  // ========================================
  
  /** How many frames have we drawn? */
  private frameCount: number = 0;
  
  /** Current FPS */
  private currentFPS: number = 0;

  // ========================================
  // LIFECYCLE METHODS
  // ========================================

  /**
   * onInit - Called ONCE at start
   * 
   * GODOT EQUIVALENT: _ready()
   */
  protected onInit(): void {
    console.log('🎮 SandboxApp: Initializing...');
    console.log(`📐 Canvas size: ${this.canvas.width} x ${this.canvas.height}`);
    console.log('✅ SandboxApp: Ready!');
  }

  /**
   * onUpdate - Called EVERY FRAME
   * This is where game logic goes!
   * 
   * @param deltaTime - Time since last frame in seconds
   * 
   * GODOT EQUIVALENT: _process(delta)
   */
  protected onUpdate(deltaTime: number): void {
    // Increment frame counter
    this.frameCount++;
    
    // Calculate current FPS
    this.currentFPS = Math.round(1 / deltaTime);
    
    // Log every 60 frames (once per second at 60 FPS)
    if (this.frameCount % 60 === 0) {
      console.log(`Frame ${this.frameCount} | DeltaTime: ${deltaTime.toFixed(4)}s | FPS: ${this.currentFPS}`);
    }
  }

  /**
   * onRender - Called EVERY FRAME
   * This is where we draw graphics!
   * 
   * GODOT EQUIVALENT: VisualServer render
   */
  protected onRender(): void {
    // Get 2D drawing context
    const ctx = this.canvas.getContext('2d');
    if (!ctx) return;

    // ===== 1. CLEAR SCREEN =====
    // Fill entire canvas with dark background
    ctx.fillStyle = '#1e1e1e';
    ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);

    // ===== 2. DRAW "HELLO ENGINE!" =====
    ctx.fillStyle = '#4ec9b0';  // Cyan color
    ctx.font = '48px Consolas';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(
      '🎮 Hello Engine!',
      this.canvas.width / 2,
      this.canvas.height / 2
    );

    // ===== 3. DRAW FPS COUNTER =====
    ctx.fillStyle = '#d4d4d4';  // Light gray
    ctx.font = '20px Consolas';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';
    ctx.fillText(`FPS: ${this.currentFPS}`, 20, 20);
    ctx.fillText(`Frame: ${this.frameCount}`, 20, 50);

    // ===== 4. DRAW INSTRUCTIONS =====
    ctx.fillStyle = '#888';
    ctx.font = '16px Consolas';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'bottom';
    ctx.fillText(
      'Press F12 for console | Type "app.stop()" to stop engine',
      this.canvas.width / 2,
      this.canvas.height - 20
    );
  }

  /**
   * onResize - Called when window resizes
   * 
   * GODOT EQUIVALENT: _notification(NOTIFICATION_WM_SIZE_CHANGED)
   */
  protected onResize(width: number, height: number): void {
    console.log(`🎮 SandboxApp: Window resized to ${width}x${height}`);
  }
}
```

**💡 What This Does:**

| Method | What It Does |
|--------|-------------|
| `onInit()` | Logs startup message |
| `onUpdate()` | Counts frames, calculates FPS |
| `onRender()` | Draws text and FPS counter |
| `onResize()` | Logs window size changes |

---

### Step 6.2: Create Entry Point (main.ts)

Create `Sandbox/main.ts`:

```typescript
/**
 * Entry Point - Where Everything Starts!
 * 
 * This is like main.cpp in Godot or main() in other programs.
 * It creates the application and starts it running.
 */

import { SandboxApp } from './SandboxApp';

/**
 * Main function - creates and starts the engine
 */
function main() {
  console.log('='.repeat(50));
  console.log('🎮 WEB GAME ENGINE');
  console.log('='.repeat(50));
  console.log('');
  console.log('Starting...');
  console.log('');
  
  // Create the application
  const app = new SandboxApp();
  
  // Start the engine!
  app.run();
  
  console.log('');
  console.log('✨ Engine is running!');
  console.log('💡 Open browser console to see logs');
  console.log('💡 Type "app.stop()" to stop the engine');
  console.log('');
  
  // Make app accessible from browser console for debugging
  (window as any).app = app;
}

// Start when DOM is ready
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', main);
} else {
  main();
}
```

**💡 What This Does:**
1. Imports `SandboxApp`
2. Creates an instance: `new SandboxApp()`
3. Starts it: `app.run()`
4. Exposes to console: `window.app = app` (for debugging)

---

### Step 6.3: Delete Old Files

Delete these if they exist:
- `game-loop-demo.ts`
- `test.ts`

We don't need them anymore!

---

## 🧪 TESTING PHASE 1 - Does It All Work?

### Test 1: Run Development Server

```bash
npm run dev
```

**Expected Terminal Output:**
```
VITE v5.x.x  ready in xxx ms

➜  Local:   http://localhost:3000/
```

**✅ Success:** Server starts without errors

---

### Test 2: Open Browser

Open http://localhost:3000/

**Expected Visual Output:**
- Dark gray background (#1e1e1e)
- Centered text: "🎮 Hello Engine!" in cyan
- Top-left corner: FPS counter (~60 FPS)
- Top-left corner: Frame counter (increasing)
- Bottom center: Instructions text

**Expected Console Output** (Press F12):
```
==================================================
🎮 WEB GAME ENGINE
==================================================

Starting...

⚙️ Application: Initializing...
✅ Application: Initialized
🚀 Application: Starting...
🎮 SandboxApp: Initializing...
📐 Canvas size: 1920 x 1080
✅ SandboxApp: Ready!
✅ Application: Running

✨ Engine is running!
💡 Open browser console to see logs
💡 Type "app.stop()" to stop the engine

Frame 60 | DeltaTime: 0.0167s | FPS: 60
Frame 120 | DeltaTime: 0.0167s | FPS: 60
```

**✅ Success Criteria:**
- ✅ "Hello Engine!" displays in center
- ✅ FPS shows ~60 (might fluctuate 58-62)
- ✅ Frame counter increases
- ✅ Console shows all initialization logs
- ✅ No errors in console

---

### Test 3: Resize Window

Resize your browser window.

**Expected:**
- Canvas resizes to fill window
- Text stays centered
- FPS counter stays in corner
- Console logs: `🎮 SandboxApp: Window resized to ...`

**✅ Success:** Resizing works smoothly

---

### Test 4: Stop Engine from Console

In browser console, type:
```javascript
app.stop()
```

**Expected:**
- Console shows: `🛑 Application: Stopping...`
- FPS counter freezes
- Frame counter stops
- Screen stops updating

**✅ Success:** Engine stops on command

---

### Test 5: Restart Engine

Reload the page (F5).

**Expected:**
- Everything starts again fresh
- Frame counter starts at 0
- Engine runs smoothly

**✅ Success:** Can restart reliably

---

## 🐛 TROUBLESHOOTING PHASE 1

### Problem: Blank Screen

**Possible Causes:**
1. Check browser console for errors (F12)
2. Make sure `<canvas id="canvas">` exists in HTML
3. Verify files are in correct folders:
   - `Engine/Core/Application.ts`
   - `Sandbox/SandboxApp.ts`
   - `Sandbox/main.ts`

**Fix:**
- Read error messages carefully
- Check for typos in file names
- Make sure imports are correct

---

### Problem: "Cannot find module" Error

**Example:**
```
Cannot find module '../Engine/Core/Application'
```

**Fix:**
1. Check file path is correct
2. Make sure `Application.ts` exists
3. Check capitalization (Application not application)
4. Restart dev server (`Ctrl+C` then `npm run dev`)

---

### Problem: TypeScript Errors (Red Squiggles)

**Example:**
```
Class 'SandboxApp' must implement 'onInit', 'onUpdate', 'onRender'
```

**Fix:**
- You MUST implement all abstract methods from Application
- Copy the method signatures exactly
- Check spelling and parameter types

---

### Problem: Low FPS (Below 50)

**Possible Causes:**
1. Computer is slow/overloaded
2. Browser dev tools open (F12 slows things down)
3. Other heavy programs running

**Fix:**
- Close other programs
- Close browser dev tools
- Try different browser (Chrome usually fastest)

---

### Problem: Canvas Not Filling Screen

**Fix:**
Check `index.html` has this CSS:
```html
<style>
  * {
    margin: 0;
    padding: 0;
  }
  body {
    overflow: hidden;
  }
  #canvas {
    display: block;
  }
</style>
```

---

## ✅ PHASE 1 COMPLETION CHECKLIST

### Project Setup
- [ ] Node.js installed (`node --version` works)
- [ ] Project folder created (`web-game-engine`)
- [ ] NPM initialized (`package.json` exists)
- [ ] Dependencies installed (`node_modules` folder exists)
- [ ] TypeScript configured (`tsconfig.json`)
- [ ] Vite configured (`vite.config.ts`)

### Code Files
- [ ] `Engine/Core/Application.ts` created with game loop
- [ ] `Sandbox/SandboxApp.ts` extends Application
- [ ] `Sandbox/main.ts` entry point exists
- [ ] `index.html` has canvas element

### Functionality
- [ ] Dev server runs (`npm run dev` works)
- [ ] Browser shows "Hello Engine!" at 60 FPS
- [ ] FPS counter displays in top-left
- [ ] Frame counter increases
- [ ] Window resizing works
- [ ] Console logs show engine starting
- [ ] `app.stop()` in console stops engine
- [ ] No TypeScript errors (no red squiggles)
- [ ] No console errors

### Understanding
- [ ] I understand what a game loop is
- [ ] I understand what delta time is
- [ ] I understand abstract classes
- [ ] I understand the Application pattern
- [ ] I understand how Godot's architecture relates

---

## 🎉 PHASE 1 COMPLETE!

### 🏆 What You've Accomplished

**YOU BUILT:**
- ✅ A complete game engine core with 60 FPS loop
- ✅ Professional TypeScript project structure
- ✅ Reusable Application class (Godot pattern)
- ✅ Canvas rendering system
- ✅ Your first game application
- ✅ Foundation for ALL future features

**YOU LEARNED:**
- ✅ TypeScript basics (classes, abstract, types)
- ✅ Game loop fundamentals (THE MOST IMPORTANT CONCEPT!)
- ✅ Delta time and frame-rate independence
- ✅ HTML5 Canvas drawing
- ✅ Godot's architecture patterns
- ✅ Professional project structure

**WHAT YOU HAVE NOW:**
```
A working game engine that:
- Runs at 60 FPS
- Draws graphics
- Handles window resizing
- Has professional architecture
- Is ready to add more features!
```

---

## 🎯 WHAT'S NEXT: PHASE 2 - Logging System

**Phase 2 Preview:**
In the next phase, you'll build a professional logging system with:
- ✅ Colored console output (errors = red, warnings = yellow)
- ✅ Different severity levels (trace, debug, info, warn, error)
- ✅ Separate Engine vs Game loggers
- ✅ Timestamps on all logs
- ✅ Like Godot's `print_error()`, `print_warning()`

**Estimated Time:** 1 hour

**When You're Ready:**
Take a break! You've earned it. When you're ready for Phase 2, we'll make the logging system even more professional!

---

## 💭 Reflection Questions

**Test Your Understanding:**

1. **What is a game loop?**
   <details>
   <summary>Answer</summary>
   Code that runs continuously (60 times per second), calling update() and render() each frame.
   </details>

2. **What is delta time?**
   <details>
   <summary>Answer</summary>
   Time between frames (in seconds). At 60 FPS, it's ~0.0167 seconds. Used to make movement smooth regardless of frame rate.
   </details>

3. **Why is Application an abstract class?**
   <details>
   <summary>Answer</summary>
   Because it's a template - you can't use it directly. You must extend it and implement onInit/onUpdate/onRender for your specific game.
   </details>

4. **How does this relate to Godot?**
   <details>
   <summary>Answer</summary>
   Application = Godot's MainLoop
   onInit() = _ready()
   onUpdate(delta) = _process(delta)
   onRender() = VisualServer render call
   </details>

---

## 📚 Additional Learning Resources

**Want to go deeper?**

- **Game Loops:** https://gameprogrammingpatterns.com/game-loop.html
- **TypeScript Classes:** https://www.typescriptlang.org/docs/handbook/2/classes.html
- **HTML5 Canvas:** https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial
- **Godot Architecture:** https://docs.godotengine.org/en/stable/contributing/development/core_and_modules/object_class.html

---

## 🎮 Ready for Phase 2?

**Your Progress:**
- ✅ Phase 1 Complete (100%)
- 📅 Ready for Phase 2: Logging System

**Next Steps:**
1. Take a 15-minute break 😊
2. Commit your code to git (optional but recommended)
3. Open the Phase 2 tutorial
4. Let's build a logging system!

---

**Congratulations, game engine developer! 🎉**

You've taken your first steps into engine development. Every great engine (Unity, Unreal, Godot) started with these same fundamentals. You're on your way!

Keep going - you've got this! 💪
