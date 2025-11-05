# 🎮 Web Game Engine - Phase 2: Logging System

## 👋 Welcome to Phase 2!

In Phase 1, you built a game engine that runs at 60 FPS. But we used basic `console.log()` everywhere. That's fine for learning, but **professional engines need professional logging!**

**What We're Building:**
A logging system inspired by Godot's `print()`, `print_warning()`, and `print_error()` functions.

**Time Investment:** 45-60 minutes
**Difficulty:** Easy (builds on Phase 1 concepts)

---

## 📖 Prerequisites

Before starting Phase 2, make sure:
- ✅ Phase 1 is complete
- ✅ Browser shows "Hello Engine!" at 60 FPS
- ✅ No errors in console
- ✅ You understand TypeScript classes (from Phase 1)

---

## 🎯 What We're Building in Phase 2

```
START: Engine with basic console.log
    ↓
STEP 1: Understand why logging matters
    ↓
STEP 2: Create Log.ts with LogLevel enum
    ↓
STEP 3: Build Logger class
    ↓
STEP 4: Build static Log class
    ↓
STEP 5: Test the logging system
    ↓
STEP 6: Replace console.log in Application
    ↓
STEP 7: Replace console.log in SandboxApp
    ↓
END: Professional logging with colors, levels, and timestamps!
```

**Total Time:** 45-60 minutes

Let's go! 🚀

---

## 📍 STEP 1: Why Do We Need a Logging System? (5 minutes)

### 🎯 Goal
Understand the problem we're solving and what Godot does.

### 📚 The Problem with console.log()

**What Phase 1 looks like now:**

Open your browser console (F12) and look at your logs:

```
⚙️ Application: Initializing...
✅ Application: Initialized
🚀 Application: Starting...
🎮 SandboxApp: Initializing...
📐 Canvas size: 1920 x 1080
✅ SandboxApp: Ready!
```

**Problems:**
1. ❌ All messages look the same (hard to spot errors!)
2. ❌ Can't turn off debug messages (they'll slow down production)
3. ❌ No timestamps (when did this happen?)
4. ❌ Can't tell engine logs from game logs
5. ❌ Hard to filter in console

### 📚 How Godot Handles Logging

**Godot has these functions:**

```gdscript
# GDScript (Godot's language)
print("Game started")                    # Normal info
print_debug("Player pos: ", x, y)       # Debug info
push_warning("Low health!")             # Warning (yellow in editor)
push_error("Failed to load level!")     # Error (red in editor)
```

**In Godot's C++ engine core:**

```cpp
// C++ (Godot engine internals)
OS::print("Info message");                              // Normal output
OS::print_error(func, file, line, "Error!", reason);    // Detailed error
_err_print_error(FUNCTION_STR, __FILE__, __LINE__, "Failed!");  // Error macro
```

**What Godot's logging provides:**
- ✅ Different colors for different severities
- ✅ File, line, and function information for errors
- ✅ Can add custom error handlers
- ✅ Clear distinction between types of messages

### 📚 What We're Building

**Our TypeScript equivalent:**

```typescript
// For ENGINE code
Log.info("Application started");           // White - normal info
Log.debug("Frame delta:", deltaTime);      // Cyan - debugging
Log.warn("FPS dropped below 30");          // Yellow - warning
Log.error("Failed to load texture!");      // Red - error
Log.critical("Canvas not found!");         // Red background - critical!

// For GAME code  
Log.clientInfo("Player spawned");          // White - game info
Log.clientDebug("Player pos:", x, y);      // Cyan - game debug
Log.clientError("Player died!");           // Red - game error
```

**What it looks like in browser:**

```
[12:34:56.789] [ENGINE] [INFO] Application started
[12:34:56.790] [CLIENT] [INFO] Player spawned
[12:34:57.123] [ENGINE] [WARN] FPS dropped below 30
[12:34:58.456] [ENGINE] [ERROR] Failed to load texture!
```

**With colors:**
- TRACE = Gray (very detailed)
- DEBUG = Cyan (debugging info)
- INFO = White (normal info)
- WARN = Yellow/Bold (warnings)
- ERROR = Red/Bold (errors)
- CRITICAL = White on Red background (severe!)

### 🎓 Key Concepts You'll Learn

| Concept | What You'll Learn |
|---------|-------------------|
| **Enums** | How to define a set of named constants |
| **Static Classes** | Classes with methods you call directly (no `new`) |
| **Console Styling** | How to add colors to console output |
| **Log Levels** | Industry-standard severity levels |
| **Logger Pattern** | Professional logging architecture |

**💡 Godot Pattern:**
Just like Godot separates `print()`, `print_warning()`, and `print_error()`, we're building different log levels. This is how ALL professional engines work (Unity, Unreal, Godot, etc.)!

---

## 📍 STEP 2: Understanding Log Levels (10 minutes)

### 🎯 Goal
Learn what log levels are and why they exist.

### 📚 Mini-Lesson: Log Levels

**Every professional logging system has levels:**

```
TRACE    →  DEBUG  →  INFO  →  WARN  →  ERROR  →  CRITICAL
(most)                                            (least)
messages                                          messages
```

**What each level means:**

| Level | When to Use | Example | Color |
|-------|-------------|---------|-------|
| **TRACE** | Every frame, extreme detail | "Rendering frame 12345" | Gray |
| **DEBUG** | Debugging, development only | "Player position: (10, 5)" | Cyan |
| **INFO** | Normal information | "Application started" | White |
| **WARN** | Potential problem | "FPS dropped below 30" | Yellow |
| **ERROR** | Something failed | "Failed to load texture" | Red |
| **CRITICAL** | Severe failure | "Cannot find canvas element" | Red BG |

