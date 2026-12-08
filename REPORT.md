# Test262 — z-* engine divergence report

Total: 47381 tests | ran: 45639 | **PASS: 44225 (96.9% of those ran)** | FAIL: 1413 | CRASH: 0 | TIMEOUT: 1 | SKIP (by design): 1742


## Pass rate by area

| area | pass | fail | crash | timeout | skip | % pass |
|---|---|---|---|---|---|---|
| test/built-ins/AbstractModuleSource | 0 | 8 | 0 | 0 | 0 | 0.0% |
| test/built-ins/AggregateError | 24 | 1 | 0 | 0 | 0 | 96.0% |
| test/built-ins/Array | 3029 | 16 | 0 | 0 | 36 | 99.5% |
| test/built-ins/ArrayBuffer | 220 | 1 | 0 | 0 | 0 | 99.5% |
| test/built-ins/ArrayIteratorPrototype | 19 | 0 | 0 | 0 | 8 | 100.0% |
| test/built-ins/AsyncDisposableStack | 103 | 1 | 0 | 0 | 0 | 99.0% |
| test/built-ins/AsyncFromSyncIteratorPrototype | 38 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncFunction | 17 | 1 | 0 | 0 | 0 | 94.4% |
| test/built-ins/AsyncGeneratorFunction | 21 | 2 | 0 | 0 | 0 | 91.3% |
| test/built-ins/AsyncGeneratorPrototype | 48 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/AsyncIteratorPrototype | 13 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Atomics | 387 | 0 | 0 | 0 | 2 | 100.0% |
| test/built-ins/BigInt | 76 | 1 | 0 | 0 | 0 | 98.7% |
| test/built-ins/Boolean | 50 | 1 | 0 | 0 | 0 | 98.0% |
| test/built-ins/DataView | 559 | 2 | 0 | 0 | 0 | 99.6% |
| test/built-ins/Date | 591 | 3 | 0 | 0 | 0 | 99.5% |
| test/built-ins/DisposableStack | 92 | 1 | 0 | 0 | 0 | 98.9% |
| test/built-ins/Error | 88 | 5 | 0 | 0 | 0 | 94.6% |
| test/built-ins/FinalizationRegistry | 46 | 1 | 0 | 0 | 0 | 97.9% |
| test/built-ins/Function | 406 | 15 | 0 | 0 | 88 | 96.4% |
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
| test/built-ins/Object | 3399 | 1 | 0 | 0 | 11 | 100.0% |
| test/built-ins/Promise | 725 | 1 | 0 | 0 | 3 | 99.9% |
| test/built-ins/Proxy | 262 | 38 | 0 | 0 | 11 | 87.3% |
| test/built-ins/Reflect | 153 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/RegExp | 1863 | 15 | 0 | 0 | 1 | 99.2% |
| test/built-ins/RegExpStringIteratorPrototype | 17 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Set | 381 | 1 | 0 | 0 | 1 | 99.7% |
| test/built-ins/SetIteratorPrototype | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/ShadowRealm | 0 | 64 | 0 | 0 | 0 | 0.0% |
| test/built-ins/SharedArrayBuffer | 103 | 1 | 0 | 0 | 0 | 99.0% |
| test/built-ins/String | 1217 | 3 | 0 | 0 | 3 | 99.8% |
| test/built-ins/StringIteratorPrototype | 7 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/SuppressedError | 21 | 1 | 0 | 0 | 0 | 95.5% |
| test/built-ins/Symbol | 79 | 17 | 0 | 0 | 2 | 82.3% |
| test/built-ins/Temporal | 4603 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/ThrowTypeError | 13 | 1 | 0 | 0 | 0 | 92.9% |
| test/built-ins/TypedArray | 1438 | 0 | 0 | 0 | 8 | 100.0% |
| test/built-ins/TypedArrayConstructors | 698 | 24 | 0 | 0 | 16 | 96.7% |
| test/built-ins/Uint8Array | 70 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/WeakMap | 140 | 1 | 0 | 0 | 0 | 99.3% |
| test/built-ins/WeakRef | 28 | 1 | 0 | 0 | 0 | 96.6% |
| test/built-ins/WeakSet | 84 | 1 | 0 | 0 | 0 | 98.8% |
| test/built-ins/decodeURI | 54 | 0 | 0 | 1 | 0 | 98.2% |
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
| test/language/eval-code | 126 | 1 | 0 | 0 | 220 | 99.2% |
| test/language/export | 3 | 0 | 0 | 0 | 0 | 100.0% |
| test/language/expressions | 9874 | 640 | 0 | 0 | 588 | 93.9% |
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
| test/language/statements | 8826 | 39 | 0 | 0 | 472 | 99.6% |
| test/language/types | 102 | 2 | 0 | 0 | 9 | 98.1% |
| test/language/white-space | 67 | 0 | 0 | 0 | 0 | 100.0% |

## Top FAIL causes (normalized message)

- **441x** `async incomplete: SyntaxError: UnexpectedToken`
  - e.g.: `test/language/expressions/class/cpn-class-expr-accessors-computed-property-name-from-await-expression.js`
- **311x** `SyntaxError: UnexpectedToken`
  - e.g.: `test/language/expressions/dynamic-import/always-create-new-promise.js`
