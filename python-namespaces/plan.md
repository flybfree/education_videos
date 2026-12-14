# Python Namespaces & Scope — video plan

## Creative direction
A clear, dark, classroom-style explainer. Treat each namespace as a labeled “room” of name → object bindings; animate lookup as a search path, then show where assignment writes. Use high-contrast cards, deliberate motion, and a calm educational narration. Palette: near-black `#10131A`, blue `#58C4DD` for lookup, green `#83C167` for definitions, yellow `#FFD166` for the selected binding, coral `#FF6B6B` for common traps.

## Narrative arc and scene list
1. **Names live in namespaces** — Define namespace as a mapping from names to objects. Show two `count` labels in different rooms without conflict; distinguish a namespace (where a name is stored) from scope (where Python can resolve it).
2. **Function scope: LEGB** — Expand Local, Enclosing, Global, Built-ins. Trace `label` lookup from a function outward; nearest binding wins. Show a nested function closing over an enclosing variable.
3. **Assignment changes the lookup story** — Explain that assignment inside a function makes a name local unless declared `global` or `nonlocal`; demonstrate the `UnboundLocalError` pattern. Contrast `global` (module namespace) and `nonlocal` (nearest enclosing function namespace).
4. **Classes and methods** — Show class-body namespace and attributes. Clarify that a class namespace is not an enclosing lexical scope for method bodies: a method finds names via its local/enclosing-function/global/built-ins chain (an enclosing function can exist if the class is nested), while `self.value` and `Class.value` explicitly access attributes. Demonstrate an instance attribute shadowing a class attribute.
5. **Modules** — Show each imported module with its own global namespace. Explain `import settings` binds the module name in the importing module; `from settings import LIMIT` binds a separate local name there. Rebinding that imported name does not rebind the source module's name.
6. **Mental model recap** — Pair the two questions: “Where is the binding?” (namespace) and “Where can this code find it?” (scope). Recap LEGB, class-method nuance, module boundaries, and the `global`/`nonlocal` declarations.

## Voiceover script
### 1 — Namespaces
In Python, a namespace is a mapping from names to objects. Think of it as a room with labeled slots: the name `count` can point to one object in one room and a different object in another. A scope is the set of places where Python searches for a name. Namespaces are where bindings live; scope describes which bindings are reachable from a particular line of code.

### 2 — LEGB
When a function reads a name, Python searches in this order: Local, Enclosing, Global, and Built-ins — LEGB. Local means the current function. Enclosing means a surrounding function, as in a nested function. Global means the current module. Built-ins include names such as `len` and `print`. Python uses the first matching binding it finds. A nested function can therefore use a value from its enclosing function; this is a closure.

### 3 — Assignment
Assignment affects scope. If a function assigns to `status`, Python treats `status` as local throughout that function, unless told otherwise. So reading it before that assignment raises `UnboundLocalError`, even if a global `status` exists. Use `global status` to rebind the module-level name. Use `nonlocal status` to rebind the nearest enclosing function's name. These declarations change where assignment writes; they do not create new namespaces.

### 4 — Classes
A class body runs in a namespace that becomes the class's attributes. But that class namespace is not an enclosing scope for methods. If a method refers to `limit` without qualification, Python searches the method's local and any enclosing function scopes, then the module, then built-ins — not the class body. If a class is nested inside a function, its methods can still close over that function's locals. Use `self.limit` for an instance attribute or `ClassName.limit` for a class attribute. An instance value can shadow a class value without changing the class.

### 5 — Modules
Every module has its own global namespace. `import settings` binds the name `settings` in the importing module, and access like `settings.LIMIT` looks up the attribute on that module. `from settings import LIMIT` instead binds a name `LIMIT` in the current module. Rebinding `LIMIT` in `app.py` changes that module's binding, not `settings.LIMIT`. Modules are separate namespaces, not one shared global bucket.

### 6 — Recap
Keep two questions separate. Namespace: where is this name bound? Scope: where can this code find it? For functions, remember LEGB. For assignment, remember `global` and `nonlocal`. For classes, access attributes explicitly with `self` or the class name; methods do not search the class body. And for modules, qualify names or import them deliberately. That model explains most Python name-resolution surprises.

## Production
- Render with Manim Community at 1280×720 / 30 fps for a readable instructional video.
- Synthesize narration with Kokoro (`b_jarvis`) as six segment files, then attach audio to the matching scenes.
- Review rendered frames for clipping/legibility; verify MP4 streams, duration, full decode, and audio/video presence with `ffprobe` and `ffmpeg`.