### 📚 Why Levels Matter

**Scenario: You're developing your game**

```typescript
// During development, you want ALL logs
Log.setEngineLevel(LogLevel.TRACE);  // Show everything!

Log.trace("Frame 12345");               // ✅ Shows (gray)
Log.debug("Player pos:", 10, 5);       // ✅ Shows (cyan)
Log.info("Game started");              // ✅ Shows (white)
Log.warn("Low FPS");                   // ✅ Shows (yellow)
Log.error("Failed to load");           // ✅ Shows (red)
```

**Scenario: Your game is released to players**

```typescript
// In production, only show important messages
Log.setEngineLevel(LogLevel.WARN);  // Only warnings and above!

Log.trace("Frame 12345");               // ❌ Hidden (too noisy)
Log.debug("Player pos:", 10, 5);       // ❌ Hidden (debug only)
Log.info("Game started");              // ❌ Hidden (not important)
Log.warn("Low FPS");                   // ✅ Shows (important!)
Log.error("Failed to load");           // ✅ Shows (important!)
```

**This is EXACTLY how Godot, Unity, and Unreal work!**

### 📚 Godot's Equivalent

| Our System | Godot Equivalent | When to Use |
|------------|------------------|-------------|
| `Log.trace()` | `print_verbose()` | Extreme detail |
| `Log.debug()` | `print_debug()` | Debugging |
| `Log.info()` | `print()` | Normal info |
| `Log.warn()` | `push_warning()` | Warnings |
| `Log.error()` | `push_error()` | Errors |
| `Log.critical()` | `CRASH_NOW()` | Critical failures |

---

## 📍 STEP 3: Create Log.ts - Part 1 (15 minutes)

### 🎯 Goal
Create the `Log.ts` file with the `LogLevel` enum and start building the `Logger` class.

### Step 3.1: Create the File

Create a new file: `Engine/Core/Log.ts`

---

### Step 3.2: Add LogLevel Enum

Add this to `Engine/Core/Log.ts`:

```typescript
/**
 * Log System - Professional Logging with Colors and Levels
 * 
 * Inspired by Godot's print_* functions (core/print_string.h)
 * and error macros (core/error_macros.h).
 * 
 * USAGE:
 *   Log.info("Application started");          // Engine log
 *   Log.clientInfo("Player spawned");         // Game log
 *   Log.error("Failed to load resource");     // Error log
 * 
 * GODOT EQUIVALENT:
 *   Log.info()     → print()
 *   Log.warn()     → push_warning()
 *   Log.error()    → push_error()
 *   Log.critical() → CRASH_NOW() / OS::alert()
 * 
 * @file Engine/Core/Log.ts
 */

/**
 * LogLevel - Severity levels from least to most severe
 * 
 * TRACE < DEBUG < INFO < WARN < ERROR < CRITICAL
 * 
 * Use these to control what gets logged:
 * - Development: Set to TRACE (see everything)
 * - Production: Set to WARN (only problems)
 */
export enum LogLevel {
  TRACE = 0,     // Extremely detailed (every frame, very noisy)
  DEBUG = 1,     // Debugging information (for developers)
  INFO = 2,      // General information (normal messages)
  WARN = 3,      // Warnings (potential problems)
  ERROR = 4,     // Errors (something failed)
  CRITICAL = 5,  // Critical errors (severe failures)
}

/**
 * Get human-readable name for log level
 */
function getLogLevelName(level: LogLevel): string {
  switch (level) {
    case LogLevel.TRACE: return 'TRACE';
    case LogLevel.DEBUG: return 'DEBUG';
    case LogLevel.INFO: return 'INFO';
    case LogLevel.WARN: return 'WARN';
    case LogLevel.ERROR: return 'ERROR';
    case LogLevel.CRITICAL: return 'CRITICAL';
    default: return 'UNKNOWN';
  }
}
```

**💡 What This Does:**

1. **`export enum LogLevel`** - Creates a type-safe set of constants
   - In JavaScript: `LogLevel.INFO` = 2
   - TypeScript ensures you only use valid levels
   
2. **Why numbers?** - So we can compare: `if (level >= LogLevel.WARN)`

3. **`getLogLevelName()`** - Converts number to string
   - `getLogLevelName(LogLevel.ERROR)` → `"ERROR"`

**✅ Verification:** File has no TypeScript errors

---

### Step 3.3: Add Logger Class (Part 1)

Add this below the previous code in `Engine/Core/Log.ts`:

```typescript
/**
 * Logger - A single logger instance
 * 
 * Each logger has:
 * - A name (e.g., "ENGINE" or "CLIENT")
 * - A minimum log level (filters messages)
 * 
 * GODOT EQUIVALENT:
 * Similar to Godot's error handler system (core/error_macros.cpp)
 * where you can add custom error handlers.
 */
export class Logger {
  private name: string;
  private minLevel: LogLevel;

  /**
   * Create a new logger
   * 
   * @param name - Logger name (shows in output: [ENGINE], [CLIENT], etc.)
   * @param minLevel - Minimum level to log (default: TRACE = show all)
   */
  constructor(name: string, minLevel: LogLevel = LogLevel.TRACE) {
    this.name = name;
    this.minLevel = minLevel;
  }

  /**
   * Set minimum log level
   * 
   * Messages below this level will be hidden.
   * 
   * Example:
   *   logger.setLevel(LogLevel.WARN);
   *   logger.debug("Hidden!");  // Won't show
   *   logger.warn("Shows!");    // Will show
   */
  public setLevel(level: LogLevel): void {
    this.minLevel = level;
  }

  /**
   * Get current minimum log level
   */
  public getLevel(): LogLevel {
    return this.minLevel;
  }
```

