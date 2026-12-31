import Hakata
import Falls
import Questions
/-! Prints what each theorem rests on. Lean's own three axioms are allowed (`propext`, `Classical.choice`, `Quot.sound`);
`sorryAx`, a gap in a proof, and `ofReduceBool`, trust in the compiler, are not. The check in GitHub fails if either appears. -/
open Hakata
#print axioms read_bounds
#print axioms unread_read
#print axioms read_injective
#print axioms read_unread
#print axioms fair
#print axioms exactly_one_range
#print axioms distance_is_rps
#print axioms distance_zero
#print axioms table_is_the_sum
#print axioms table_is_complete
#print axioms all_rise
#print axioms three_hundred
#print axioms quarters_are_fair
