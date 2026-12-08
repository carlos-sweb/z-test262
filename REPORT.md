# Test262 — z-* engine divergence report

Total: 47381 tests | ran: 45639 | **PASS: 45059 (98.7% of those ran)** | FAIL: 580 | CRASH: 0 | TIMEOUT: 0 | SKIP (by design): 1742


## Pass rate by area

| area | pass | fail | crash | timeout | skip | % pass |
|---|---|---|---|---|---|---|
| test/built-ins/AbstractModuleSource | 0 | 8 | 0 | 0 | 0 | 0.0% |
| test/built-ins/AggregateError | 25 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Array | 3045 | 0 | 0 | 0 | 36 | 100.0% |
| test/built-ins/ArrayBuffer | 221 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/ArrayIteratorPrototype | 19 | 0 | 0 | 0 | 8 | 100.0% |
| test/built-ins/AsyncDisposableStack | 104 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncFromSyncIteratorPrototype | 38 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncFunction | 18 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncGeneratorFunction | 23 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncGeneratorPrototype | 48 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncIteratorPrototype | 13 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Atomics | 387 | 0 | 0 | 0 | 2 | 100.0% |
| test/built-ins/BigInt | 77 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Boolean | 51 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/DataView | 561 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Date | 594 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/DisposableStack | 93 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Error | 93 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/FinalizationRegistry | 47 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Function | 421 | 0 | 0 | 0 | 88 | 100.0% |
| test/built-ins/GeneratorFunction | 23 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/GeneratorPrototype | 61 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Infinity | 4 | 0 | 0 | 0 | 2 | 100.0% |
| test/built-ins/Iterator | 514 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/JSON | 165 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Map | 203 | 0 | 0 | 0 | 1 | 100.0% |
| test/built-ins/MapIteratorPrototype | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Math | 327 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/NaN | 4 | 0 | 0 | 0 | 2 | 100.0% |
| test/built-ins/NativeErrors | 94 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Number | 340 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Object | 3400 | 0 | 0 | 0 | 11 | 100.0% |
| test/built-ins/Promise | 726 | 0 | 0 | 0 | 3 | 100.0% |
| test/built-ins/Proxy | 300 | 0 | 0 | 0 | 11 | 100.0% |
| test/built-ins/Reflect | 153 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/RegExp | 1875 | 3 | 0 | 0 | 1 | 99.8% |
| test/built-ins/RegExpStringIteratorPrototype | 17 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Set | 382 | 0 | 0 | 0 | 1 | 100.0% |
| test/built-ins/SetIteratorPrototype | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/ShadowRealm | 64 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/SharedArrayBuffer | 104 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/String | 1220 | 0 | 0 | 0 | 3 | 100.0% |
| test/built-ins/StringIteratorPrototype | 7 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/SuppressedError | 22 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Symbol | 96 | 0 | 0 | 0 | 2 | 100.0% |
| test/built-ins/Temporal | 4603 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/ThrowTypeError | 14 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/TypedArray | 1438 | 0 | 0 | 0 | 8 | 100.0% |
| test/built-ins/TypedArrayConstructors | 722 | 0 | 0 | 0 | 16 | 100.0% |
| test/built-ins/Uint8Array | 70 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/WeakMap | 141 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/WeakRef | 29 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/WeakSet | 85 | 0 | 0 | 0 | 0 | 100.0% |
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
| test/language/destructuring | 18 | 0 | 0 | 0 | 1 | 100.0% |
| test/language/directive-prologue | 5 | 0 | 0 | 0 | 57 | 100.0% |
| test/language/eval-code | 127 | 0 | 0 | 0 | 220 | 100.0% |
| test/language/export | 3 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/expressions | 10341 | 173 | 0 | 0 | 588 | 98.4% |
| test/language/function-code | 108 | 0 | 0 | 0 | 109 | 100.0% |
| test/language/future-reserved-words | 48 | 0 | 0 | 0 | 7 | 100.0% |
| test/language/global-code | 37 | 0 | 0 | 0 | 5 | 100.0% |
| test/language/identifier-resolution | 9 | 0 | 0 | 0 | 5 | 100.0% |
| test/language/identifiers | 264 | 4 | 0 | 0 | 0 | 98.5% |
| test/language/import | 16 | 112 | 0 | 0 | 0 | 12.5% |
| test/language/keywords | 25 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/line-terminators | 41 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/literals | 520 | 0 | 0 | 0 | 14 | 100.0% |
| test/language/module-code | 356 | 243 | 0 | 0 | 0 | 59.4% |
| test/language/punctuators | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/reserved-words | 27 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/rest-parameters | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/source-text | 1 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/statementList | 80 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/statements | 8828 | 37 | 0 | 0 | 472 | 99.6% |
| test/language/types | 104 | 0 | 0 | 0 | 9 | 100.0% |
| test/language/white-space | 67 | 0 | 0 | 0 | 0 | 100.0% |

## Top FAIL causes (normalized message)

- **192x** `SyntaxError: UnexpectedToken`
  - e.g.: `test/language/expressions/dynamic-import/syntax/valid/nested-arrow-assignment-expression-import-defer-empty-str-is-valid-assign-expr.js`
- **108x** `SyntaxError: MissingSemicolon`
  - e.g.: `test/language/import/import-attributes/json-extensibility-array.js`