**💡 What This Does:**

| Part | Explanation |
|------|-------------|
| `private name: string` | The logger's name ("ENGINE" or "CLIENT") |
| `private minLevel: LogLevel` | Minimum level to show (filters logs) |
| `constructor(name, minLevel)` | Creates a logger with a name |
| `setLevel(level)` | Change what gets shown |
| `getLevel()` | Get current minimum level |

**Think of it like a filter:**
- If `minLevel = LogLevel.WARN`
- Then only WARN, ERROR, CRITICAL show
- TRACE, DEBUG, INFO are hidden

---

### Step 3.4: Add Logging Methods

Continue adding to the `Logger` class in `Engine/Core/Log.ts`:

```typescript
  /**
   * TRACE - Extremely detailed logging (every frame, very noisy)
   * 
   * Use for: Frame-by-frame debugging, loop iterations
   * 
   * GODOT EQUIVALENT: print_verbose()
   */
  public trace(...args: any[]): void {
    if (this.minLevel <= LogLevel.TRACE) {
      this.log(LogLevel.TRACE, 'color: #888888', ...args);
    }
  }

  /**
   * DEBUG - Debugging information
   * 
   * Use for: Variable values, state changes, logic flow
   * 
   * GODOT EQUIVALENT: print_debug()
   */
  public debug(...args: any[]): void {
    if (this.minLevel <= LogLevel.DEBUG) {
      this.log(LogLevel.DEBUG, 'color: #4ec9b0', ...args);
    }
  }

  /**
   * INFO - General information
   * 
   * Use for: Initialization messages, major events
   * 
   * GODOT EQUIVALENT: print()
   */
  public info(...args: any[]): void {
    if (this.minLevel <= LogLevel.INFO) {
      this.log(LogLevel.INFO, 'color: #d4d4d4', ...args);
    }
  }

  /**
   * WARN - Warnings (potential problems)
   * 
   * Use for: Deprecated features, performance issues, non-critical errors
   * 
   * GODOT EQUIVALENT: push_warning()
   */
  public warn(...args: any[]): void {
    if (this.minLevel <= LogLevel.WARN) {
      this.log(LogLevel.WARN, 'color: #dcdcaa; font-weight: bold', ...args);
    }
  }

  /**
   * ERROR - Errors (something failed)
   * 
   * Use for: Failed operations, invalid data, recoverable errors
   * 
   * GODOT EQUIVALENT: push_error() or ERR_PRINT()
   */
  public error(...args: any[]): void {
    if (this.minLevel <= LogLevel.ERROR) {
      this.log(LogLevel.ERROR, 'color: #f48771; font-weight: bold', ...args);
    }
  }

  /**
   * CRITICAL - Critical errors (severe failures)
   * 
   * Use for: Unrecoverable errors, missing critical resources
   * 
   * GODOT EQUIVALENT: CRASH_NOW() or OS::alert()
   */
  public critical(...args: any[]): void {
    if (this.minLevel <= LogLevel.CRITICAL) {
      this.log(
        LogLevel.CRITICAL,
        'color: white; background: #f44747; font-weight: bold; padding: 2px 4px',
        ...args
      );
    }
  }
```

**💡 What This Does:**

Each method:
1. **Checks level**: `if (this.minLevel <= LogLevel.X)` - Only log if level is high enough
2. **Calls `log()`**: Passes level, color, and arguments
3. **Uses `...args`**: Accepts any number of arguments (like `console.log`)

**Color Codes:**
- `#888888` = Gray (TRACE)
- `#4ec9b0` = Cyan (DEBUG)
- `#d4d4d4` = Light gray/white (INFO)
- `#dcdcaa` = Yellow (WARN)
- `#f48771` = Red (ERROR)
- `white on #f44747` = White on red background (CRITICAL)

---

### Step 3.5: Add Internal log() Method

Add this final method to complete the `Logger` class:

```typescript
  /**
   * Internal log method - formats and outputs the log message
   * 
   * This does the actual work:
   * 1. Gets current timestamp
   * 2. Formats the message
   * 3. Outputs to console with color
   * 
   * GODOT EQUIVALENT:
   * Similar to _err_print_error() in core/error_macros.cpp
   */
  private log(level: LogLevel, style: string, ...args: any[]): void {
    // Get timestamp (HH:MM:SS.mmm format)
    const now = new Date();
    const hours = now.getHours().toString().padStart(2, '0');
    const minutes = now.getMinutes().toString().padStart(2, '0');
    const seconds = now.getSeconds().toString().padStart(2, '0');
    const ms = now.getMilliseconds().toString().padStart(3, '0');
    const timestamp = `${hours}:${minutes}:${seconds}.${ms}`;

    // Get level name
    const levelName = getLogLevelName(level);

    // Format: [HH:MM:SS.mmm] [NAME] [LEVEL] message
    const prefix = `[${timestamp}] [${this.name}] [${levelName}]`;

    // Log with color styling
    console.log(`%c${prefix}`, style, ...args);
  }
}
```

**💡 What This Does:**

| Part | Explanation |
|------|-------------|
| `const now = new Date()` | Get current time |
| `hours.padStart(2, '0')` | Format: "9" → "09" |
| `timestamp` | Result: "12:34:56.789" |
| `levelName` | Result: "INFO", "ERROR", etc. |
| `prefix` | Result: "[12:34:56.789] [ENGINE] [INFO]" |
| `console.log('%c...')` | `%c` = apply CSS styles |