- **172x** `Uncaught TypeError: createRealm is not a function`
  - e.g.: `test/language/eval-code/indirect/realm.js`
- **109x** `SyntaxError: MissingSemicolon`
  - e.g.: `test/language/import/import-attributes/json-extensibility-array.js`
- **57x** `Uncaught ReferenceError: ShadowRealm is not defined`
  - e.g.: `test/built-ins/ShadowRealm/extensibility.js`
- **22x** `Engine error: StackOverflow`
  - e.g.: `test/language/expressions/tco-pos.js`
- **16x** `SyntaxError: UnexpectedCharacter`
  - e.g.: `test/language/expressions/class/decorator/syntax/class-valid/decorator-member-expr-private-identifier.js`
- **16x** `async incomplete: SyntaxError: MissingSemicolon`
  - e.g.: `test/language/import/import-attributes/json-idempotency.js`
- **16x** `Uncaught ReferenceError: await is not defined`
  - e.g.: `test/language/module-code/top-level-await/syntax/block-await-expr-template-literal.js`
- **8x** `Uncaught RangeError: Maximum call stack size exceeded`
  - e.g.: `test/language/expressions/tagged-template/tco-call.js`
- **8x** `Uncaught { message: Expected SameValue(«[object Object]», «undefined») to be true }`
  - e.g.: `test/language/module-code/eval-this.js`
- **8x** `Uncaught { message: Expected SameValue(«"undefined"», «"function"») to be true }`
  - e.g.: `test/built-ins/AbstractModuleSource/length.js`
- **4x** `async incomplete: Uncaught ReferenceError: ShadowRealm is not defined`
  - e.g.: `test/built-ins/ShadowRealm/prototype/importValue/import-value.js`
- **3x** `Uncaught TypeError: undefined is not a function`
  - e.g.: `test/language/expressions/class/private-getter-brand-check-multiple-evaluations-of-class-realm-function-ctor.js`
- **2x** `SyntaxError: InvalidUnicodeEscape`
  - e.g.: `test/language/identifiers/part-unicode-15.1.0-class-escaped.js`
- **2x** `Uncaught { message: Conforms to NativeFunction Syntax: "function\n// a\nf\n// b\n(\n// c\nx\n// d\n,\n// e\ny\`
  - e.g.: `test/built-ins/Function/prototype/toString/line-terminator-normalisation-CR-LF.js`
- **2x** `Uncaught { message: This test must fail if ShadowRealm is not a function Expected SameValue(«"undefined"», «"f`
  - e.g.: `test/built-ins/ShadowRealm/constructor.js`
- **1x** `SyntaxError: UnterminatedRegex`
  - e.g.: `test/language/expressions/division/S11.5.2_A3_T1.5.js`
- **1x** `async incomplete: Uncaught SyntaxError: Invalid or unexpected token in eval`
  - e.g.: `test/language/expressions/dynamic-import/usage-from-eval.js`
- **1x** `SyntaxError: InvalidExponentiationOperand`
  - e.g.: `test/language/expressions/exponentiation/exp-operator-precedence-update-expression-semantics.js`
- **1x** `Uncaught { message: Expected SameValue(«null», «null») to be false }`
  - e.g.: `test/language/expressions/in/private-field-rhs-non-object.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpNtNkNsjo.js`
  - e.g.: `test/language/import/import-defer/deferred-namespace-object/exotic-object-behavior.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpcdNmNmm.js`
  - e.g.: `test/language/import/import-defer/deferred-namespace-object/reexport-deferred-ns-evaluation.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmputaxbwjN.js`
  - e.g.: `test/language/import/import-defer/deferred-namespace-object/to-string-tag.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpNwNxiecd.js`
  - e.g.: `test/language/import/import-defer/errors/get-self-while-evaluating.js`
- **1x** `async incomplete: Uncaught Error: Cannot find module '…' imported from /tmp/tmpgpp_gnxN.js`
  - e.g.: `test/language/import/import-defer/errors/get-other-while-dep-evaluating-async/main.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpNmNlNh.js`
  - e.g.: `test/language/import/import-defer/errors/get-other-while-dep-evaluating/main.js`
- **1x** `async incomplete: Uncaught Error: Cannot find module '…' imported from /tmp/tmpnkzinjzu.js`
  - e.g.: `test/language/import/import-defer/errors/get-other-while-evaluating-async/main.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpzNhippe.js`
  - e.g.: `test/language/import/import-defer/errors/get-other-while-evaluating/main.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpjNfNgzqh.js`
  - e.g.: `test/language/import/import-defer/errors/get-self-while-defer-evaluating/main.js`

## Top features present in FAILs

- 604x dynamic-import
- 258x top-level-await
- 175x cross-realm
- 154x import-defer
- 98x source-phase-imports
- 83x Reflect
- 81x import-attributes
- 64x ShadowRealm
- 61x class
- 60x async-iteration
- 48x Symbol
- 42x Proxy
- 41x source-phase-imports-module-source
- 31x tail-call-optimization
- 27x Symbol.toStringTag
- 24x TypedArray
- 18x BigInt
- 15x export-star-as-namespace-from-module
- 14x decorators
- 13x generators
- 12x json-modules
- 12x Symbol.species
- 12x align-detached-buffer-semantics-with-web-reality
- 10x explicit-resource-management
- 9x computed-property-names