- **83x** `async incomplete: SyntaxError: UnexpectedToken`
  - e.g.: `test/language/expressions/class/cpn-class-expr-accessors-computed-property-name-from-await-expression.js`
- **80x** `Uncaught SyntaxError: The requested module '…' does not provide an export named '…'`
  - e.g.: `test/language/import/import-defer/deferred-namespace-object/exotic-object-behavior.js`
- **26x** `async incomplete: SyntaxError: MissingSemicolon`
  - e.g.: `test/language/import/import-attributes/json-idempotency.js`
- **22x** `Engine error: StackOverflow`
  - e.g.: `test/language/expressions/tco-pos.js`
- **16x** `SyntaxError: UnexpectedCharacter`
  - e.g.: `test/language/expressions/class/decorator/syntax/class-valid/decorator-member-expr-private-identifier.js`
- **16x** `Uncaught ReferenceError: await is not defined`
  - e.g.: `test/language/module-code/top-level-await/syntax/block-await-expr-template-literal.js`
- **8x** `Uncaught RangeError: Maximum call stack size exceeded`
  - e.g.: `test/language/expressions/tagged-template/tco-call.js`
- **8x** `Uncaught { message: Expected SameValue(«"undefined"», «"function"») to be true }`
  - e.g.: `test/built-ins/AbstractModuleSource/length.js`
- **4x** `async incomplete: `
  - e.g.: `test/language/module-code/top-level-await/dynamic-import-of-waiting-module.js`
- **2x** `SyntaxError: InvalidUnicodeEscape`
  - e.g.: `test/language/identifiers/part-unicode-15.1.0-class-escaped.js`
- **1x** `SyntaxError: UnterminatedRegex`
  - e.g.: `test/language/expressions/division/S11.5.2_A3_T1.5.js`
- **1x** `async incomplete: TestN:AsyncTestFailure:TestNError: TestNError: Expected SameValue(«"MissingSemicolon"», «"as`
  - e.g.: `test/language/expressions/dynamic-import/import-fulfilled-member-of-errored-cycle.js`
- **1x** `SyntaxError: InvalidExponentiationOperand`
  - e.g.: `test/language/expressions/exponentiation/exp-operator-precedence-update-expression-semantics.js`
- **1x** `Uncaught { message: Expected SameValue(«null», «null») to be false }`
  - e.g.: `test/language/expressions/in/private-field-rhs-non-object.js`
- **1x** `async incomplete: TestN:AsyncTestFailure:SyntaxError: The requested module '…' does not provide an export name`
  - e.g.: `test/language/import/import-defer/errors/module-throws/defer-import-after-evaluation.js`
- **1x** `async incomplete: Uncaught SyntaxError: The requested module '…' does not provide an export named '…'`
  - e.g.: `test/language/import/import-defer/errors/module-throws/third-party-evaluation-after-defer-import.js`
- **1x** `async incomplete: Uncaught SyntaxError: Identifier '…' has already been declared`
  - e.g.: `test/language/import/import-defer/evaluation-top-level-await/flattening-order/main.js`
- **1x** `async incomplete: TestN:AsyncTestFailure:TestNError: TestNError: ./import-source-binding-name-N_FIXTURE.js: Pr`
  - e.g.: `test/language/module-code/source-phase-import/import-source.js`
- **1x** `async incomplete: Uncaught ReferenceError: await is not defined`
  - e.g.: `test/language/module-code/top-level-await/await-expr-regexp.js`
- **1x** `async incomplete: TestN:AsyncTestFailure:TestNError: TestNError: Expected true but got false`
  - e.g.: `test/language/module-code/top-level-await/dynamic-import-rejection.js`
- **1x** `async incomplete: TestN:AsyncTestFailure:SyntaxError: MissingSemicolon`
  - e.g.: `test/language/module-code/top-level-await/dynamic-import-resolution.js`
- **1x** `Uncaught { message: Expected a ReferenceError to be thrown but no exception was thrown at all }`
  - e.g.: `test/language/statements/async-function/syntax-declaration-no-line-terminator.js`
- **1x** `Uncaught SyntaxError: Invalid regular expression: /(?<=a(?=([^a]{N})d)\w{N})\w\w/`
  - e.g.: `test/built-ins/RegExp/lookBehind/nested-lookaround.js`
- **1x** `Uncaught SyntaxError: Invalid regular expression: /(?<=(?<a>\w){N})f/`
  - e.g.: `test/built-ins/RegExp/named-groups/lookbehind.js`
- **1x** `Uncaught { message: The result of evaluating (e instanceof SyntaxError) is expected to be true Expected SameVa`
  - e.g.: `test/built-ins/RegExp/S15.10.4.1_A9_T3.js`

## Top features present in FAILs

- 258x top-level-await
- 151x import-defer
- 149x dynamic-import
- 98x source-phase-imports
- 55x class
- 41x source-phase-imports-module-source
- 30x tail-call-optimization
- 24x async-iteration
- 22x import-attributes
- 14x decorators
- 11x json-modules
- 9x computed-property-names
- 6x class-fields-public
- 5x class-static-fields-public
- 5x import-text
- 5x immutable-arraybuffer
- 5x import-bytes
- 3x class-fields-private
- 3x globalThis
- 3x promise-with-resolvers
- 3x explicit-resource-management
- 2x coalesce-expression
- 2x regexp-lookbehind
- 1x exponentiation
- 1x class-fields-private-in