**Example output:**
```
[12:34:56.789] [ENGINE] [INFO] Application started
```

**✅ Verification:** `Logger` class has no TypeScript errors

---

## 📍 STEP 4: Create Log.ts - Part 2 (10 minutes)

### 🎯 Goal
Create the static `Log` class that provides easy-to-use logging methods.

### 📚 Mini-Lesson: Static Classes

**What we've built so far:**

```typescript
// You can create a Logger manually
const engineLogger = new Logger('ENGINE');
engineLogger.info('Hello!');

const clientLogger = new Logger('CLIENT');
clientLogger.info('Hello from game!');
```

**Problem:** That's tedious! We want:

```typescript
// Easy to use!
Log.info('Hello!');              // Engine log
Log.clientInfo('Hello from game!');  // Client log
```

**Solution:** A **static class** with pre-made loggers!

### Step 4.1: Add Log Static Class

Add this to the END of `Engine/Core/Log.ts`:

```typescript
/**
 * Log - Static logging class with pre-configured loggers
 * 
 * This is the main interface you'll use for logging.
 * It provides two loggers:
 * - Engine logger: for engine code
 * - Client logger: for game/application code
 * 
 * GODOT PATTERN:
 * In Godot, you call print() directly. This is similar, but with
 * separate loggers for engine vs. game code.
 * 
 * USAGE:
 *   Log.info("Engine starting");        // Engine log
 *   Log.clientInfo("Player spawned");   // Game log
 *   Log.error("Failed to load!");       // Engine error
 */
export class Log {
  // ========================================
  // PRE-CONFIGURED LOGGERS
  // ========================================
  
  /**
   * Engine logger - for engine/framework code
   * Shows as: [ENGINE] in logs
   */
  private static engineLogger = new Logger('ENGINE', LogLevel.TRACE);

  /**
   * Client logger - for game/application code
   * Shows as: [CLIENT] in logs
   */
  private static clientLogger = new Logger('CLIENT', LogLevel.TRACE);

  // ========================================
  // ENGINE LOGGING METHODS
  // (Use these in Engine/ code)
  // ========================================

  /**
   * Engine TRACE - extremely detailed engine logs
   */
  public static trace(...args: any[]): void {
    Log.engineLogger.trace(...args);
  }

  /**
   * Engine DEBUG - engine debugging information
   */
  public static debug(...args: any[]): void {
    Log.engineLogger.debug(...args);
  }

  /**
   * Engine INFO - general engine information
   * 
   * GODOT EQUIVALENT: print()
   */
  public static info(...args: any[]): void {
    Log.engineLogger.info(...args);
  }

  /**
   * Engine WARN - engine warnings
   * 
   * GODOT EQUIVALENT: push_warning()
   */
  public static warn(...args: any[]): void {
    Log.engineLogger.warn(...args);
  }

  /**
   * Engine ERROR - engine errors
   * 
   * GODOT EQUIVALENT: push_error() or ERR_PRINT()
   */
  public static error(...args: any[]): void {
    Log.engineLogger.error(...args);
  }

  /**
   * Engine CRITICAL - critical engine errors
   * 
   * GODOT EQUIVALENT: CRASH_NOW()
   */
  public static critical(...args: any[]): void {
    Log.engineLogger.critical(...args);
  }

  // ========================================
  // CLIENT LOGGING METHODS
  // (Use these in Sandbox/ game code)
  // ========================================

  /**
   * Client TRACE - extremely detailed game logs
   */
  public static clientTrace(...args: any[]): void {
    Log.clientLogger.trace(...args);
  }

  /**
   * Client DEBUG - game debugging information
   */
  public static clientDebug(...args: any[]): void {
    Log.clientLogger.debug(...args);
  }

  /**
   * Client INFO - general game information
   */
  public static clientInfo(...args: any[]): void {
    Log.clientLogger.info(...args);
  }

  /**
   * Client WARN - game warnings
   */
  public static clientWarn(...args: any[]): void {
    Log.clientLogger.warn(...args);
  }

  /**
   * Client ERROR - game errors
   */
  public static clientError(...args: any[]): void {
    Log.clientLogger.error(...args);
  }

  /**
   * Client CRITICAL - critical game errors
   */
  public static clientCritical(...args: any[]): void {
    Log.clientLogger.critical(...args);
  }

  // ========================================
  // LOGGER MANAGEMENT
  // ========================================

  /**
   * Set minimum log level for engine logger
   * 
   * Example:
   *   Log.setEngineLevel(LogLevel.WARN);  // Only show warnings/errors
   */
  public static setEngineLevel(level: LogLevel): void {
    Log.engineLogger.setLevel(level);
  }

  /**
   * Set minimum log level for client logger
   * 
   * Example:
   *   Log.setClientLevel(LogLevel.INFO);  // Hide trace/debug
   */
  public static setClientLevel(level: LogLevel): void {
    Log.clientLogger.setLevel(level);
  }

  /**
   * Get engine logger's current level
   */
  public static getEngineLevel(): LogLevel {
    return Log.engineLogger.getLevel();
  }

  /**
   * Get client logger's current level
   */
  public static getClientLevel(): LogLevel {
    return Log.clientLogger.getLevel();
  }

  /**
   * Create a custom logger for specific systems
   * 
   * Example:
   *   const physicsLogger = Log.createLogger('PHYSICS');
   *   physicsLogger.debug('Collision detected');
   * 
   * Output: [12:34:56.789] [PHYSICS] [DEBUG] Collision detected
   */
  public static createLogger(name: string, minLevel: LogLevel = LogLevel.TRACE): Logger {
    return new Logger(name, minLevel);
  }
}
```

