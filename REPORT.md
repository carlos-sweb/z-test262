# Test262 — z-* engine divergence report

Total: 47381 tests | ran: 45639 | **PASS: 44464 (97.4% of those ran)** | FAIL: 1175 | CRASH: 0 | TIMEOUT: 0 | SKIP (by design): 1742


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
| test/built-ins/Function | 419 | 2 | 0 | 0 | 88 | 99.5% |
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
| test/built-ins/Proxy | 299 | 1 | 0 | 0 | 11 | 99.7% |
| test/built-ins/Reflect | 153 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/RegExp | 1875 | 3 | 0 | 0 | 1 | 99.8% |
| test/built-ins/RegExpStringIteratorPrototype | 17 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/Set | 382 | 0 | 0 | 0 | 1 | 100.0% |
| test/built-ins/SetIteratorPrototype | 11 | 0 | 0 | 0 | 0 | 100.0% |
| test/built-ins/ShadowRealm | 63 | 1 | 0 | 0 | 0 | 98.4% |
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
| test/language/expressions | 9882 | 632 | 0 | 0 | 588 | 94.0% |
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
| test/language/types | 104 | 0 | 0 | 0 | 9 | 100.0% |
| test/language/white-space | 67 | 0 | 0 | 0 | 0 | 100.0% |

## Top FAIL causes (normalized message)

- **441x** `async incomplete: SyntaxError: UnexpectedToken`
  - e.g.: `test/language/expressions/class/cpn-class-expr-accessors-computed-property-name-from-await-expression.js`
- **311x** `SyntaxError: UnexpectedToken`
  - e.g.: `test/language/expressions/dynamic-import/always-create-new-promise.js`
- **109x** `SyntaxError: MissingSemicolon`
  - e.g.: `test/language/import/import-attributes/json-extensibility-array.js`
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
- **2x** `SyntaxError: InvalidUnicodeEscape`
  - e.g.: `test/language/identifiers/part-unicode-15.1.0-class-escaped.js`
- **2x** `Uncaught { message: Conforms to NativeFunction Syntax: "function\n// a\nf\n// b\n(\n// c\nx\n// d\n,\n// e\ny\`
  - e.g.: `test/built-ins/Function/prototype/toString/line-terminator-normalisation-CR-LF.js`
- **1x** `SyntaxError: UnterminatedRegex`
  - e.g.: `test/language/expressions/division/S11.5.2_A3_T1.5.js`
- **1x** `async incomplete: Uncaught SyntaxError: Invalid or unexpected token in eval`
  - e.g.: `test/language/expressions/dynamic-import/usage-from-eval.js`
- **1x** `SyntaxError: InvalidExponentiationOperand`
  - e.g.: `test/language/expressions/exponentiation/exp-operator-precedence-update-expression-semantics.js`
- **1x** `Uncaught { message: Expected SameValue(«null», «null») to be false }`
  - e.g.: `test/language/expressions/in/private-field-rhs-non-object.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmplNhdibja.js`
  - e.g.: `test/language/import/import-defer/deferred-namespace-object/exotic-object-behavior.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpbNnuNe.js`
  - e.g.: `test/language/import/import-defer/deferred-namespace-object/reexport-deferred-ns-evaluation.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpsNjNhqNe.js`
  - e.g.: `test/language/import/import-defer/deferred-namespace-object/to-string-tag.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpxNkNyhp.js`
  - e.g.: `test/language/import/import-defer/errors/get-self-while-evaluating.js`
- **1x** `async incomplete: Uncaught Error: Cannot find module '…' imported from /tmp/tmpkNo_cdeN.js`
  - e.g.: `test/language/import/import-defer/errors/get-other-while-dep-evaluating-async/main.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmp_NxNhxfs.js`
  - e.g.: `test/language/import/import-defer/errors/get-other-while-dep-evaluating/main.js`
- **1x** `async incomplete: Uncaught Error: Cannot find module '…' imported from /tmp/tmpyNvzuNx.js`
  - e.g.: `test/language/import/import-defer/errors/get-other-while-evaluating-async/main.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpinvNuqyg.js`
  - e.g.: `test/language/import/import-defer/errors/get-other-while-evaluating/main.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpNserNdNc.js`
  - e.g.: `test/language/import/import-defer/errors/get-self-while-defer-evaluating/main.js`
- **1x** `async incomplete: Uncaught Error: Cannot find module '…' imported from /tmp/tmpNuNhNqbz.js`
  - e.g.: `test/language/import/import-defer/errors/get-self-while-evaluating-async/main.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpmlstupgN.js`
  - e.g.: `test/language/import/import-defer/errors/module-throws/trigger-evaluation.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmp_nNfwpw.js`
  - e.g.: `test/language/import/import-defer/evaluation-sync/import-defer-does-not-evaluate.js`
- **1x** `Uncaught Error: Cannot find module '…' imported from /tmp/tmpfNlumhii.js`
  - e.g.: `test/language/import/import-defer/evaluation-sync/module-imported-defer-and-eager.js`
- **1x** `async incomplete: Uncaught Error: Cannot find module '…' imported from /tmp/tmpyNpNopst.js`
  - e.g.: `test/language/import/import-defer/evaluation-top-level-await/flattening-order/main.js`

## Top features present in FAILs

- 604x dynamic-import
- 258x top-level-await
- 154x import-defer
- 98x source-phase-imports
- 81x import-attributes
- 57x async-iteration
- 55x class
- 41x source-phase-imports-module-source
- 30x tail-call-optimization
- 25x Symbol.toStringTag
- 24x Symbol
- 17x Reflect
- 15x export-star-as-namespace-from-module
- 14x decorators
- 12x json-modules
- 10x generators
- 9x computed-property-names
- 9x let
- 9x arbitrary-module-namespace-names
- 6x class-fields-public
- 6x import.meta
- 6x Symbol.iterator
- 6x import-text
- 5x class-static-fields-public
- 5x BigInt
