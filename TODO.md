- [x] Implement float for clingo? -> Not needed because of constraint
  handler...
- [x] Add user check support for float values
- [x] Add float support for `user.lp` of clingo-lpx
- [x] Get rid of `ftest` keyword and try to pass along the solver while
  unpacking tests
- [x] Fix last preprocessing tests with Copilot
- [x] Refactor common encoding parts
- [x] Adjust fact format such that for each variable the datatype is available
- [x] Handle defaults correctly when str, int and float
- [x] How to represent clingo-lpx rationals, as floats? How to do conversion in
  Python efficiently?
- [x] Constants: Better to use python inside encoding or to preprocess their
  corresponding numbers?
- [x] Fix tables, treat all values as strings and link through constant/2
  predicate?
- [ ] Fix solve tests for clingo-lpx
  - [x] Numeric ranges can only be subset checked
  - [x] Test that optimization tests really work
  - [x] Get correct type of lpx variables and assign precision to floats
  - [ ] Add the `numeric` keyword automatically to numeric tests for clingo-lpx
  - [ ] Add test to check the problem with `--enum-mode=record` (resolved in
    clingo 6...)
- [ ] Add `_constant_` prefix to numeric constants in the test input or check
  that they still work correctly
- [ ] Add more float tests
  - [ ] Binary formulas
  - [ ] Arithmetics
  - [ ] Aggregates
  - [ ] Table constraints
  - [x] Defaults
- [ ] Implement `min` and `max` for clingcon and clingo-lpx?
- [ ] Check what happens with clingcon default value 0 if 0 is actually
  occurring somewhere, e.g., in a table
- [x] Fix constraint handler grounding time out for Travel Bike (now at around
  7 seconds)
- [ ] rename `function/4` to aggregate and move all other kinds of functions
  (e.g., `tan`) into `unary/3`?
- [ ] fix defaults for constraint handler
- [ ] Instance check (for checking if solver supports all features used)
- [ ] fix value/2 output conversion for clingo-lpx and --strict (e.g., 5+e)
- [ ] Resolve issues
  - [ ] [#110](https://github.com/potassco/coom-suite/issues/110)
  - [x] [#111](https://github.com/potassco/coom-suite/issues/111)
  - [x] [#112](https://github.com/potassco/coom-suite/issues/112)
    - included a test
    - check for constraint handler
  - [ ] [#113](https://github.com/potassco/coom-suite/issues/113)
    - Investigate better how empty #min aggregate should be handled
  - [x] [#114](https://github.com/potassco/coom-suite/issues/114)
  - [x] [#116](https://github.com/potassco/coom-suite/issues/116)
    - What should happen here? Overwrite range or should range be hard coded?
    - think about different default semantics
- [ ] Re-think user value semantics: Should they be able to overwrite existing
  values, or add a "force" option?