**💡 What This Does:**

| Part | Explanation |
|------|-------------|
| `private static engineLogger` | Pre-made logger for engine code |
| `private static clientLogger` | Pre-made logger for game code |
| `public static trace()` | Calls engineLogger.trace() |
| `public static clientTrace()` | Calls clientLogger.trace() |
| `setEngineLevel()` | Control what engine logs show |
| `setClientLevel()` | Control what game logs show |
| `createLogger()` | Make custom loggers for specific systems |

**Why static?**
- Can call without `new`: `Log.info("Hello")`
- Single shared loggers across entire application
- Professional pattern used in industry

**✅ Verification:** 
- No TypeScript errors in `Log.ts`
- File exports `LogLevel`, `Logger`, and `Log`

---

## 📍 STEP 5: Test the Log System (10 minutes)

### 🎯 Goal
Test the logging system before integrating it into our engine.

### Step 5.1: Create Test File

Create a temporary test file: `log-test.ts` (in root folder)

```typescript
/**
 * Log System Test
 * 
 * This tests all log levels and features.
 * We'll delete this file after testing.
 */

import { Log, LogLevel } from './Engine/Core/Log';

console.log('='.repeat(60));
console.log('🧪 TESTING LOG SYSTEM');
console.log('='.repeat(60));
console.log('');

// ====================
// TEST 1: All Log Levels
// ====================
console.log('TEST 1: All Engine Log Levels');
console.log('-'.repeat(60));

Log.trace('This is a TRACE message (gray)');
Log.debug('This is a DEBUG message (cyan)');
Log.info('This is an INFO message (white)');
Log.warn('This is a WARN message (yellow/bold)');
Log.error('This is an ERROR message (red/bold)');
Log.critical('This is a CRITICAL message (white on red)');

console.log('');

// ====================
// TEST 2: Client Logs
// ====================
console.log('TEST 2: Client (Game) Log Levels');
console.log('-'.repeat(60));

Log.clientTrace('Client TRACE message');
Log.clientDebug('Client DEBUG message');
Log.clientInfo('Client INFO message');
Log.clientWarn('Client WARN message');
Log.clientError('Client ERROR message');
Log.clientCritical('Client CRITICAL message');

console.log('');

// ====================
// TEST 3: Multiple Arguments
// ====================
console.log('TEST 3: Multiple Arguments (like console.log)');
console.log('-'.repeat(60));

const playerName = 'Mario';
const playerScore = 1000;
const playerPosition = { x: 10, y: 5 };

Log.info('Player:', playerName, 'Score:', playerScore);
Log.debug('Player position:', playerPosition);
Log.info('Math works:', 2 + 2, '=', 4);

console.log('');

// ====================
// TEST 4: Log Level Filtering
// ====================
console.log('TEST 4: Log Level Filtering');
console.log('-'.repeat(60));
console.log('Setting engine logger to WARN (should hide trace/debug/info)');
console.log('');

Log.setEngineLevel(LogLevel.WARN);

Log.trace('You should NOT see this (hidden)');
Log.debug('You should NOT see this (hidden)');
Log.info('You should NOT see this (hidden)');
Log.warn('You SHOULD see this! ✅');
Log.error('You SHOULD see this! ✅');
Log.critical('You SHOULD see this! ✅');

console.log('');
console.log('Resetting to TRACE (show all)');
Log.setEngineLevel(LogLevel.TRACE);

console.log('');

// ====================
// TEST 5: Custom Logger
// ====================
console.log('TEST 5: Custom Logger');
console.log('-'.repeat(60));

const physicsLogger = Log.createLogger('PHYSICS');
const audioLogger = Log.createLogger('AUDIO');

physicsLogger.info('Collision detected between Player and Enemy');
physicsLogger.debug('Contact point:', { x: 15, y: 20 });
audioLogger.info('Playing sound: explosion.wav');
audioLogger.warn('Audio volume is very loud!');

console.log('');

// ====================
// TEST 6: Timestamps
// ====================
console.log('TEST 6: Timestamps (look for [HH:MM:SS.mmm])');
console.log('-'.repeat(60));

Log.info('Message 1 - check timestamp');
Log.info('Message 2 - timestamp should be slightly later');
Log.info('Message 3 - timestamp increases each time');

console.log('');
console.log('='.repeat(60));
console.log('✅ LOG SYSTEM TESTS COMPLETE!');
console.log('='.repeat(60));
```

---

### Step 5.2: Update index.html

Update `index.html` to load our test:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Log System Test</title>
  <style>
    body {
      margin: 0;
      padding: 20px;
      background: #1e1e1e;
      color: #d4d4d4;
      font-family: 'Consolas', monospace;
    }
    h1 {
      color: #4ec9b0;
    }
  </style>
</head>
<body>
  <h1>🧪 Log System Test</h1>
  <p>Open browser console (F12) to see test results!</p>
  <script type="module" src="/log-test.ts"></script>
