# 🎮 PHASE 2: Logging System - Complete Tutorial

## 📋 Phase 2 Overview

**What We're Building:**

A professional logging system with colored output, severity levels, and separate loggers for engine vs. game code.

**Time to Complete:** 45-60 minutes

**Prerequisites:**

- ✅ Phase 1 complete (Application class running)
- ✅ Browser shows "Hello Engine!" at 60 FPS
- ✅ No errors in console

---

## 🎯 Phase 2 Goals

### What You'll Create

```
Engine/
└── Core/
    ├── Application.ts (existing)
    └── Log.ts          ← NEW!
```

### Features You'll Build

1. ✅ **Colored Console Output** - Red for errors, yellow for warnings, cyan for debug
2. ✅ **Severity Levels** - TRACE → DEBUG → INFO → WARN → ERROR → CRITICAL
3. ✅ **Separate Loggers** - Engine logs vs. Client/Game logs
4. ✅ **Timestamps** - Know exactly when things happened
5. ✅ **Configurable** - Can filter log levels (hide debug in production)
6. ✅ **Custom Loggers** - Create your own named loggers

### Godot Connection

**Godot has these logging functions:**

```cpp
print("Info message")
print_warning("Warning message")
print_error("Error message")
push_error("Error with stack trace")
```

**We're building the TypeScript equivalent!**

---

## 📚 Mini-Lesson: Why Do We Need a Logging System?

### The Problem with console.log()

**What most beginners do:**

```typescript
console.log("Player position:", x, y);
console.log("ERROR: Player fell off map!");
console.log("Game started");
```

**Problems:**

- ❌ All messages look the same (hard to spot errors)
- ❌ Can't turn off debug messages in production
- ❌ No timestamps (when did this happen?)
- ❌ Can't tell if it's engine code or game code
- ❌ Hard to search/filter in console

### The Solution: Professional Logging

**What we're building:**

```typescript
Log.debug("Player position:", x, y);           // Cyan - for debugging
Log.error("Player fell off map!");             // Red - critical issue!
Log.info("Game started");                      // White - normal info

// Filter by level:
Log.setEngineLevel(LogLevel.INFO);  // Hide debug messages
```

**Benefits:**

- ✅ Color-coded by severity (spot errors instantly!)
- ✅ Can hide low-priority logs
- ✅ Timestamps on everything
- ✅ Separate engine vs. game logs
- ✅ Professional and scalable

---

## 📍 STEP 1: Understanding Log Levels (5 minutes)

### 🎯 Goal

Understand the concept of log severity levels before coding.

### The Log Level Hierarchy

```
TRACE    (0) - Extremely detailed (every frame, every calculation)
   ↓
DEBUG    (1) - Debugging information (useful during development)
   ↓
INFO     (2) - General information (app started, config loaded)
   ↓
WARN     (3) - Warnings (something odd, but not breaking)
   ↓
ERROR    (4) - Errors (something failed, but app still running)
   ↓
CRITICAL (5) - Critical errors (app is crashing, data corruption)
```

### When to Use Each Level

| Level | When to Use | Example |

|-------|-------------|---------|

| TRACE | Super detailed debugging | "Mouse moved to (123, 456)" |

| DEBUG | Development debugging | "Loading texture: player.png" |

| INFO | Normal operation | "Game started", "Player connected" |

| WARN | Potential problems | "Low memory", "Deprecated function used" |

| ERROR | Failures | "Failed to load texture", "Network timeout" |

| CRITICAL | Severe failures | "Out of memory", "Corrupted save file" |

### Why Levels Matter

**During Development:**

- Show everything (TRACE and above)
- Help debug issues

**In Production:**

- Only show WARN and above
- Hide debug spam
- Keep console clean for users

**Example:**

```typescript
// Development: See everything
Log.setEngineLevel(LogLevel.TRACE);  // Show all logs

// Production: Only important stuff
Log.setEngineLevel(LogLevel.WARN);   // Only warnings and errors
```

---

## 📍 STEP 2: Create the Log System (15 minutes)

### 🎯 Goal

Build the `Log.ts` file with Logger class and static Log class.

### Step 2.1: Create Engine/Core/Log.ts

Create a new file: `Engine/Core/Log.ts`

