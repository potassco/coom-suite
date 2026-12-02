- [ ] Implement float for clingo?
- [x] Add user check support for float values
- [x] Add float support for `user.lp` of clingo-lpx
- [ ] Fix solve tests for clingo-lpx
  - [ ] Numeric ranges can only be subset checked
  - [ ] Test that optimization tests really work
  - [ ] Add `_constant_` prefix to numeric constants in the test input or check
    that they still work correctly
- [ ] Get rid of `ftest` keyword and try to pass along the solver while
  unpacking tests
- [ ] Fix last preprocessing tests with Copilot
- [ ] Add more float tests
  - [ ] Binary formulas
  - [ ] Arithmetics
  - [ ] Aggregates
  - [ ] Table constraints
- [ ] How to represent clingo-lpx rationals, as floats? How to do conversion in
  Python efficiently?
- [ ] Constants: Better to use python inside encoding or to preprocess their
  corresponding numbers?
- [ ] Implement `min` and `max` for clingcon and clingo-lpx