</body>
</html>
```

---

### Step 5.3: Run the Test

```bash
npm run dev
```

Open browser to http://localhost:3000/ and **press F12** to open console.

---

### Step 5.4: Verify Results

**✅ Success Criteria:**

**TEST 1 - You should see:**
- Gray text: `[HH:MM:SS.mmm] [ENGINE] [TRACE] This is a TRACE message (gray)`
- Cyan text: `[HH:MM:SS.mmm] [ENGINE] [DEBUG] This is a DEBUG message (cyan)`
- White text: `[HH:MM:SS.mmm] [ENGINE] [INFO] This is an INFO message (white)`
- Yellow/bold: `[HH:MM:SS.mmm] [ENGINE] [WARN] This is a WARN message (yellow/bold)`
- Red/bold: `[HH:MM:SS.mmm] [ENGINE] [ERROR] This is an ERROR message (red/bold)`
- White on red: `[HH:MM:SS.mmm] [ENGINE] [CRITICAL] This is a CRITICAL message (white on red)`

**TEST 2 - You should see:**
- Same colors but with `[CLIENT]` instead of `[ENGINE]`

**TEST 3 - You should see:**
- `[ENGINE] [INFO] Player: Mario Score: 1000`
- `[ENGINE] [DEBUG] Player position: {x: 10, y: 5}`

**TEST 4 - You should see:**
- "You should NOT see this" messages are **hidden**
- "You SHOULD see this!" messages are **visible** (yellow and red)

**TEST 5 - You should see:**
- `[PHYSICS] [INFO] Collision detected...`
- `[AUDIO] [INFO] Playing sound...`

**TEST 6 - You should see:**
- All messages have timestamps like `[12:34:56.789]`
- Timestamps should increase (later messages have bigger timestamps)

**If ALL tests pass:** 🎉 Your logging system works perfectly!

---

### Step 5.5: Clean Up Test Files

Now delete the test files (we don't need them anymore):

```bash
# Delete these files:
log-test.ts
```

Revert `index.html` to use Sandbox/main.ts:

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
  <canvas id="canvas"></canvas>
  <script type="module" src="/Sandbox/main.ts"></script>
</body>
</html>
```

---

## 📍 STEP 6: Integrate into Application.ts (5 minutes)

### 🎯 Goal
Replace all `console.log` calls in `Application.ts` with our new logging system.

### Step 6.1: Import Log

Open `Engine/Core/Application.ts` and add this import at the TOP:

```typescript
import { Log } from './Log';
```

---

### Step 6.2: Replace console.log Calls

Find and replace these lines in `Engine/Core/Application.ts`:

**BEFORE:**
```typescript
console.log('⚙️ Application: Initializing...');
```

**AFTER:**
```typescript
Log.info('Application: Initializing...');
```

---

**BEFORE:**
```typescript
console.log('✅ Application: Initialized');
```

**AFTER:**
```typescript
Log.info('Application: Initialized');
```

---

**BEFORE:**
```typescript
console.log('🚀 Application: Starting...');
```

**AFTER:**
```typescript
Log.info('Application: Starting...');
```

---

**BEFORE:**
```typescript
console.log('✅ Application: Running');
```

**AFTER:**
```typescript
Log.info('Application: Running');
```

---

**BEFORE:**
```typescript
console.log('🛑 Application: Stopping...');
```

**AFTER:**
```typescript
Log.info('Application: Stopping...');
```

---

**BEFORE:**
```typescript
console.log(`📐 Application: Window resized to ${width}x${height}`);
```

**AFTER:**
```typescript
Log.info(`Application: Window resized to ${width}x${height}`);
```

---

**✅ Verification:** No `console.log` remains in `Application.ts`

---

## 📍 STEP 7: Integrate into SandboxApp.ts (5 minutes)

### 🎯 Goal
Replace all `console.log` calls in `SandboxApp.ts` with **client** logging.

### Step 7.1: Import Log

Open `Sandbox/SandboxApp.ts` and add this import at the TOP:

```typescript
import { Log } from '../Engine/Core/Log';
```

---

### Step 7.2: Replace console.log Calls

Find and replace these lines in `Sandbox/SandboxApp.ts`:

**BEFORE:**
```typescript
console.log('🎮 SandboxApp: Initializing...');
console.log(`📐 Canvas size: ${this.canvas.width} x ${this.canvas.height}`);
console.log('✅ SandboxApp: Ready!');
```

**AFTER:**
```typescript
Log.clientInfo('SandboxApp: Initializing...');
Log.clientInfo(`Canvas size: ${this.canvas.width} x ${this.canvas.height}`);
Log.clientInfo('SandboxApp: Ready!');
```

---

**BEFORE:**
```typescript
console.log(`Frame ${this.frameCount} | DeltaTime: ${deltaTime.toFixed(4)}s | FPS: ${this.currentFPS}`);
```

**AFTER:**
```typescript
Log.clientDebug(`Frame ${this.frameCount} | DeltaTime: ${deltaTime.toFixed(4)}s | FPS: ${this.currentFPS}`);
```

**💡 Why `clientDebug`?**
- This logs every second (60 frames) - that's a LOT of messages
- DEBUG level means we can hide it in production
- Helps debug frame timing issues

---

**BEFORE:**
```typescript
console.log(`🎮 SandboxApp: Window resized to ${width}x${height}`);
```

**AFTER:**
```typescript
Log.clientInfo(`SandboxApp: Window resized to ${width}x${height}`);
```

---

**✅ Verification:** No `console.log` remains in `SandboxApp.ts`

---

## 📍 STEP 8: Update main.ts (5 minutes)

### 🎯 Goal
Replace console.log calls in the entry point.

### Step 8.1: Import Log

Open `Sandbox/main.ts` and add this import at the TOP:

```typescript
import { Log } from '../Engine/Core/Log';
```

---

### Step 8.2: Replace console.log Calls

**BEFORE:**
```typescript
console.log('='.repeat(50));
console.log('🎮 WEB GAME ENGINE');
console.log('='.repeat(50));
console.log('');
console.log('Starting...');
console.log('');
```