```typescript
/**
 * Log System - Professional logging with colors and levels
 * 
 * Inspired by Godot's print_* functions and standard logging libraries.
 * 
 * USAGE:
 * Log.info("Application started");          // Engine log
 * Log.clientInfo("Player spawned");         // Game log
 * Log.error("Failed to load resource");     // Engine error
 * 
 * GODOT EQUIVALENT:
 * Log.info()     = print()
 * Log.warn()     = print_warning()
 * Log.error()    = print_error()
 * Log.critical() = push_error()
 */

/**
 * Log Levels - from least to most severe
 * 
 * TRACE < DEBUG < INFO < WARN < ERROR < CRITICAL
 */
export enum LogLevel {
  TRACE = 0,      // Extremely detailed (every frame)
  DEBUG = 1,      // Debugging information
  INFO = 2,       // General information
  WARN = 3,       // Warnings (potential issues)
  ERROR = 4,      // Errors (failures)
  CRITICAL = 5,   // Critical errors (severe failures)
}

/**
 * Logger - A single logger instance with a name and minimum level
 * 
 * You can create multiple loggers for different parts of your code:
 * - Engine logger (for engine code)
 * - Client logger (for game code)
 * - Custom loggers (for specific systems)
 */
export class Logger {
  private name: string;
  private minLevel: LogLevel;

  /**
   * Create a new logger
   * 
   * @param name - Logger name (shows in console: [ENGINE], [CLIENT], etc.)
   * @param minLevel - Minimum level to log (default: TRACE = log everything)
   */
  constructor(name: string, minLevel: LogLevel = LogLevel.TRACE) {
    this.name = name;
    this.minLevel = minLevel;
  }

  /**
   * Set minimum log level
   * 
   * Logs below this level will be ignored.
   * 
   * Example:
   * logger.setLevel(LogLevel.INFO);  // Hides TRACE and DEBUG logs
   * 
   * @param level - New minimum level
   */
  public setLevel(level: LogLevel): void {
    this.minLevel = level;
  }

  /**
   * Get current minimum level
   */
  public getLevel(): LogLevel {
    return this.minLevel;
  }

  // ========================================
  // LOG METHODS (one for each level)
  // ========================================

  /**
   * TRACE - Extremely detailed debugging
   * 
   * Use for: Every frame logs, mouse movements, detailed calculations
   * Color: Gray (dim)
   */
  public trace(...args: any[]): void {
    if (this.minLevel <= LogLevel.TRACE) {
      this.log('TRACE', 'color: #888888', ...args);
    }
  }

  /**
   * DEBUG - General debugging information
   * 
   * Use for: Loading resources, configuration, development info
   * Color: Cyan (bright)
   */
  public debug(...args: any[]): void {
    if (this.minLevel <= LogLevel.DEBUG) {
      this.log('DEBUG', 'color: #4ec9b0', ...args);
    }
  }

  /**
   * INFO - Normal information messages
   * 
   * Use for: Application started, user actions, normal flow
   * Color: White
   */
  public info(...args: any[]): void {
    if (this.minLevel <= LogLevel.INFO) {
      this.log('INFO ', 'color: #d4d4d4', ...args);
    }
  }

  /**
   * WARN - Warnings (potential problems)
   * 
   * Use for: Deprecated functions, unusual situations, low resources
   * Color: Yellow (bold)
   */
  public warn(...args: any[]): void {
    if (this.minLevel <= LogLevel.WARN) {
      this.log('WARN ', 'color: #dcdcaa; font-weight: bold', ...args);
    }
  }

  /**
   * ERROR - Errors (failures)
   * 
   * Use for: Failed to load file, network errors, invalid input
   * Color: Red (bold)
   */
  public error(...args: any[]): void {
    if (this.minLevel <= LogLevel.ERROR) {
      this.log('ERROR', 'color: #f48771; font-weight: bold', ...args);
    }
  }

  /**
   * CRITICAL - Critical errors (severe failures)
   * 
   * Use for: Out of memory, data corruption, app crashing
   * Color: White on red background (bold)
   */
  public critical(...args: any[]): void {
    if (this.minLevel <= LogLevel.CRITICAL) {
      this.log('CRIT ', 'color: white; background: #f44747; font-weight: bold; padding: 2px 4px', ...args);
    }
  }

  // ========================================
  // INTERNAL METHODS
  // ========================================

  /**
   * Internal log method - does the actual logging
   * 
   * Format: [HH:MM:SS.mmm] [LOGGER] [LEVEL] message
   * Example: [12:34:56.789] [ENGINE] [INFO ] Application started
   * 
   * @param level - Level string (TRACE, DEBUG, etc.)
   * @param style - CSS style for console
   * @param args - Things to log
   */
  private log(level: string, style: string, ...args: any[]): void {
    // Get current time as HH:MM:SS.mmm
    const now = new Date();
    const timestamp = now.toISOString().substring(11, 23); // "12:34:56.789"

    // Format: [timestamp] [name] [level]
    const prefix = `[${timestamp}] [${this.name}] [${level}]`;

    // Log with color styling
    console.log(
      `%c${prefix}`,  // %c means "use the style in next argument"
      style,          // The CSS style
      ...args         // The actual message
    );
  }
}

/**
 * Log - Static class with pre-configured loggers
 * 
 * This is the main class you'll use throughout your code.
 * 
 * USAGE:
 * // Engine code:
 * Log.info("Engine started");
 * Log.error("Failed to initialize");
 * 
 * // Game code:
 * Log.clientInfo("Player spawned");
 * Log.clientWarn("Low health!");
 * 
 * // Configure log levels:
 * Log.setEngineLevel(LogLevel.INFO);   // Hide debug logs
 * Log.setClientLevel(LogLevel.WARN);   // Only show warnings and errors
 * 
 * // Create custom logger:
 * const audioLog = Log.createLogger("AUDIO");
 * audioLog.debug("Playing sound: explosion.wav");
 */
export class Log {
  // ========================================
  // PRE-CONFIGURED LOGGERS
  // ========================================

  /**
   * Engine logger - for engine code
   * Shows as [ENGINE] in console
   */
  private static engineLogger = new Logger('ENGINE');

  /**
   * Client logger - for game/application code
   * Shows as [CLIENT] in console
   */
  private static clientLogger = new Logger('CLIENT');

  // ========================================
  // ENGINE LOGGING METHODS
  // Use these in engine code (Application, Renderer, etc.)
  // ========================================

  public static trace(...args: any[]): void {
    Log.engineLogger.trace(...args);
  }

  public static debug(...args: any[]): void {
    Log.engineLogger.debug(...args);
  }

  public static info(...args: any[]): void {
    Log.engineLogger.info(...args);
  }

  public static warn(...args: any[]): void {
    Log.engineLogger.warn(...args);
  }

  public static error(...args: any[]): void {
    Log.engineLogger.error(...args);
  }

  public static critical(...args: any[]): void {
    Log.engineLogger.critical(...args);
  }

  // ========================================
  // CLIENT LOGGING METHODS
  // Use these in game code (SandboxApp, player scripts, etc.)
  // ========================================

  public static clientTrace(...args: any[]): void {
    Log.clientLogger.trace(...args);
  }

  public static clientDebug(...args: any[]): void {
    Log.clientLogger.debug(...args);
  }

  public static clientInfo(...args: any[]): void {
    Log.clientLogger.info(...args);
  }

  public static clientWarn(...args: any[]): void {
    Log.clientLogger.warn(...args);
  }

  public static clientError(...args: any[]): void {
    Log.clientLogger.error(...args);
  }

  public static clientCritical(...args: any[]): void {
    Log.clientLogger.critical(...args);
  }

  // ========================================
  // LOGGER MANAGEMENT
  // ========================================

  /**
   * Set minimum log level for ENGINE logger
   * 
   * Example:
   * Log.setEngineLevel(LogLevel.INFO);  // Hide TRACE and DEBUG logs
   * 
   * @param level - New minimum level
   */
  public static setEngineLevel(level: LogLevel): void {
    Log.engineLogger.setLevel(level);
  }

  /**
   * Set minimum log level for CLIENT logger
   * 
   * @param level - New minimum level
   */
  public static setClientLevel(level: LogLevel): void {
    Log.clientLogger.setLevel(level);
  }

  /**
   * Get current engine log level
   */
  public static getEngineLevel(): LogLevel {
    return Log.engineLogger.getLevel();
  }

  /**
   * Get current client log level
   */
  public static getClientLevel(): LogLevel {
    return Log.clientLogger.getLevel();
  }

  /**
   * Create a custom logger
   * 
   * Useful for specific systems (audio, physics, networking)
   * 
   * Example:
   * const renderLog = Log.createLogger("RENDER", LogLevel.DEBUG);
   * renderLog.info("Drawing 1000 sprites");
   * 
   * @param name - Logger name (shows in console)
   * @param minLevel - Minimum level (default: TRACE)
   */
  public static createLogger(name: string, minLevel: LogLevel = LogLevel.TRACE): Logger {
    return new Logger(name, minLevel);
  }
}
```

