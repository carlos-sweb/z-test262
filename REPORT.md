# Test262 — z-* engine divergence report

Total: 47381 tests | ran: 45639 | **PASS: 43463 (95.2% of those ran)** | FAIL: 2176 | CRASH: 0 | TIMEOUT: 0 | SKIP (by design): 1742


## Pass rate by area

| area | pass | fail | crash | timeout | skip | % pass |
|---|---|---|---|---|---|---|
| test/built-ins/AbstractModuleSource | 0 | 8 | 0 | 0 | 0 | 0.0% |
| test/built-ins/AggregateError | 24 | 1 | 0 | 0 | 0 | 96.0% |
| test/built-ins/Array | 2950 | 95 | 0 | 0 | 36 | 96.9% |
| test/built-ins/ArrayBuffer | 183 | 38 | 0 | 0 | 0 | 82.8% |
| test/built-ins/ArrayIteratorPrototype | 19 | 0 | 0 | 0 | 8 | 100.0% |
| test/built-ins/AsyncDisposableStack | 103 | 1 | 0 | 0 | 0 | 99.0% |
| test/built-ins/AsyncFromSyncIteratorPrototype | 38 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncFunction | 17 | 1 | 0 | 0 | 0 | 94.4% |
| test/built-ins/AsyncGeneratorFunction | 21 | 2 | 0 | 0 | 0 | 91.3% |
| test/built-ins/AsyncGeneratorPrototype | 48 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncIteratorPrototype | 13 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Atomics | 219 | 168 | 0 | 0 | 2 | 56.6% |
| test/built-ins/BigInt | 76 | 1 | 0 | 0 | 0 | 98.7% |
| test/built-ins/Boolean | 50 | 1 | 0 | 0 | 0 | 98.0% |
| test/built-ins/DataView | 529 | 32 | 0 | 0 | 0 | 94.3% |
| test/built-ins/Date | 591 | 3 | 0 | 0 | 0 | 99.5% |
| test/built-ins/DisposableStack | 92 | 1 | 0 | 0 | 0 | 98.9% |
| test/built-ins/Error | 88 | 5 | 0 | 0 | 0 | 94.6% |
| test/built-ins/FinalizationRegistry | 46 | 1 | 0 | 0 | 0 | 97.9% |
| test/built-ins/Function | 405 | 16 | 0 | 0 | 88 | 96.2% |
| test/built-ins/GeneratorFunction | 21 | 2 | 0 | 0 | 0 | 91.3% |
| test/built-ins/GeneratorPrototype | 61 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Infinity | 4 | 0 | 0 | 0 | 2 | 100.0% |
| test/built-ins/Iterator | 513 | 1 | 0 | 0 | 0 | 99.8% |
| test/built-ins/JSON | 163 | 2 | 0 | 0 | 0 | 98.8% |
| test/built-ins/Map | 202 | 1 | 0 | 0 | 1 | 99.5% |
| test/built-ins/MapIteratorPrototype | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Math | 327 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/NaN | 4 | 0 | 0 | 0 | 2 | 100.0% |
| test/built-ins/NativeErrors | 88 | 6 | 0 | 0 | 0 | 93.6% |
| test/built-ins/Number | 339 | 1 | 0 | 0 | 0 | 99.7% |
| test/built-ins/Object | 3395 | 5 | 0 | 0 | 11 | 99.9% |
| test/built-ins/Promise | 725 | 1 | 0 | 0 | 3 | 99.9% |
| test/built-ins/Proxy | 262 | 38 | 0 | 0 | 11 | 87.3% |
| test/built-ins/Reflect | 153 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/RegExp | 1793 | 85 | 0 | 0 | 1 | 95.5% |
| test/built-ins/RegExpStringIteratorPrototype | 17 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Set | 381 | 1 | 0 | 0 | 1 | 99.7% |
| test/built-ins/SetIteratorPrototype | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/ShadowRealm | 0 | 64 | 0 | 0 | 0 | 0.0% |
| test/built-ins/SharedArrayBuffer | 80 | 24 | 0 | 0 | 0 | 76.9% |
| test/built-ins/String | 1217 | 3 | 0 | 0 | 3 | 99.8% |
| test/built-ins/StringIteratorPrototype | 7 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/SuppressedError | 21 | 1 | 0 | 0 | 0 | 95.5% |
| test/built-ins/Symbol | 78 | 18 | 0 | 0 | 2 | 81.2% |
| test/built-ins/Temporal | 4603 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/ThrowTypeError | 13 | 1 | 0 | 0 | 0 | 92.9% |
| test/built-ins/TypedArray | 1239 | 199 | 0 | 0 | 8 | 86.2% |
| test/built-ins/TypedArrayConstructors | 692 | 30 | 0 | 0 | 16 | 95.8% |
| test/built-ins/Uint8Array | 70 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/WeakMap | 140 | 1 | 0 | 0 | 0 | 99.3% |
| test/built-ins/WeakRef | 28 | 1 | 0 | 0 | 0 | 96.6% |
| test/built-ins/WeakSet | 84 | 1 | 0 | 0 | 0 | 98.8% |
| test/built-ins/decodeURI | 55 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/decodeURIComponent | 56 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/encodeURI | 31 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/encodeURIComponent | 31 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/eval | 10 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/global | 29 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/isFinite | 15 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/isNaN | 15 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/parseFloat | 54 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/parseInt | 55 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/undefined | 5 | 0 | 0 | 0 | 3 | 100.0% |
| test/language/arguments-object | 206 | 0 | 0 | 0 | 57 | 100.0% |
| test/language/asi | 102 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/block-scope | 145 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/comments | 52 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/computed-property-names | 48 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/destructuring | 17 | 1 | 0 | 0 | 1 | 94.4% |
| test/language/directive-prologue | 5 | 0 | 0 | 0 | 57 | 100.0% |
| test/language/eval-code | 126 | 1 | 0 | 0 | 220 | 99.2% |
| test/language/export | 3 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/expressions | 9860 | 654 | 0 | 0 | 588 | 93.8% |
| test/language/function-code | 108 | 0 | 0 | 0 | 109 | 100.0% |
| test/language/future-reserved-words | 48 | 0 | 0 | 0 | 7 | 100.0% |
| test/language/global-code | 37 | 0 | 0 | 0 | 5 | 100.0% |
| test/language/identifier-resolution | 9 | 0 | 0 | 0 | 5 | 100.0% |
| test/language/identifiers | 264 | 4 | 0 | 0 | 0 | 98.5% |
| test/language/import | 13 | 115 | 0 | 0 | 0 | 10.2% |
| test/language/keywords | 25 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/line-terminators | 41 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/literals | 520 | 0 | 0 | 0 | 14 | 100.0% |
| test/language/module-code | 229 | 370 | 0 | 0 | 0 | 38.2% |
| test/language/punctuators | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/reserved-words | 27 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/rest-parameters | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/source-text | 1 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/statementList | 80 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/statements | 8696 | 169 | 0 | 0 | 472 | 98.1% |
| test/language/types | 102 | 2 | 0 | 0 | 9 | 98.1% |
| test/language/white-space | 67 | 0 | 0 | 0 | 0 | 100.0% |

