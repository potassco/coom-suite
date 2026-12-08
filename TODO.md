- [ ] Implement float for clingo? -> Not needed because of constraint
  handler...
- [x] Add user check support for float values
- [x] Add float support for `user.lp` of clingo-lpx
- [ ] Fix solve tests for clingo-lpx
  - [x] Numeric ranges can only be subset checked
  - [x] Test that optimization tests really work
  - [ ] Get correct type of lpx variables and assign precision to floats
- [ ] Add `_constant_` prefix to numeric constants in the test input or check
  that they still work correctly
- [x] Get rid of `ftest` keyword and try to pass along the solver while
  unpacking tests
- [x] Fix last preprocessing tests with Copilot
- [ ] Add more float tests
  - [ ] Binary formulas
  - [ ] Arithmetics
  - [ ] Aggregates
  - [ ] Table constraints
- [ ] How to represent clingo-lpx rationals, as floats? How to do conversion in
  Python efficiently?
- [ ] Constants: Better to use python inside encoding or to preprocess their
  corresponding numbers?
- [ ] Implement `min` and `max` for clingcon and clingo-lpx?
- [x] Refactor common user input code