**💡 What This Code Does:**

**LogLevel enum:**

- Defines severity levels (0-5)
- Used to filter logs

**Logger class:**

- A logger with a name (ENGINE, CLIENT, CUSTOM)
- Has methods for each log level (trace, debug, info, etc.)
- Filters logs based on minimum level
- Adds colored styling with `%c` console formatting

**Log static class:**

- Pre-configured loggers (engine + client)
- Easy-to-use static methods
- Can create custom loggers

**Key TypeScript Concepts:**

- `enum` - Enumeration of constants
- `static` - Class-level methods (don't need instance)
- `...args: any[]` - Rest parameters (accept any number of arguments)
- `private static` - Shared between all instances

**✅ Verification:** No red squiggles in the file

---

## 📍 STEP 3: Update Application.ts to Use Log (10 minutes)

### 🎯 Goal

Replace all `console.log()` calls in Application with the new Log system.

### Step 3.1: Import Log in Application.ts

Open `Engine/Core/Application.ts` and add this import at the top:

```typescript
import { Log } from './Log';
```

**Full top of file should look like:**

```typescript
import { Log } from './Log';

/**
 * Application - The Core of the Game Engine
 * ...
 */
export abstract class Application {
  // ... rest of code
}
```

---

### Step 3.2: Replace console.log with Log Calls

**FIND this in the constructor:**

```typescript
console.log('⚙️ Application: Initializing...');
// ... code ...
console.log('✅ Application: Initialized');
```

**REPLACE with:**

```typescript
Log.info('Application: Initializing...');
// ... code ...
Log.info('Application: Initialized');
```

---

**FIND this in the `run()` method:**

```typescript
console.log('🚀 Application: Starting...');
// ... code ...
console.log('✅ Application: Running');
```

**REPLACE with:**

```typescript
Log.info('Application: Starting...');
// ... code ...
Log.info('Application: Running');
```

---

**FIND this in the `stop()` method:**

```typescript
console.log('🛑 Application: Stopping...');
```

**REPLACE with:**

```typescript
Log.info('Application: Stopping...');
```

---

**FIND this in the `onResize()` method:**

```typescript
console.log(`📐 Application: Window resized to ${width}x${height}`);
```

**REPLACE with:**

```typescript
Log.debug(`Application: Window resized to ${width}x${height}`);
```

**💡 Why DEBUG for resize?**

- Window resizing happens frequently
- Not critical information
- DEBUG lets us filter it out if needed

---

### Step 3.3: Complete Updated Application.ts

**Your Application.ts should now look like this (key parts):**

```typescript
import { Log } from './Log';

export abstract class Application {
  // ... properties ...

  constructor() {
    Log.info('Application: Initializing...');
    
    const canvas = document.getElementById('canvas') as HTMLCanvasElement;
    
    if (!canvas) {
      // This is an error - use Log.error!
      Log.error('Canvas element not found! Add <canvas id="canvas"></canvas> to your HTML');
      throw new Error('❌ Canvas element not found!');
    }
    
    this.canvas = canvas;
    this.resizeCanvas();
    window.addEventListener('resize', () => this.resizeCanvas());
    
    Log.info('Application: Initialized');
  }

  public run(): void {
    Log.info('Application: Starting...');
    
    this.running = true;
    this.lastFrameTime = performance.now();
    this.onInit();
    this.gameLoop();
    
    Log.info('Application: Running');
  }

  public stop(): void {
    Log.info('Application: Stopping...');
    this.running = false;
  }

  private resizeCanvas(): void {
    this.canvas.width = window.innerWidth;
    this.canvas.height = window.innerHeight;
    this.onResize(this.canvas.width, this.canvas.height);
  }

  protected onResize(width: number, height: number): void {
    Log.debug(`Application: Window resized to ${width}x${height}`);
  }

  // ... rest of methods unchanged ...
}
```

**✅ Verification:** No TypeScript errors

---

## 📍 STEP 4: Update SandboxApp.ts to Use Log (10 minutes)

### 🎯 Goal

Use the CLIENT logger in game code to distinguish engine logs from game logs.

### Step 4.1: Import Log in SandboxApp.ts

Open `Sandbox/SandboxApp.ts` and add import:

```typescript
import { Application } from '../Engine/Core/Application';
import { Log } from '../Engine/Core/Log';  // ← ADD THIS
```

---

### Step 4.2: Replace All console.log Calls

**FIND this in `onInit()`:**

```typescript
console.log('🎮 SandboxApp: Initializing...');
console.log(`📐 Canvas size: ${this.canvas.width} x ${this.canvas.height}`);
console.log('✅ SandboxApp: Ready!');
```

**REPLACE with:**

```typescript
Log.clientInfo('SandboxApp: Initializing...');
Log.clientInfo(`Canvas size: ${this.canvas.width} x ${this.canvas.height}`);
Log.clientInfo('SandboxApp: Ready!');
```

**💡 Why `clientInfo`?**

- This is GAME code, not engine code
- Shows as [CLIENT] in console
- Easy to tell game logs from engine logs!

---

**FIND this in `onUpdate()`:**

```typescript
if (this.frameCount % 60 === 0) {
  console.log(`Frame ${this.frameCount} | DeltaTime: ${deltaTime.toFixed(4)}s | FPS: ${this.currentFPS}`);
}
```

**REPLACE with:**

```typescript
if (this.frameCount % 60 === 0) {
  Log.clientDebug(`Frame ${this.frameCount} | DeltaTime: ${deltaTime.toFixed(4)}s | FPS: ${this.currentFPS}`);
}
```

**💡 Why `clientDebug`?**

- Frame logs are debugging info
- DEBUG level means we can filter them out later

---

**FIND this in `onResize()`:**

```typescript
console.log(`🎮 SandboxApp: Window resized to ${width}x${height}`);
```

**REPLACE with:**

```typescript
Log.clientDebug(`SandboxApp: Window resized to ${width}x${height}`);
```

---

### Step 4.3: Add Test Logs to See All Levels

**Add this at the END of `onInit()` method:**

```typescript
protected onInit(): void {
  Log.clientInfo('SandboxApp: Initializing...');
  Log.clientInfo(`Canvas size: ${this.canvas.width} x ${this.canvas.height}`);
  Log.clientInfo('SandboxApp: Ready!');

  // Test all log levels (ADD THIS BLOCK)
  Log.clientTrace('This is a TRACE message (very detailed)');
  Log.clientDebug('This is a DEBUG message (development info)');
  Log.clientInfo('This is an INFO message (normal operation)');
  Log.clientWarn('This is a WARN message (potential problem)');
  Log.clientError('This is an ERROR message (something failed)');
  Log.clientCritical('This is a CRITICAL message (severe failure)');
}
```

**💡 What This Does:**

- Tests all log levels
- Shows the different colors
- Helps you see what each level looks like

---

## 📍 STEP 5: Update main.ts to Use Log (5 minutes)

### 🎯 Goal

Clean up the entry point with professional logging.

### Step 5.1: Import Log and Update main.ts

Open `Sandbox/main.ts` and replace with:

```typescript
/**
 * Entry Point - Where Everything Starts!
 */

import { SandboxApp } from './SandboxApp';
import { Log } from '../Engine/Core/Log';

/**
 * Main function - creates and starts the engine
 */
function main() {
  // Print header
  console.log('='.repeat(50));
  console.log('🎮 WEB GAME ENGINE - Phase 2');
  console.log('='.repeat(50));
  console.log('');

  Log.clientInfo('Starting Web Game Engine...');
  
  // Create the application
  const app = new SandboxApp();
  
  // Start the engine!
  app.run();
  
  Log.clientInfo('Engine is running!');
  Log.clientInfo('Press F12 to open console and see colored logs');
  Log.clientInfo('Type "app.stop()" to stop the engine');
  Log.clientInfo('Type "Log.setClientLevel(2)" to hide debug logs');
  
  // Make app accessible from browser console for debugging
  (window as any).app = app;
  (window as any).Log = Log;  // ← NEW! Access Log from console
  (window as any).LogLevel = await import('../Engine/Core/Log').then(m => m.LogLevel);
}

// Start when DOM is ready
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', main);
} else {
  main();
}
```

**💡 What Changed:**

- Import Log
- Use `Log.clientInfo()` instead of console.log
- Expose `Log` to console (for testing)
- Better instructions for user

**✅ Verification:** No TypeScript errors

---

## 🧪 TESTING PHASE 2 - Does the Logging System Work?

### Test 1: Run and See Colored Logs

```bash
npm run dev
```

Open http://localhost:3000/ and **press F12** to open console.

**Expected Output:**

```
==================================================
🎮 WEB GAME ENGINE - Phase 2
==================================================

[12:34:56.789] [CLIENT] [INFO ] Starting Web Game Engine...
[12:34:56.790] [ENGINE] [INFO ] Application: Initializing...
[12:34:56.791] [ENGINE] [INFO ] Application: Initialized
[12:34:56.792] [ENGINE] [INFO ] Application: Starting...
[12:34:56.793] [CLIENT] [INFO ] SandboxApp: Initializing...
[12:34:56.794] [CLIENT] [INFO ] Canvas size: 1920 x 1080
[12:34:56.795] [CLIENT] [INFO ] SandboxApp: Ready!
[12:34:56.796] [CLIENT] [TRACE] This is a TRACE message (very detailed)
[12:34:56.797] [CLIENT] [DEBUG] This is a DEBUG message (development info)
[12:34:56.798] [CLIENT] [INFO ] This is an INFO message (normal operation)
[12:34:56.799] [CLIENT] [WARN ] This is a WARN message (potential problem)
[12:34:56.800] [CLIENT] [ERROR] This is an ERROR message (something failed)
[12:34:56.801] [CLIENT] [CRIT ] This is a CRITICAL message (severe failure)
[12:34:56.802] [ENGINE] [INFO ] Application: Running
[12:34:56.803] [CLIENT] [INFO ] Engine is running!
...
[12:34:57.800] [CLIENT] [DEBUG] Frame 60 | DeltaTime: 0.0167s | FPS: 60
```

**✅ Success Criteria:**

- ✅ All logs have timestamps `[HH:MM:SS.mmm]`
- ✅ Engine logs show `[ENGINE]`
- ✅ Game logs show `[CLIENT]`
- ✅ Log levels show: TRACE, DEBUG, INFO, WARN, ERROR, CRIT
- ✅ Colors are different:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                - TRACE = gray
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                - DEBUG = cyan
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                - INFO = white
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                - WARN = yellow/bold
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                - ERROR = red/bold
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                - CRITICAL = white on red background

---

### Test 2: Filter Log Levels

In browser console, type:

```javascript
// Hide TRACE and DEBUG logs (only show INFO and above)
Log.setClientLevel(2);
```

**Reload the page (F5).**

**Expected:**

- TRACE and DEBUG logs no longer show
- INFO, WARN, ERROR, CRIT still show

**✅ Success:** Log filtering works!

---

### Test 3: Engine vs Client Logs

In console, type:

```javascript
// Engine logs
Log.info("This is an engine log");
Log.warn("Engine warning");
Log.error("Engine error");

// Client/Game logs
Log.clientInfo("This is a game log");
Log.clientWarn("Game warning");
Log.clientError("Game error");
```

**Expected Output:**

```
[12:35:01.234] [ENGINE] [INFO ] This is an engine log
[12:35:01.235] [ENGINE] [WARN ] Engine warning
[12:35:01.236] [ENGINE] [ERROR] Engine error
[12:35:01.237] [CLIENT] [INFO ] This is a game log
[12:35:01.238] [CLIENT] [WARN ] Game warning
[12:35:01.239] [CLIENT] [ERROR] Game error
```

**✅ Success:** Can distinguish engine from game logs!

---

### Test 4: Create Custom Logger

In console, type:

```javascript
const audioLog = Log.createLogger("AUDIO");
audioLog.info("Playing sound: explosion.wav");
audioLog.debug("Volume: 0.8");
audioLog.warn("Sound file not found!");
```

**Expected Output:**

```
[12:35:10.123] [AUDIO] [INFO ] Playing sound: explosion.wav
[12:35:10.124] [AUDIO] [DEBUG] Volume: 0.8
[12:35:10.125] [AUDIO] [WARN ] Sound file not found!
```

**✅ Success:** Custom loggers work!

---

### Test 5: Resize Window

Resize your browser window.

**Expected:**

```
[12:35:15.678] [ENGINE] [DEBUG] Application: Window resized to 1024x768
[12:35:15.679] [CLIENT] [DEBUG] SandboxApp: Window resized to 1024x768
```

**✅ Success:** Resize logs show at DEBUG level

---

## 🐛 TROUBLESHOOTING PHASE 2

### Problem: Logs Don't Have Colors

**Cause:** Console styling might not work in all browsers/environments.

**Fix:**

- Try Chrome (best support for console styling)
- Check if browser console has CSS styling enabled
- Some IDEs' integrated consoles don't support colors

---

### Problem: "Cannot find module './Log'" Error

**Fix:**

1. Make sure `Log.ts` is in `Engine/Core/` folder
2. Check capitalization (Log not log)
3. Restart dev server (Ctrl+C, then `npm run dev`)
4. Clear browser cache (Ctrl+Shift+R)

---

### Problem: All Logs Show Up Even After Setting Level

**Cause:** You need to reload the page after changing log level.

**Fix:**

```javascript
// Set level
Log.setClientLevel(2);

// Then reload page (F5)
```

---

### Problem: TypeScript Error "LogLevel is not exported"

**Fix:**

Make sure `Log.ts` exports LogLevel:

```typescript
export enum LogLevel { ... }
```

---

### Problem: Timestamps Are Wrong

**Cause:** Browser timezone settings.

**Not a Problem:** The timestamp is just for relative timing, not absolute time. What matters is seeing when things happen relative to each other.

---

## ✅ PHASE 2 COMPLETION CHECKLIST

### Files Created

- [ ] `Engine/Core/Log.ts` created with Logger and Log classes
- [ ] LogLevel enum defined (TRACE through CRITICAL)

### Code Updated

- [ ] `Application.ts` imports and uses Log
- [ ] All console.log in Application replaced with Log.*
- [ ] `SandboxApp.ts` imports and uses Log
- [ ] All console.log in SandboxApp replaced with Log.client*
- [ ] `main.ts` imports and uses Log
- [ ] Log and LogLevel exposed to console

### Functionality

- [ ] Dev server runs without errors
- [ ] Colored logs appear in console
- [ ] Timestamps show on all logs
- [ ] [ENGINE] vs [CLIENT] distinction works
- [ ] All log levels work (TRACE, DEBUG, INFO, WARN, ERROR, CRIT)
- [ ] Log level filtering works (`setClientLevel()`, `setEngineLevel()`)
- [ ] Custom loggers can be created
- [ ] Resize logs show at DEBUG level
- [ ] No TypeScript errors

### Understanding

- [ ] I understand log levels and when to use each
- [ ] I understand the difference between engine and client loggers
- [ ] I understand how to filter logs
- [ ] I know when to use Log vs Log.client methods
- [ ] I understand static classes and methods

---

## 🎉 PHASE 2 COMPLETE!

### 🏆 What You've Accomplished

**YOU BUILT:**

- ✅ Professional logging system with 6 severity levels
- ✅ Colored console output (easy to spot errors!)
- ✅ Separate engine and client loggers
- ✅ Timestamps on all logs
- ✅ Configurable log filtering
- ✅ Custom logger creation
- ✅ Godot-style logging (print_warning, print_error equivalent)

**YOU LEARNED:**

- ✅ Enums in TypeScript
- ✅ Static classes and methods
- ✅ Rest parameters (`...args`)
- ✅ Console styling with `%c`
- ✅ Professional logging practices
- ✅ Log levels and when to use them

**WHAT YOU HAVE NOW:**

```
A game engine with:
- 60 FPS game loop ✅
- Professional logging system ✅
- Colored, timestamped logs ✅
- Easy debugging ✅
- Production-ready error handling ✅
```

---

## 🎓 Professional Usage Guide

### How to Use Logs in Your Code

**Engine Code (Application, Renderer, Physics):**

```typescript
// Use Log.* methods
Log.info("System initialized");
Log.debug("Configuration loaded");
Log.warn("Deprecated feature used");
Log.error("Failed to load resource");
```

**Game Code (SandboxApp, Player scripts, Game logic):**

```typescript
// Use Log.client* methods
Log.clientInfo("Player spawned");
Log.clientDebug("Player position:", x, y);
Log.clientWarn("Low health!");
Log.clientError("Save file corrupted");
```

**For Specific Systems:**

```typescript
// Create custom logger
const renderLog = Log.createLogger("RENDER");
const physicsLog = Log.createLogger("PHYSICS");
const audioLog = Log.createLogger("AUDIO");

renderLog.debug("Drew 1000 sprites in 2ms");
physicsLog.warn("High physics step time: 50ms");
audioLog.error("Failed to play sound: explosion.wav");
```

---

### Production Configuration

**Development (see everything):**

```typescript
Log.setEngineLevel(LogLevel.TRACE);
Log.setClientLevel(LogLevel.TRACE);
```

**Production (only important stuff):**

```typescript
Log.setEngineLevel(LogLevel.WARN);
Log.setClientLevel(LogLevel.WARN);
```

**Testing (moderate verbosity):**

```typescript
Log.setEngineLevel(LogLevel.DEBUG);
Log.setClientLevel(LogLevel.INFO);
```

---

## 🎯 WHAT'S NEXT: PHASE 3 - Variant System

**Phase 3 Preview:**

In the next phase, you'll build Godot's **Variant system** - the foundation for dynamic properties!

**What You'll Build:**

- ✅ Variant class (can hold any type: number, string, Vector2, etc.)
- ✅ Type checking and conversion
- ✅ Foundation for Inspector and Serialization
- ✅ PropertyInfo system (describes properties for editor)

**Why It Matters:**

This is how Godot's inspector works! Every property (position, color, speed) is a Variant that can be displayed and edited in the editor.

**Estimated Time:** 1.5-2 hours

**When You're Ready:**

Take a break! Phase 3 will be more complex but very rewarding. You're building the core systems that make a real engine!

---

## 💭 Reflection Questions

**Test Your Understanding:**

1. **What's the difference between `Log.info()` and `Log.clientInfo()`?**

<details>

<summary>Answer</summary>

`Log.info()` is for engine code (shows [ENGINE]), `Log.clientInfo()` is for game code (shows [CLIENT]). This helps distinguish where logs are coming from.

</details>

2. **When should you use `Log.debug()` vs `Log.error()`?**

<details>

<summary>Answer</summary>

`Log.debug()` for development/debugging info (can be hidden in production). `Log.error()` for actual failures/problems that need attention.

</details>

3. **What does `Log.setClientLevel(LogLevel.WARN)` do?**

<details>

<summary>Answer</summary>

It hides all client logs below WARN level. Only WARN, ERROR, and CRITICAL logs will show. TRACE, DEBUG, and INFO are hidden.

</details>

4. **Why use a logging system instead of `console.log()`?**

<details>

<summary>Answer</summary>

Professional logging gives you: colored output (spot errors fast), filtering (hide debug in production), timestamps, and organized logs (engine vs game). Makes debugging much easier!

</details>

---

## 📚 Additional Resources

**Want to learn more?**

- **Console Styling:** https://developer.mozilla.org/en-US/docs/Web/API/console#styling_console_output
- **TypeScript Enums:** https://www.typescriptlang.org/docs/handbook/enums.html
- **Static Methods:** https://www.typescriptlang.org/docs/handbook/2/classes.html#static-members
- **Logging Best Practices:** https://betterstack.com/community/guides/logging/how-to-start-logging-with-node-js/

---

**Congratulations! 🎉 You now have professional logging like a real game engine!**

You're building real engine systems. Each phase adds another layer. Keep going! 💪