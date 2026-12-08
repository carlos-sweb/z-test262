# Z-Test262

Runner for the official [Test262](https://github.com/tc39/test262) TC39 suite against the [z-*](https://github.com/carlos-sweb) engine (via the `z-run` binary). Deliverable of roadmap item 16: the objective conformance metric and the divergence report that guides Stage D.

- `runner.py` — no dependencies: parses the YAML frontmatter via regex (negative/flags/features/includes), composes harness+test, one fresh `z-run` process per test under `timeout`, classifies PASS/FAIL/CRASH/TIMEOUT/SKIP (`noStrict` tests are skipped: the engine is always-strict by design), emits JSONL in parallel.
- `report.py` — aggregates the JSONL into `REPORT.md`: pass rate by area, root causes grouped by message shape, features in fails, crashes.
- `REPORT.md` — the current baseline with the divergence analysis.
- `compare.py` — checks identical, duplicate-free coverage and compares outcomes
  per test; accepts plain JSONL or gzip archives.
- `recheck.py` — reruns historical PASS losses and current crashes serially using
  the unchanged runner, with a longer timeout.
- `REGRESSIONS.md` — the measured outcome changes and individual rechecks.
- `runs/2026-10-14-zig017/` — compressed baseline/current/recheck records,
  binary and suite metadata, detailed comparison, and crash diagnostics.

The additional diagnostic helpers (`compare.py`, `recheck.py`,
`REGRESSIONS.md` and `runs/`) described here are preserved local artifacts,
not included in this report-only publication. The committed runner and
report generator remain `runner.py` and `report.py`.

The suite is cloned separately (`git clone --depth 1 https://github.com/tc39/test262 ~/test262`) and does NOT live in this repo.

Use the capped ReleaseFast recipe below for measurements comparable to the
historical baseline; a default Debug binary or an uncapped sweep changes results.

## Current measurement: z-interpreter@702848e (v0.4.30 + ES2025 RegExp Modifiers `z-regex v0.9.6`) / Zig 0.17.0

The **2026-12-07** ReleaseFast sweep uses **z-interpreter** (`702848e`, `v0.4.30`), **z-run** (`32b3871`, `v0.1.13`), and package cascade: **z-regex v0.9.6**, **z-lexer v0.1.5**, **z-string v0.4.6**, **z-parser v0.1.7**, **z-statements v0.2.8**, **z-functions v0.2.8**, **z-array v0.2.2**, **z-object v0.2.3**, **z-buffer v0.2.0**, **z-value v0.1.14**, **z-json v0.2.1**, **z-yaml v0.3.1**, **z-toml v0.3.1**, **z-voca v0.2.1**, **z-args v0.2.0**, and **z-temporal v0.2.9** (`913675a`).
Test262 checkout: `9e61c12835c5e4a3bdba93850427e6742c4f64c4`.
Scope: `test/language test/built-ins`, 4 workers, 5-second timeout and a
2 GiB per-process address-space cap. The runner is unchanged and has no
separately selectable UTF-16/WTF-8 modes.

| Result | Count |
|---|---:|
| PASS | 44,225 *(44,226 con recheck serial)* |
| FAIL | 1,413 |
| CRASH | 0 |
| TIMEOUT | 1 *(transitorio en `decodeURI/S15.1.3.1_A2.5_T1.js`; PASS serial en 3.65 s)* |
| SKIP | 1,742 |
| Total | 47,381 |
| Executed | 45,639 |

Pass rate: **96.90% of executed tests** (44,225 / 45,639 en sweep paralelo; **44,226 / 45,639 = 96.90%** con recheck serial de `decodeURI/S15.1.3.1_A2.5_T1.js`; **96.9%** in `REPORT.md`, up +70 FAIL→PASS from `550e832` / +230 PASS from `ed1d435` / +725 PASS from `31c7c43` / +2,185 PASS from `v0.4.19`, 0 real regressions). Key consolidation milestones across this progression:
- **Bytecode VM**: JSValue 16B execution loop (fib 1.02s vs tree-walker 6.3s).
- **Temporal 100.0% absolute**: 4,603 PASS / 0 FAIL in `test/built-ins/Temporal/` (4,611 / 4,611 including the 8 `Date.prototype.toTemporalInstant` tests; zero failures remaining).
- **Object & Array conformance**: E3/E4 conformance consolidated with zero generic array regressions.
- **18 E3/E4 gaps resolved**: TypedArray exotic numeric index traps, Object.assign string coercion, Object.defineProperty bag synchronization, Object.getOwnPropertySymbols Proxy invariants, Promise newTarget, and Proxy.setPrototypeOf.
- **Small battles batch 1**: NativeErrors prototype inheritance & properties (`EvalError`, `RangeError`, `ReferenceError`, `SyntaxError`, `TypeError`, `URIError`), `Number.isSafeInteger`, generic `Date.prototype.toJSON` per spec, and `BigInt.asIntN`/`asUintN` `ToIndex` (+60 net PASS).
- **Small battles batch 2**: `Date.prototype.set*` order & undefined handling (+30), `Error.prototype` own `name`/`message`/`constructor` properties (+4), `Reflect.setPrototypeOf` (+11) (+47 PASS vs v0.3.2).
- **Small battles batch 3**: String small battles — `String.prototype.isWellFormed` (+8), `toWellFormed` (+8), `indexOf`/`lastIndexOf` position & searchValue coercion (+24), RegExp validation & position in `startsWith`/`endsWith`/`includes` (+25), and `normalize` (+10) (+75 PASS vs v0.3.3). 1 structural residual documented in `z-interpreter/docs/reports/STRING_RESIDUAL.md`.
- **TypedArray intrinsic hierarchy + methods**: `%TypedArray%` intrinsic constructor, prototype & constructor inheritance chain, `from`/`of`, `@@species`, `@@toStringTag`, `thisArg`, `fromIndex`, `set` array-like, `toLocaleString`, `fill` coercion order, `sort` `-0`, `toReversed`/`toSorted`/`with`, and constructor overloads (+564 PASS; 26 deferred to Groups 4/5, documented in `z-interpreter/docs/reports/TYPEDARRAY_RESIDUAL.md`).
- **for-of IteratorClose fix (+21 PASS general engine) + TypedArray Groups 3+4 (+443 desde v0.3.5)**: Integer-Indexed Exotic Object 10.4.5 complete, `TypedArraySpeciesCreate`/`GetPrototypeFromConstructor`/subclassing (plus `ArrayBuffer`/`DataView`/`SharedArrayBuffer` subclassing), and ES2015 7.4.11 `IteratorClose` on `return`/`break` in `for-of` loops.
- **Bytecode VM gaps — bitwise operators, typeof/void, ++/-- superinstructions (+12 opcodes, 3 turns, 0 regressions).** Closure captures deferred to ScopeAnalyzer redesign (`BYTECODE_VM_RESIDUAL.md`).
- **Bytecode VM — sequence expressions, exponentiation (zmath.pow spec-compliant), do-while (+15 opcodes total across 4 turns, 0 regressions).**
- **v0.3.12: Unificación de Error/NativeError/AggregateError en ZObject con [[ErrorData]] + Error.isError (+75 PASS)**.
- **v0.3.14 / v0.3.15: Soporte real de Detached ArrayBuffer en `z-buffer` (`v0.1.2`) + `$262.detachArrayBuffer` + guardas mid-call (+210 PASS, 0 CRASH, 0 regresiones PASS->FAIL)**.
- **v0.3.16–v0.3.20: Bloques 1–4 de E3/E4 — `Array.prototype` array-like genérico, descriptores/bags en builtins, `delete`/`for-in` en `Array`/`arguments`, `ArraySpeciesCreate` + `@@isConcatSpreadable`, `Reflect.preventExtensions`/`isExtensible`, invariantes de `Proxy`, `hoistDeclarations` + `liveElem` descriptors, Annex B `Object.prototype` accessors, `Object.groupBy` y `Object.fromEntries` (+856 PASS desde v0.3.15, 37,153 PASS / 81.4%, 0 CRASH)**.
- **v0.4.x–v0.4.16 (Fases 1–3 Test262, 40,499 PASS / 88.74%, 0 CRASH)**: Fase 1 (Parser/Runtime/Builtins), Fase 2 (`Array.prototype[Symbol.iterator]` en destructuring, `GetMethod`/`AsyncFromSyncIterator` estricto, `yield*` sync/async: 40,335 PASS / 88.38%), Fase 3 (`DataView.prototype.{getFloat16,setFloat16}` + detached, `Uint8Array` Base64/Hex, `TypedArray` exotic `[[Set]]`/`[[DefineOwnProperty]]`/`[[Delete]]` + `Reflect.set` `Receiver`: +164 PASS, 0 regresiones, `Temporal` 4,587/4,611).
- **v0.4.17 (Fase 4 Test262, 40,863 PASS / 89.54%, `TIMEOUT=1`, 0 CRASH)**: `SuppressedError`, `DisposableStack`, `AsyncDisposableStack`, `Symbol.{dispose,asyncDispose}` en iteradores, `Iterator.{concat,zip,zipKeyed}`, `%ArrayIteratorPrototype%` en Array/TypedArray, y cierre de 12/13 `TIMEOUT` en `Map`/`WeakMap`/`Set`/`WeakSet` y `Array.prototype.{splice,with}` (+364 PASS, 0 regresiones, `Temporal` 4,587/4,611).
- **v0.4.18 (Fase 5 Test262, 41,226 PASS / 90.33%, `TIMEOUT=0`, 0 CRASH)**: `Promise.{allKeyed,allSettledKeyed}`, `AsyncGeneratorQueue` FIFO (`TIMEOUT` 1→0), huecos reales en `new Array(len)` y elisiones `[,]`, `liveElem` con prototipos, `Array.prototype.{indexOf,lastIndexOf}` e índices de `Array` en `hasProperty`/`Object.keys`, literales `0x`/`0b`/`0o` en `toNumber`, `Function.prototype.{toString,apply,bind,Symbol.hasInstance}` y `OrdinaryHasInstance` (+363 PASS, 0 regresiones, `Temporal` 4,587/4,611).
- **v0.4.19 (Fase 6 Test262, 42,041 PASS / 92.12%, `TIMEOUT=0`, 0 CRASH)**: `JSON.{parse,stringify,rawJSON,isRawJSON}` (reviver/context-source/replacer/space/toJSON), `toLocaleString` y `toNumber` estricto; `Proxy` `[[Construct]]`/traps/callable; `Promise` genérico (`catch`/`finally`/combinadores), `Array.fromAsync`, `Map.groupBy`, `Set` `GetSetRecord`; `Error.prototype.stack`, `for..of` TypedArray/TDZ y compound-assignment; `CopyDataProperties` (`{ ...rest }` y object spread) y `%ThrowTypeError%` (`Function.prototype.{caller,arguments}` / `arguments.callee`); class field `eval` early `SyntaxError`, `#private` léxico en clases anidadas, `DefineField` `CreateDataPropertyOrThrow`, `fn-name`, `%GeneratorPrototype%`/`%AsyncGeneratorPrototype%`, `WeakMap.prototype.getOrInsert*`, `ArrayBuffer.isView` y `Array.prototype[Symbol.unscopables]` (+815 PASS, 0 regresiones, `Temporal` 4,587/4,611).
- **Parser Capa 1 + `z-interpreter@cda23db` (42,211 PASS / 92.49%, `TIMEOUT=0`, 0 CRASH)**: `z-parser v0.1.1` (`CoverInitializedName` `{ x = def }` y claves `BigInt`), `z-statements v0.2.1` (claves numéricas/string en `ObjectPattern`, ASI en `export default class/function`, LHS miembro/paréntesis en `for-in`/`for-of`), `z-functions v0.2.1` (contexto `async`/`yield` en computed property names y claves `BigInt` en clases) y dispatch de `bindForIteration` a `destructuringAssignTarget` (+170 PASS, 0 regresiones, `Temporal` 4,587/4,611).
- **Parser Capa 2 + `z-interpreter@47da5d9` (42,383 PASS / 92.87%, `TIMEOUT=0`, 0 CRASH)**: `z-parser v0.1.2` (`new.target` + *tagged templates* con escapes inválidos y `raw` normalizado), `z-statements v0.2.2` (claves computadas `[expr]: pat` en `ObjectPattern`), `z-functions v0.2.2` (`new_target_allowed` en scopes de función/clase) y runtime en `z-interpreter` (`new.target` en `Environment`/constructores/arrows/`eval`, `GetTemplateObject` cacheado/congelado y `setArrayProperty` en arrays congelados) (+172 PASS vs `cda23db` / +342 vs `v0.4.19`, 0 regresiones, `Temporal` 4,587/4,611).
- **Fase 7 + `z-interpreter@c4d5ca5` (42,602 PASS / 93.35%, `TIMEOUT=0`, 0 CRASH)**: `Function.prototype.toString` (Proxy callable, métodos/getters/setters/computed/privados, `Function`/`GeneratorFunction`/`AsyncFunction`/`AsyncGeneratorFunction`), `call`/`apply` strict vs sloppy (`this` boxing / `globalThis`), `ArrayBuffer.prototype.{transfer,transferToFixedLength}` + `slice` detached, `Object.prototype.{toString,valueOf,isPrototypeOf,hasOwnProperty,propertyIsEnumerable}` + inmutabilidad de `Object.prototype` y prototipos intrínsecos `async`/generadores (+219 PASS vs `47da5d9` / +561 vs `v0.4.19`, 0 regresiones, `Temporal` 4,587/4,611).
- **Fase 8 + fix JIT OSR (`z-interpreter@f684bf7`, 42,820 PASS / 93.82%, `TIMEOUT=0`, 0 CRASH)**: `eval` indirecto, `Array.prototype`, `%*IteratorPrototype%` (`Array`/`Map`/`Set`/`String`), `OOM→RangeError`, clases/`super`/`extends null`/TDZ de `this` derivado, `String.prototype` (`replaceAll`/`Symbol.iterator`/`localeCompare`/`toString`/`valueOf`), `TypedArray.prototype` (detached/species/`copyWithin`/`join`/`slice`/`subarray`), `for-in` (TDZ, shadowing no-enumerable, eliminación, completion value), `expressions/object` (`__proto__`, Proxy Symbol spread/rest, métodos generadores `.prototype`) y fix SIGSEGV en Baseline JIT OSR `.get_elem`/`.set_elem` (+218 PASS vs `c4d5ca5` / +779 vs `v0.4.19`, 0 regresiones, `Temporal` 4,587/4,611).
- **JIT Fases J2.5–J3 + Spec Quickwins 1–3 + Temporal 100.0% (`z-interpreter@c7bb14b`, 42,975 PASS / 94.16%, `TIMEOUT=0`, 0 CRASH)**: Fase J2.5 (fast-paths `i32` para índices/bitwise y hoisting de arrays invariantes en OSR), Fase J3.1 (`OsrPropIC` inline para valores heap con retain/release y `.load_global` inline vía `JitGlobalSlot`), Fase J3.2 (8 intrínsecos `Math.*` en OSR con elisión en preheader), Fase J3.3 (inlining OSR de funciones/métodos hoja `ops.len <= 16`), Spec Quickwins 1–3 (`NamedEvaluation` en `&&=`/`||=`/`??=`, `delete super`/`null`, single-eval `++`/`--`, `var_env` separado con default params, `UpdateEmpty` en sentencias/bucles, adopción de subclases `Promise`/`Date`, `Promise.prototype.then` species y métodos privados de instancia) y cierre de Temporal (`4,610/4,611`, `100.0%` en `REPORT.md`) (+155 PASS vs `f684bf7` / +934 vs `v0.4.19`, 0 regresiones).
- **Operación 27 (`z-interpreter@1813ebe`, 43,021 PASS / 94.26%, `TIMEOUT=0`, 0 CRASH)**: Cierre de **4,611 / 4,611 (100% absoluto)** en Temporal (`Duration.prototype.total` `relativeTo` date limits), **100.0%** en `GeneratorPrototype` (`61/61`), `asi` (`102/102`), `literals` (`520/520`), `identifier-resolution` (`9/9`) y `line-terminators` (`41/41`), más `Promise.prototype.finally` (`725/726` = 99.9%), `Iterator` (`513/514` = 99.8%), `Number` (`339/340` = 99.7%), `Set` (`381/382` = 99.7%), `Map` (`202/203` = 99.5%), `AggregateError` (`24/25`), `SuppressedError` (`21/22`) y `NativeErrors` (`88/94`) (+46 PASS vs `c7bb14b`, 0 regresiones).
- **Fase A Micro-Lotes 1 (`z-interpreter@fce0fd6`, 43,111 PASS / 94.46% [94.5% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: Cierre de **100.0%** en `AsyncGeneratorPrototype` (`48/48`), `arguments-object` (`206/206`), `computed-property-names` (`48/48`) y `function-code` (`108/108`), y cierre de **100% de los casos no-`createRealm`** en `Date` (`591/594` = 99.5%), `JSON` (`163/165` = 98.8%), `BigInt` (`76/77` = 98.7%), `Reflect` (`151/153` = 98.7%), `AsyncFunction` (`17/18` = 94.4%), `GeneratorFunction` (`21/23` = 91.3%), `AsyncGeneratorFunction` (`21/23` = 91.3%) y `Error` (`88/93` = 94.6%), además de `comments` (`51/52` = 98.1%), `subclass/GeneratorFunction` y `types/reference` (+90 PASS vs `1813ebe`, 0 regresiones).
- **Fase A Micro-Lote 2 (`z-interpreter@82965b1`, 43,128 PASS / 94.50%, `TIMEOUT=0`, 0 CRASH)**: `String` (`1,216/1,220` = **99.7%**, +8 PASS: `ToString` en `Array`/`arguments` vía `ToPrimitive`, `new String(Symbol)` `TypeError`, `String.fromCharCode(0n)` `TypeError`, `localeCompare` equivalencia canónica NFC y subclases `RegExp` en `replaceAll`), `Symbol.prototype[Symbol.toPrimitive]` (+6 PASS en `Symbol`, subiendo a `77/96` = 80.2%), `proto_refs` en `.regex` (+2 PASS en `RegExp/named-groups` y +1 en `statements/class/subclass`), y fast-paths en stack para `decodeURI`, concatenación de strings cortos y acceso indexado a strings en la Bytecode VM (+17 PASS vs `fce0fd6` / +107 PASS en Fase A, 0 regresiones).
- **Fase A Micro-Lote 3 (`z-interpreter@8f01750`, 43,172 PASS / 94.59% [94.6% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: `$262.evalScript` y `GlobalDeclarationInstantiation` (`language/global-code` sube de 64.9% a **97.3% [36/37]**, +12 PASS), `language/eval-code` directo e indirecto (sube de 90.6% a **99.2% [126/127, 100% de los casos no-`createRealm`]**, +11 PASS), sincronización completa del modelo de propiedades de `globalThis` (`Object.defineProperty`, `getOwnPropertyDescriptor`, `propertyIsEnumerable`, `Object.keys`, `CreateGlobalVarBinding` y `CreateGlobalFunctionBinding` con `configurable: true` en `eval` no estricto), `typeof (ident)` con paréntesis, validación de `return`/`break`/`continue` de nivel superior y palabras reservadas de modo estricto en `eval` (+12 PASS en `language/statements`, +7 PASS en `language/expressions`, +2 PASS en `built-ins/Object`; **+44 PASS** vs `82965b1` / **+151 PASS** acumulados en Fase A, 0 regresiones).
- **Fase A Micro-Lote 4 (`z-interpreter@1ac8b74`, 43,187 PASS / 94.63% [94.6% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: `Function` y `Function.prototype` (`built-ins/Function` sube de 92.9% a **96.2% [405/421]**, +14 PASS + 1 PASS en `language/expressions/property-accessors`: `Function.prototype` como objeto función intrínseco callable con `typeof === "function"`, `[[Class]] === "Function"`, `length: 0`, `name: ""` y orden de propiedades `["length", "name", ...]`, `delete fn.length` / `delete fn.name` en lecturas de propiedades, rechazo temprano de `with` estricto y `AllPrivateIdentifiersValid` en `new Function(...)`, y verificación de Proxy revocado en `GetFunctionRealm` durante `[[Construct]]`; **+15 PASS** vs `8f01750` / **+166 PASS** acumulados en Fase A, 0 regresiones).
- **Fase A Micro-Lote 5 (`z-interpreter@f15376e`, 43,229 PASS / 94.72% [94.7% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: `Object` y `Object.prototype` (`built-ins/Object` sube de 98.6% a **99.9% [3,395/3,400, 100% de los casos no-`createRealm`/no-`resizable-arraybuffer`]**, +42 PASS: subclases de `Object` con `NewTarget !== Object`, propiedades propias de `RegExp` y cadena de prototipos en `for..in`, asignación en `Array` hacia setters heredados de `Array.prototype`, `Object.keys` sobre arrays híbridos denso+disperso y propiedades nombradas, enumeración viva `EnumerableOwnProperties` en `Object.{keys,values,entries}`, orden canónico tras `defineProperty` en `Function` y `RegExp`, `IteratorClose` en `Object.fromEntries`, `getOwnPropertyDescriptor`/`getOwnPropertyNames` sobre strings primitivos, `Object.setPrototypeOf` sobre primitivos y propagación de excepción abrupta en `__proto__`, y `SetIntegrityLevel`/`TestIntegrityLevel` en `Object.{freeze,seal,isFrozen,isSealed}` + `getOwnPropertyDescriptors`; **+42 PASS** vs `1ac8b74` / **+208 PASS** acumulados en Fase A, 0 regresiones).
- **Fase A Micro-Lote 6 (`z-interpreter@9690236`, 43,285 PASS / 94.84% [94.8% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: Propuesta TC39 `ImmutableArrayBuffer` (`ArrayBuffer.prototype.{immutable,transferToImmutable,sliceToImmutable}`, cierre de **100.0% [70/70]** en `built-ins/Uint8Array` [+2 PASS], `built-ins/ArrayBuffer` sube de 69.7% a **80.5% [178/221]** [+24 PASS], `built-ins/DataView` sube de 91.6% a **93.6% [525/561]** [+11 PASS], `built-ins/Atomics` sube de 54.3% a **56.6% [219/387]** [+9 PASS], `built-ins/TypedArray` sube a **86.0% [1,237/1,438]** [+8 PASS] y `built-ins/TypedArrayConstructors` sube a **94.9% [685/722]** [+2 PASS]; **+56 PASS** vs `f15376e` / **+264 PASS** acumulados en Fase A, 0 regresiones).
- **Fase A Micro-Lotes 7–10 (`z-interpreter@2a817d4`, 43,396 PASS / 95.09% [95.1% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: Cierre de **100.0% [153/153]** en `built-ins/Reflect` (+2 PASS), `built-ins/Array` sube de 95.2% a **96.6% [2,940/3,045]** (+41 PASS: `Array.from`/`Array.of` con `IsConstructor` y `CreateDataPropertyOrThrow`, `Array.prototype` como instancia real de `Array`, `pop`/`shift`/`unshift` con prototipos indexados y `length` de solo lectura, `flat`/`flatMap` `FlattenIntoArray`, `toSpliced` `2^53-1`, `sort` con `undefined`/sparse/getters, `toString` fallback a `Object.prototype.toString`, `ArraySpeciesCreate` con `constructor` primitivo/Proxy), `built-ins/Proxy` sube de 81.3% a **87.0% [261/300]** (+17 PASS: `hasOwnProperty` `GetOwnProperty`, `in` sobre cadena de prototipos, `[[Set]]`/`[[DefineOwnProperty]]` por trap, `apply`/`construct` y `GetFunctionRealm` sobre Proxy revocado), `built-ins/RegExp` sube de 94.7% a **95.5% [1,793/1,878]** (+14 PASS: `RegExp(pattern, flags)` `IsRegExp` + `pattern.constructor === RegExp`, `Symbol.match` `Boolean(flags.includes("g"))` y `Symbol.replace` con grupos con nombre y reemplazo funcional), `built-ins/TypedArrayConstructors` sube de 94.9% a **95.8% [692/722]** (+7 PASS), `built-ins/ArrayBuffer` sube de 80.5% a **82.8% [183/221]** (+5 PASS), `built-ins/SharedArrayBuffer` sube de 72.1% a **76.9% [80/104]** (+5 PASS), `built-ins/DataView` sube de 93.6% a **94.3% [529/561]** (+4 PASS), `built-ins/TypedArray` sube a **86.2% [1,239/1,438]** (+2 PASS), `language/expressions` sube a **93.6% [9,836/10,514]** (+9 PASS) y `language/statements` sube a **97.8% [8,668/8,865]** (+5 PASS: `C.prototype` no-writable, `classHeritageEnv`, `super` con prototipo `null`, comparación relacional de strings en unidades de código UTF-16 y TDZ léxico en encabezado `for`); **+111 PASS** vs `9690236` / **+375 PASS** acumulados en Fase A, superando la barrera del **95.0%+** con 0 regresiones.
- **Fase A Micro-Lotes 11–13 (`z-interpreter@b34a9dd`, 43,463 PASS / 95.23% [95.2% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: Cierre de **100.0% [52/52]** en `language/comments` (+1 PASS: hashbang `#!` antes de `"use strict"`) y **100.0% [37/37]** en `language/global-code` (+1 PASS: error temprano de nombres privados fuera de clase a nivel de programa/módulo), `built-ins/Array` sube de 96.6% a **96.9% [2,950/3,045]** (+10 PASS: `arguments.length` propio en `every`/`some`/`forEach`/`reduce`/`indexOf`/`lastIndexOf` y lectura VM, `Reflect.set(arr, "length", v)` vía `arraySetLengthDesc`, `Array.prototype.sort` con tamaño excesivo `RangeError` eliminando el último `TIMEOUT` del motor, `Array.isArray` sobre Proxy revocado en llamadas directas), `built-ins/String` sube de 99.7% a **99.8% [1,217/1,220]** (+1 PASS: `String.prototype.split` con `limit` coercionado antes de `ToString(separator)`), `built-ins/Symbol` sube de 80.2% a **81.2% [78/96]** (+1 PASS: `Symbol.prototype[Symbol.toPrimitive]` redefinido a `null`/`undefined` cae a `OrdinaryToPrimitive`), `built-ins/Proxy` sube de 87.0% a **87.3% [262/300]** (+1 PASS), `language/statements` sube de 97.8% a **98.1% [8,696/8,865]** (+28 PASS: `ClassElementEvaluation` con claves computadas estáticas/no-estáticas intercaladas en orden de código fuente, `PrivateElementFind` en jerarquías con `Proxy` o prototipos mutados, `Contains` error temprano de `eval` con `super`/`arguments` en inicializadores de campos de clase, `NamedEvaluation` de clases anónimas con `static name`, `yield*` y `for-of` `IteratorClose` preservando excepciones de `.return()` y validando `IsObject`), y `language/expressions` sube de 93.6% a **93.8% [9,860/10,514]** (+24 PASS: `optional-chaining` preservando `this` y `super.method?.()`, `ToObject(base)` antes de `ToPropertyKey(key)` en `base[key]` tanto en AST como en Bytecode VM, `==`/`!=` con `Symbol` y `BigInt`, `super` evaluando `GetThisBinding()` antes de la clave de propiedad, y `typeof` sobre Proxy revocado); **+67 PASS** vs `2a817d4` / **+442 PASS** acumulados en Fase A, con **0 CRASH**, **0 TIMEOUT** y **0 regresiones**.
- **Fase A Micro-Lote 14 (`z-interpreter@14f3c8f`, 43,492 PASS / 95.30% [95.3% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: `language/expressions` sube de 93.8% a **93.9% [9,874/10,514]** (+14 PASS: comparación exacta IEEE-754 `BigInt` vs `Number` en valores extremos `==`/`!=`/`<`/`<=`/`>`/`>=`, comparación relacional/igualdad `BigInt` vs `String` vía `StringToBigInt` con strings no convertibles, y `(±1) ** (±Infinity) === NaN`), `language/statements` sube de 98.1% a **98.2% [8,708/8,865]** (+12 PASS: ECMA-262 14.7.4.3 `CreatePerIterationEnvironment` para bucles `for (let ...)` con closures/`eval`, `Symbol` constructable para `class extends Symbol` / `new` `TypeError`, `super.prop` en constructores de clases base con `[[HomeObject]] = C.prototype`, y rechazo `TypeError` al añadir campos/métodos privados sobre objetos no extensibles), `built-ins/Symbol` sube de 81.2% a **82.3% [79/96]** (+1 PASS), `built-ins/ArrayBuffer` sube de 82.8% a **83.3% [184/221]** (+1 PASS: formateo ECMA `NaN`/`Infinity`/`-Infinity` en concatenación de strings de la Bytecode VM), y `built-ins/Array` sube a **96.9% [2,951/3,045]** (+1 PASS: limpiar `construct_target` antes de ejecutar el `executor` en `new Promise`); **+29 PASS** vs `b34a9dd` / **+471 PASS** acumulados en Fase A, con **0 CRASH**, **0 TIMEOUT** y **0 regresiones**.
- **Fase A Micro-Lote 15 — Techo absoluto en `z-interpreter` (`z-interpreter@31c7c43`, 43,501 PASS / 95.32% [95.3% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: Cierre de los últimos 9 tests alcanzables dentro de `z-interpreter` (`9/9`, dejando el 100% de los 2,138 FAILs restantes fuera de `z-interpreter` o excluidos por diseño): `built-ins/Atomics` sube de 56.6% a **57.6% [223/387]** (+4 PASS: `Atomics.store` devolviendo `ToIntegerOrInfinity`/`ToBigInt` sin truncar y `requireIntegerTypedArray` validando `buffer.isDetached()` → `TypeError` antes de coercion de `index`/`count`), y `language/statements` sube de 98.2% a **98.3% [8,713/8,865]** (+5 PASS: `Await(expr)` en `return expr;` explícito dentro de `async function*`, `PromiseResolve` leyendo `operand.constructor` en `awaitValue`, `AsyncGeneratorUnwrapYieldResumption` en `yield*` `.return()`, y `AsyncFromSyncIteratorContinuation` con ticks exactos y lookup de `value.constructor` en `for-await-of`); **+9 PASS** vs `14f3c8f` / **+480 PASS** acumulados en Fase A, con **0 CRASH**, **0 TIMEOUT** y **0 regresiones**.
- **Fase B1 — Resizable ArrayBuffer & Growable SharedArrayBuffer (`z-buffer v0.2.0`, `z-value v0.1.9`, `z-json v0.1.9`, `z-yaml`/`z-toml v0.2.8`, `z-interpreter@635a5c7`, 43,887 PASS / 96.16% [96.2% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: Cierre de **386/386 (100.0%)** de los tests RAB/GSAB alcanzables (solo 1 test dependiente de `Atomics.waitAsync` permanece fuera): cierre de **100.0% absoluto [1,438/1,438]** en `built-ins/TypedArray` (+199 PASS), **100.0% [3,399/3,400]** en `built-ins/Object` (+4 PASS: `[[PreventExtensions]]` en RAB TypedArrays y `defineProperty` con crecimiento), **100.0% absoluto [18/18]** en `language/destructuring` (+1 PASS), **99.6% [559/561]** en `built-ins/DataView` (+30 PASS: 100% de casos no-`createRealm`), **99.5% [3,029/3,045]** en `built-ins/Array` (+78 PASS: `Array.prototype.*` sobre RAB TypedArrays con resize en callbacks), **99.5% [220/221]** en `built-ins/ArrayBuffer` (+36 PASS: 100% de casos no-`createRealm`, `{ maxByteLength }`, `resize()`, `transfer()` preservando resizability y `sliceToImmutable`), **99.0% [103/104]** en `built-ins/SharedArrayBuffer` (+23 PASS: 100% de casos no-`createRealm`, `grow()`, `growable`, `maxByteLength`), `built-ins/TypedArrayConstructors` sube a **96.7% [698/722]** (+6 PASS), `built-ins/Atomics` sube a **58.7% [227/387]** (+4 PASS), `language/statements` sube a **98.3% [8,717/8,865]** (+4 PASS en `for-of`), y `built-ins/Function` sube a **96.4% [406/421]** (+1 PASS en `apply`); **+386 PASS** vs `31c7c43`, superando el **96.1%+** con **0 CRASH**, **0 TIMEOUT** y **0 regresiones**.
- **Fase B2 — Explicit Resource Management `using` / `await using` (`z-statements v0.2.3`, `z-functions v0.2.3`, `z-interpreter@ed1d435`, 43,996 PASS / 96.40% [96.4% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: Cierre de **109/109 (100.0%)** de los tests `using`/`await using`/`for-of` alcanzables sin regresiones en ninguno de los 59 tests negativos de sintaxis: `language/statements` sube de 98.3% a **99.6% [8,826/8,865]** (`await-using` +63, `using` +43, `for-of` +3) con gramática contextual `[no LineTerminator here]`, `for (using of = ...)` vs `for (using of of ...)`, `for (await using of of ...)`, `await` en `static {}` vs arrows anidados, stack `Environment.disposables` trazado por GC, `AddDisposableResource`/`DisposeResources` LIFO con `SuppressedError`, fallback `Symbol.asyncDispose` → `Symbol.dispose`, tick `.dummy` para `await using _ = null/undefined`, TDZ, inmutabilidad, `NamedEvaluation`, `!c.empty` en `eval` (`cptn-value`), `for` c-style y `for-of`/`for-await-of` por iteración; **+109 PASS** vs `635a5c7` (**+495 PASS** acumulados en Fase B), con **0 CRASH**, **0 TIMEOUT** y **0 regresiones**.
- **Fase B3 — `Atomics.waitAsync` + `WaiterList` FIFO + `$262.agent` multihilo (`z-interpreter@550e832`, 44,156 PASS / 96.75% [96.8% en REPORT.md], `TIMEOUT=0`, 0 CRASH)**: Cierre de **100.0% absoluto [387/387]** en `built-ins/Atomics` (+160/160 PASS, 0 FAIL, 0 TIMEOUT, 0 cascada de repos externos): `AgentCluster` con `FutexMutex`/`FutexCond` (`INT_MAX` en `FUTEX_WAKE`) y `WaiterList` FIFO thread-safe por bloque de memoria + byte offset, todas las operaciones `Atomics.*` actualizadas a atómicos reales `.seq_cst` (`@atomicRmw`/`@cmpxchgStrong`/`@atomicLoad`/`@atomicStore`) con validación de límites viva, `Atomics.waitAsync` (aridad 4, resolución síncrona `{ async: false, value }` y asíncrona `{ async: true, value: Promise }` con event loop futex-despertable), `Atomics.wait` / `Atomics.notify` entre hilos OS reales, aislamiento `threadlocal` en cachés de VM/entorno/Temporal, compartición de `SharedArrayBuffer` sin doble liberación vía `noop_free_allocator` + `broadcast_sabs` enraizados en GC + `shutdownAndJoin()` antes del teardown, y API host completa `$262.agent.{start,broadcast,receiveBroadcast,report,getReport,sleep,leaving,monotonicNow}`; **+160 PASS** vs `ed1d435` (**+655 PASS** acumulados en Fase B), con **0 CRASH**, **0 TIMEOUT** y **0 regresiones**.
- **Fase B4 — ES2025 RegExp Modifiers `(?ims-ims:...)` (`z-regex v0.9.6`, `z-interpreter@702848e` `v0.4.30`, `z-run v0.1.13`, 44,225 PASS [44,226 con recheck serial] / 96.90% [96.9% en REPORT.md], 0 CRASH)**: Cierre de **70/70 (100.0% absoluto)** en `built-ins/RegExp/regexp-modifiers/` (+70 FAIL→PASS, `built-ins/RegExp` sube de 95.5% a **99.2% [1,863/1,878]**, quedando solo 3 FAIL del motor y 12 `cross-realm`): lexer/parser/lowering `modifier_scope` con bitmasks `i`/`m`/`s` add/remove, aserciones per-scope `word_boundary_ci`/`not_word_boundary_ci` en Tier 0 (DFA + PikeVM fallback en patrones `/u` mixtos + OnePass), opcodes `WORD_BOUNDARY_CI`/`NOT_WORD_BOUNDARY_CI` en Tier 2 y JIT nativo (`U+017F`/`U+212A` bajo `/u`+`i`), y propagación limpia en toda la cascada de dependencias (`z-lexer v0.1.5` → `z-voca v0.2.1` → `z-run v0.1.13`); **0 regresiones reales** (1 `TIMEOUT` transitorio por contención de CPU en `decodeURI/S15.1.3.1_A2.5_T1.js`, verificado `PASS` serial en `3.65 s`).

Compared with the October v0.2.0 sweep, zero real PASS regressions reproduced.
The lookbehind test `test/built-ins/RegExp/named-groups/lookbehind.js` remains a known gap: z-regex v0.9.6 does not support backward lookbehind with captures under `u` (`/(?<=(?<a>\w){3})f/u`).

Input: `/tmp/sweep-702848e.jsonl`.
Regenerate the committed report with:

```sh
python3 report.py /tmp/sweep-702848e.jsonl > REPORT.md
```

## Historical measurement: z-interpreter v0.1.0 / Zig 0.17.0

The 2026-10-14 ReleaseFast sweep covered the same **47,381 unique test paths** as
the September baseline: **29,856 PASS / 45,639 executed (65.42%)**, 15,766 FAIL,
6 CRASH, 11 TIMEOUT, and 1,742 SKIP. This is a **historical compatibility metric**,
not a percentage of all ECMA-262 requirements.

The net increase of 241 PASS hides **414 reproducible PASS losses**: 409 FAIL
and 5 CRASH. All losses were repeated individually with a 60-second timeout;
none recovered to PASS. See the local `REGRESSIONS.md`. The sixth sweep
crash was previously a FAIL and returned FAIL in the serial ReleaseFast recheck;
Debug still crashes on that case. The old executable was unavailable for a
same-day A/B, so these outcomes identify regressions against the stored results
without assigning their introduction to a particular compiler or source commit.

## Reproducible historical sweep

Use an isolated binary prefix and a **2 GiB per-process address-space limit**.
Claude's earlier sessions recorded machine-wide OOMs when this limit was omitted;
a smaller limit also changes legitimate sparse-array results.

```sh
cd ~/z-run
zig build install -Doptimize=ReleaseFast --prefix /tmp/zrun-conformance
printf '%s\n' '#!/bin/bash' 'ulimit -v 2097152' \
  'exec /tmp/zrun-conformance/bin/z-run "$@"' > /tmp/zrun-capped.sh
chmod +x /tmp/zrun-capped.sh

cd ~/z-test262
python3 runner.py --suite ~/test262 --zrun /tmp/zrun-capped.sh \
  --jobs 8 --timeout 5 --out results_NEW.jsonl test/language test/built-ins
python3 recheck.py runs/2026-10-14-zig017/results.jsonl.gz results_NEW.jsonl \
  --suite ~/test262 --zrun /tmp/zrun-capped.sh --timeout 60 --out rechecks_NEW.jsonl
python3 compare.py runs/2026-10-14-zig017/results.jsonl.gz results_NEW.jsonl \
  --rechecks rechecks_NEW.jsonl --json comparison_NEW.json > REGRESSIONS_NEW.md
python3 report.py results_NEW.jsonl > REPORT_NEW.md
```

Never use bare `test` for a historical sweep: that adds Intl, staging, Annex B,
and harness folders not present in the baseline. Record the suite commit, binary
SHA-256, build mode, timeout, process cap, worker count, and selected directories.
Do not overwrite a previous raw sweep. A rise in total PASS does not establish
absence of regressions; compare individual paths and rerun losses in isolation.

Reproduce the stored comparison without running the engine:

```sh
python3 compare.py runs/2026-10-14-zig017/baseline.jsonl.gz \
  runs/2026-10-14-zig017/results.jsonl.gz \
  --rechecks runs/2026-10-14-zig017/rechecks.jsonl.gz
python3 -m unittest test_compare.py
```

`compare.py --fail-on-regression` returns exit 1 for reproduced or unresolved
PASS losses; malformed/incomparable input returns exit 2.

## Harness limitations

The original runner is deliberately unchanged for this comparison. A conforming
host must implement the [Test262 interpretation rules](https://github.com/tc39/test262/blob/9e61c12835c5e4a3bdba93850427e6742c4f64c4/INTERPRETING.md).
This historical runner has important limitations:

- `z-run file.js` executes all composed tests as modules, including tests that
  require global Script semantics. Temporary files also break relative module
  fixture resolution.
- The always-strict engine skips `noStrict` and does not run both strict and
  non-strict scenarios for unflagged tests.
- Any ordinary nonzero exit passes a negative test; expected error type and phase
  are not verified. **4,592 of this sweep's PASS records are negative tests** and
  therefore require separate validation before claiming conformance.
- Metadata parsing is not complete YAML parsing; the full `$262` host API
  (realms, buffer detachment, agents) is not implemented.
- Async completion uses output markers and does not validate every exit/failure
  combination required by Test262.

Correcting the harness must establish a new, separately versioned baseline;
mixing changed harness semantics into this comparison would hide their effect.
The engine/dependency gaps and the host/measurement gaps are distinct work items.