**AFTER:**
```typescript
Log.clientInfo('='.repeat(50));
Log.clientInfo('🎮 WEB GAME ENGINE');
Log.clientInfo('='.repeat(50));
Log.clientInfo('');
Log.clientInfo('Starting...');
Log.clientInfo('');
```

---

**BEFORE:**
```typescript
console.log('');
console.log('✨ Engine is running!');
console.log('💡 Open browser console to see logs');
console.log('💡 Type "app.stop()" to stop the engine');
console.log('');
```

**AFTER:**
```typescript
Log.clientInfo('');
Log.clientInfo('✨ Engine is running!');
Log.clientInfo('💡 Open browser console to see logs');
Log.clientInfo('💡 Type "app.stop()" to stop the engine');
Log.clientInfo('');
```

---

**✅ Verification:** No `console.log` remains in `main.ts`

---

## 🧪 TESTING PHASE 2 - Does Everything Work?

### Test 1: Run Development Server

```bash
npm run dev
```

Open http://localhost:3000/

**✅ Success:** Server starts, page shows "Hello Engine!" at 60 FPS

---

### Test 2: Check Console Output

Press **F12** to open browser console.

**Expected Output:**

```
[12:34:56.123] [CLIENT] [INFO] ==================================================
[12:34:56.124] [CLIENT] [INFO] 🎮 WEB GAME ENGINE
[12:34:56.125] [CLIENT] [INFO] ==================================================
[12:34:56.126] [CLIENT] [INFO]
[12:34:56.127] [CLIENT] [INFO] Starting...
[12:34:56.128] [CLIENT] [INFO]
[12:34:56.129] [ENGINE] [INFO] Application: Initializing...
[12:34:56.130] [ENGINE] [INFO] Application: Initialized
[12:34:56.131] [ENGINE] [INFO] Application: Starting...
[12:34:56.132] [CLIENT] [INFO] SandboxApp: Initializing...
[12:34:56.133] [CLIENT] [INFO] Canvas size: 1920 x 1080
[12:34:56.134] [CLIENT] [INFO] SandboxApp: Ready!
[12:34:56.135] [ENGINE] [INFO] Application: Running
[12:34:56.136] [CLIENT] [INFO]
[12:34:56.137] [CLIENT] [INFO] ✨ Engine is running!
[12:34:56.138] [CLIENT] [INFO] 💡 Open browser console to see logs
[12:34:56.139] [CLIENT] [INFO] 💡 Type "app.stop()" to stop the engine
[12:34:56.140] [CLIENT] [INFO]
[12:34:57.145] [CLIENT] [DEBUG] Frame 60 | DeltaTime: 0.0167s | FPS: 60
[12:34:58.162] [CLIENT] [DEBUG] Frame 120 | DeltaTime: 0.0167s | FPS: 60
```

**✅ Success Criteria:**
- ✅ All logs have timestamps `[HH:MM:SS.mmm]`
- ✅ Engine logs show `[ENGINE]`
- ✅ Client logs show `[CLIENT]`
- ✅ INFO logs are white
- ✅ DEBUG logs are cyan
- ✅ Timestamps increase with each message

---

### Test 3: Test Log Levels

In browser console, type:

```javascript
Log.setClientLevel(LogLevel.INFO);
```

**Expected:**
- DEBUG logs (frame counter) stop appearing
- INFO logs still show

**Type:**
```javascript
Log.setClientLevel(LogLevel.DEBUG);
```

**Expected:**
- DEBUG logs (frame counter) reappear

**✅ Success:** Log level filtering works!

---

### Test 4: Test Error Logging

In browser console, type:

```javascript
Log.error("This is a test error!");
Log.warn("This is a test warning!");
Log.critical("This is CRITICAL!");
```

**Expected:**
- Error shows in red/bold with `[ENGINE] [ERROR]`
- Warning shows in yellow/bold with `[ENGINE] [WARN]`
- Critical shows white on red background with `[ENGINE] [CRITICAL]`

**✅ Success:** All log levels work correctly!

---

### Test 5: Resize Window

Resize your browser window.

**Expected Console Output:**
```
[12:35:00.456] [ENGINE] [INFO] Application: Window resized to 1280x720
[12:35:01.234] [CLIENT] [INFO] SandboxApp: Window resized to 1280x720
```

**✅ Success:** Both engine and client loggers work!

---

## 🐛 TROUBLESHOOTING PHASE 2

### Problem: No colored output

**Possible Causes:**
1. Browser doesn't support console styling
2. Console CSS is disabled

**Fix:**
- Try different browser (Chrome/Firefox/Edge all support it)
- Check browser console settings (some have "Enable custom formatters")

---

### Problem: "Cannot find module './Log'"

**Fix:**
1. Check `Log.ts` is in `Engine/Core/Log.ts`
2. Check import statement: `import { Log } from './Log';` (Application.ts)
3. Check import statement: `import { Log } from '../Engine/Core/Log';` (SandboxApp.ts)
4. Restart dev server

---

### Problem: TypeScript errors about LogLevel

**Example:**
```
Cannot find name 'LogLevel'
```

**Fix:**
Export LogLevel from Log.ts:
```typescript
export enum LogLevel { ... }
```

And import it where needed:
```typescript
import { Log, LogLevel } from '../Engine/Core/Log';
```

---

### Problem: Logs don't show timestamps

**Fix:**
Check the `log()` method in `Logger` class has the timestamp code:
```typescript
const now = new Date();
const hours = now.getHours().toString().padStart(2, '0');
// ... etc
```