## Top FAIL causes (normalized message)

- **467x** `async incomplete: SyntaxError: UnexpectedToken`
  - e.g.: `test/language/expressions/class/cpn-class-expr-accessors-computed-property-name-from-await-expression.js`
- **322x** `SyntaxError: UnexpectedToken`
  - e.g.: `test/language/expressions/dynamic-import/always-create-new-promise.js`
- **172x** `Uncaught TypeError: createRealm is not a function`
  - e.g.: `test/language/eval-code/indirect/realm.js`
- **142x** `SyntaxError: MissingSemicolon`
  - e.g.: `test/language/import/import-attributes/json-extensibility-array.js`
- **109x** `Uncaught TypeError: resize is not a function`
  - e.g.: `test/language/destructuring/binding/typedarray-backed-by-resizable-buffer.js`
- **79x** `Uncaught TypeError: undefined is not a function`
  - e.g.: `test/language/expressions/class/private-getter-brand-check-multiple-evaluations-of-class-realm-function-ctor.js`
- **76x** `Uncaught { message: implements ArrayBuffer.prototype.resize Expected SameValue(«"undefined"», «"function"») to`
  - e.g.: `test/built-ins/DataView/prototype/getFloat16/resizable-buffer.js`
- **67x** `Uncaught { message: Expected SameValue(«"undefined"», «"function"») to be true }`
  - e.g.: `test/built-ins/AbstractModuleSource/length.js`
- **59x** `Uncaught TypeError: Cannot read properties of undefined (reading '…')`
  - e.g.: `test/built-ins/Atomics/notify/count-defaults-to-infinity-missing.js`
- **57x** `Uncaught ReferenceError: ShadowRealm is not defined`
  - e.g.: `test/built-ins/ShadowRealm/extensibility.js`