---

## ✅ PHASE 2 COMPLETION CHECKLIST

### Files Created
- [ ] `Engine/Core/Log.ts` created with LogLevel, Logger, and Log classes
- [ ] Test file worked (then deleted)

### Files Modified
- [ ] `Engine/Core/Application.ts` - imports and uses Log
- [ ] `Sandbox/SandboxApp.ts` - imports and uses Log.client* methods
- [ ] `Sandbox/main.ts` - imports and uses Log.client* methods

### Functionality
- [ ] Console shows colored output (gray/cyan/white/yellow/red)
- [ ] All logs have timestamps `[HH:MM:SS.mmm]`
- [ ] Engine logs show `[ENGINE]`
- [ ] Client logs show `[CLIENT]`
- [ ] Log levels show correctly (TRACE/DEBUG/INFO/WARN/ERROR/CRITICAL)
- [ ] Can filter logs with `Log.setEngineLevel()`
- [ ] Can filter logs with `Log.setClientLevel()`
- [ ] Can create custom loggers with `Log.createLogger()`
- [ ] No TypeScript errors
- [ ] No console errors

### Understanding
- [ ] I understand log levels (TRACE → DEBUG → INFO → WARN → ERROR → CRITICAL)
- [ ] I understand why log levels matter (filtering in production)
- [ ] I understand static classes (call without `new`)
- [ ] I understand how Godot's print system relates
- [ ] I know when to use Engine vs Client loggers

---

## 🎉 PHASE 2 COMPLETE!

### 🏆 What You've Accomplished

**YOU BUILT:**
- ✅ Professional logging system with 6 severity levels
- ✅ Colored console output (easy to spot errors!)
- ✅ Timestamps on all messages
- ✅ Separate loggers for engine vs game code
- ✅ Configurable log level filtering
- ✅ Custom logger creation
- ✅ TypeScript type safety

**YOU LEARNED:**
- ✅ Enums (type-safe constants)
- ✅ Static classes and methods
- ✅ Console styling with CSS
- ✅ Industry-standard logging patterns
- ✅ How Godot's error system works
- ✅ Why logging is crucial for engine development

**WHAT YOU HAVE NOW:**
```
A professional game engine with:
- 60 FPS game loop (Phase 1)
- Professional logging system (Phase 2)
- Foundation for debugging complex systems
- Ready for more advanced features!
```

**Godot Pattern Implemented:**
✅ Just like Godot has `print()`, `print_warning()`, and `print_error()`, you now have `Log.info()`, `Log.warn()`, and `Log.error()`!

---

## 🎯 WHAT'S NEXT: PHASE 3

**Phase 3 Preview: Variant System & Property System**

In the next phase, you'll build:
- ✅ Variant class (can hold ANY type - like Godot's Variant)
- ✅ PropertyInfo (describes object properties)
- ✅ Type conversion and validation
- ✅ Foundation for inspector and serialization

**This is CRUCIAL for Godot-style engines!**

**Estimated Time:** 1-2 hours

**When You're Ready:**
Take a break! Grab a snack, stretch your legs. When you're ready for Phase 3, we'll dive into Godot's powerful property system!

---

## 💭 Reflection Questions

**Test Your Understanding:**

1. **What are the 6 log levels in order?**
   <details>
   <summary>Answer</summary>
   TRACE < DEBUG < INFO < WARN < ERROR < CRITICAL
   </details>

2. **When should you use Log.debug() vs Log.info()?**
   <details>
   <summary>Answer</summary>
   Log.debug() for detailed debugging info (can be hidden in production).
   Log.info() for general information that's always useful.
   </details>

3. **What's the difference between Log.info() and Log.clientInfo()?**
   <details>
   <summary>Answer</summary>
   Log.info() is for ENGINE code (shows [ENGINE]).
   Log.clientInfo() is for GAME/CLIENT code (shows [CLIENT]).
   </details>

4. **How do you hide debug logs in production?**
   <details>
   <summary>Answer</summary>
   ```typescript
   Log.setEngineLevel(LogLevel.WARN);  // Only warnings and above
   Log.setClientLevel(LogLevel.WARN);
   ```
   </details>

5. **What Godot functions does our Log system replicate?**
   <details>
   <summary>Answer</summary>
   - Log.info() → print()
   - Log.warn() → push_warning()
   - Log.error() → push_error() / ERR_PRINT()
   - Log.critical() → CRASH_NOW()
   </details>

---

## 📚 Additional Learning Resources

**Want to go deeper?**

- **Logging Best Practices:** https://12factor.net/logs
- **Console API:** https://developer.mozilla.org/en-US/docs/Web/API/Console
- **TypeScript Enums:** https://www.typescriptlang.org/docs/handbook/enums.html
- **TypeScript Static:** https://www.typescriptlang.org/docs/handbook/2/classes.html#static-members
- **Godot Error Macros:** https://docs.godotengine.org/en/stable/contributing/development/core_and_modules/error_handling_guidelines.html

---

## 🎮 Ready for Phase 3?

**Your Progress:**
- ✅ Phase 1 Complete: Application Core (60 FPS game loop)
- ✅ Phase 2 Complete: Logging System (professional debugging)
- 📅 Ready for Phase 3: Variant & Property System

**Next Steps:**
1. Take a break! 😊
2. Test your logging system (try different log levels)
3. When ready, start Phase 3

---

**Congratulations! You're building a real game engine! 🎉**

Every professional engine (Unity, Unreal, Godot) has a logging system like this. You've implemented a crucial foundation. Keep going! 💪