- **54x** `async incomplete: SyntaxError: MissingSemicolon`
  - e.g.: `test/language/import/import-attributes/json-idempotency.js`
- **53x** `async incomplete: Uncaught TypeError: Cannot read properties of undefined (reading '…')`
  - e.g.: `test/built-ins/Atomics/waitAsync/null-for-timeout-agent.js`
- **32x** `Uncaught { message: The value of `typeof Atomics.waitAsync` is "function" Expected SameValue(«"undefined"», «"`
  - e.g.: `test/built-ins/Atomics/waitAsync/not-an-object-throws.js`
- **22x** `Engine error: StackOverflow`
  - e.g.: `test/language/expressions/tco-pos.js`
- **16x** `SyntaxError: UnexpectedCharacter`
  - e.g.: `test/language/expressions/class/decorator/syntax/class-valid/decorator-member-expr-private-identifier.js`
- **16x** `Uncaught ReferenceError: await is not defined`
  - e.g.: `test/language/module-code/top-level-await/syntax/block-await-expr-template-literal.js`
- **12x** `async incomplete: Uncaught { message: The value of `typeof Atomics.waitAsync` is "function" Expected SameValue`
  - e.g.: `test/built-ins/Atomics/waitAsync/object-for-timeout.js`
- **11x** `Uncaught { message: Expected SameValue(«N», «N») to be true }`
  - e.g.: `test/language/statements/let/syntax/let-closure-inside-condition.js`
- **10x** `Uncaught { message: Expected a RangeError but got a TypeError }`
  - e.g.: `test/built-ins/ArrayBuffer/prototype/resize/new-length-excessive.js`
- **8x** `Uncaught RangeError: Maximum call stack size exceeded`
  - e.g.: `test/language/expressions/tagged-template/tco-call.js`
- **8x** `Uncaught { message: Expected SameValue(«[object Object]», «undefined») to be true }`
  - e.g.: `test/language/module-code/eval-this.js`
- **6x** `Uncaught { message: Expected a RangeError to be thrown but no exception was thrown at all }`
  - e.g.: `test/built-ins/ArrayBuffer/options-maxbytelength-diminuitive.js`
- **6x** `Uncaught TypeError: Cannot convert undefined or null to object`
  - e.g.: `test/built-ins/ArrayBuffer/prototype/resize/length.js`
- **6x** `Uncaught RangeError: Offset is outside the bounds of the buffer (Testing with FloatNArray and makePassthrough.`
  - e.g.: `test/built-ins/TypedArray/prototype/filter/speciesctor-destination-resizable.js`
- **6x** `Uncaught RangeError: Offset is outside the bounds of the buffer (Testing with BigIntNArray and makePassthrough`
  - e.g.: `test/built-ins/TypedArray/prototype/filter/BigInt/speciesctor-destination-resizable.js`
- **5x** `Uncaught { message: Expected a TypeError to be thrown but no exception was thrown at all }`
  - e.g.: `test/language/statements/class/elements/private-class-field-on-nonextensible-objects.js`
- **4x** `Uncaught { message: The result of (NxfffffffffffffNfffffffffffffffffffffffffffffffffffffffffffffffffffffffffff`
  - e.g.: `test/language/expressions/does-not-equals/bigint-and-number-extremes.js`
- **4x** `Uncaught { message: Expected true but got false }`
  - e.g.: `test/built-ins/ArrayBuffer/prototype/resize/coerced-new-length-detach.js`
- **4x** `Uncaught { message: dest.resizable Expected SameValue(«false», «true») to be true }`
  - e.g.: `test/built-ins/ArrayBuffer/prototype/transfer/from-resizable-to-larger.js`
- **4x** `async incomplete: Uncaught ReferenceError: ShadowRealm is not defined`
  - e.g.: `test/built-ins/ShadowRealm/prototype/importValue/import-value.js`

## Top features present in FAILs

- 604x dynamic-import
- 387x resizable-arraybuffer
- 300x TypedArray
- 258x top-level-await
- 175x cross-realm
- 173x SharedArrayBuffer
- 168x Atomics
- 154x import-defer
- 132x BigInt
- 119x explicit-resource-management
- 107x arrow-function
- 101x Atomics.waitAsync
- 98x source-phase-imports
- 90x Symbol
- 87x Reflect
- 81x import-attributes
- 72x ArrayBuffer
- 70x regexp-modifiers
- 65x async-iteration
- 64x ShadowRealm
- 63x class
- 51x async-functions
- 42x Proxy
- 41x source-phase-imports-module-source
- 31x tail-call-optimization
