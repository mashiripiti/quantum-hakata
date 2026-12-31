/-!
# The interpreter of Quantum Hakata

This file is the reading. Four bits and a question number go in, one line comes out.
Everything here is a definition that a person can follow with a pencil, or a theorem that Lean has checked.
It uses Lean 4 alone, with no library.

What is proved: the reading is one answer and never two; no two falls share a range; a fall can be recovered from its range;
the sixteen ranges of a question cover every possible number and never overlap; a fair throw makes all sixteen equally likely;
the distance used for the score is the ranked probability score.

What is not proved, because no proof can do it: that this dictionary is the right tradition, or that the falls know anything.
-/

namespace Hakata

/-- The four tablets, in the order in which they are read. `true` is marked side up. -/
structure Tablets where
  chitokwadzima : Bool
  kwami : Bool
  chirume : Bool
  nhokwara : Bool
  deriving DecidableEq, Repr

namespace Tablets
def all : List Tablets :=
  [false, true].flatMap fun s => [false, true].flatMap fun k => [false, true].flatMap fun c => [false, true].map fun n => ⟨s, k, c, n⟩
def flip (t : Tablets) : Tablets := ⟨!t.chitokwadzima, !t.kwami, !t.chirume, !t.nhokwara⟩
end Tablets

/-- Step 1. On questions 2, 4, 6 and so on in the order of the pick, every tablet is turned over. -/
def turn (place : Nat) (t : Tablets) : Tablets := if place % 2 = 0 then t.flip else t

/-- Step 2. The marked sides are worth 8, 4, 2 and 1. Add them, then add 1. -/
def number (t : Tablets) : Nat :=
  8 * t.chitokwadzima.toNat + 4 * t.kwami.toNat + 2 * t.chirume.toNat + t.nhokwara.toNat + 1

/-- The whole rule: from the bits as measured, and the question's place in the pick, to a range from 1 to 16. -/
def read (place : Nat) (t : Tablets) : Nat := number (turn place t)

/-- The way back: from a range to the tablets. -/
def tabletsOf (r : Nat) : Tablets := ⟨(r - 1) / 8 % 2 == 1, (r - 1) / 4 % 2 == 1, (r - 1) / 2 % 2 == 1, (r - 1) % 2 == 1⟩
def unread (place : Nat) (r : Nat) : Tablets := turn place (tabletsOf r)

/-! ## The rule: total, never two answers, reversible, fair -/

theorem all_complete (t : Tablets) : t ∈ Tablets.all := by
  rcases t with ⟨_ | _, _ | _, _ | _, _ | _⟩ <;> decide

theorem all_nodup : Tablets.all.Nodup := by decide

/-- Every fall of every question has a range from 1 to 16. -/
theorem read_bounds (place : Nat) (t : Tablets) : 1 ≤ read place t ∧ read place t ≤ 16 := by
  unfold read turn; split <;> rcases t with ⟨_ | _, _ | _, _ | _, _ | _⟩ <;> decide

/-- Only odd or even matters. -/
theorem read_parity (place : Nat) (t : Tablets) : read place t = read (place % 2) t := by
  unfold read turn; simp

/-- One fall, one range: there is exactly one answer. -/
theorem one_answer (place : Nat) (t : Tablets) : ∃ r, read place t = r ∧ ∀ r', read place t = r' → r' = r :=
  ⟨_, rfl, fun _ h => h.symm⟩

/-- The fall can be recovered from its range, so nothing is lost and nothing is added. -/
theorem unread_read (place : Nat) (t : Tablets) : unread place (read place t) = t := by
  unfold unread read turn; split <;> rcases t with ⟨_ | _, _ | _, _ | _, _ | _⟩ <;> rfl

/-- No two falls share a range. -/
theorem read_injective (place : Nat) (t u : Tablets) (h : read place t = read place u) : t = u := by
  rw [← unread_read place t, h, unread_read]

/-- Every range is reached. -/
theorem read_unread (place r : Nat) (h1 : 1 ≤ r) (h2 : r ≤ 16) : read place (unread place r) = r := by
  have key : ∀ r : Fin 17, 1 ≤ r.val → read 0 (unread 0 r.val) = r.val ∧ read 1 (unread 1 r.val) = r.val := by decide
  have k := key ⟨r, by omega⟩ h1
  have e : unread place r = unread (place % 2) r := by unfold unread turn; simp
  rw [read_parity, e]
  rcases Nat.mod_two_eq_zero_or_one place with p | p <;> rw [p]
  · exact k.1
  · exact k.2

/-- If all sixteen falls are equally likely, so are all sixteen ranges: each is reached by exactly one fall. -/
theorem fair (place r : Nat) (h1 : 1 ≤ r) (h2 : r ≤ 16) : (Tablets.all.filter fun t => read place t == r).length = 1 := by
  have key : ∀ r : Fin 17, 1 ≤ r.val → (Tablets.all.filter fun t => read 0 t == r.val).length = 1 ∧ (Tablets.all.filter fun t => read 1 t == r.val).length = 1 := by decide
  have k := key ⟨r, by omega⟩ h1
  have e : (fun t => read place t == r) = fun t => read (place % 2) t == r := by funext t; rw [read_parity]
  rw [e]
  rcases Nat.mod_two_eq_zero_or_one place with p | p <;> rw [p]
  · exact k.1
  · exact k.2

/-! ## The ranges

A question has fifteen cuts, `c₁ < c₂ < … < c₁₅`, written as whole numbers of its smallest printed step.
Range 1 is everything up to and including `c₁`; range `r` is more than `c₍ᵣ₋₁₎`, up to and including `cᵣ`; range 16 is more than `c₁₅`. -/

/-- `x` lies in the range numbered `r` cut by `cs`. -/
def InRange (cs : List Int) (r : Nat) (x : Int) : Prop :=
  1 ≤ r ∧ r ≤ cs.length + 1 ∧ (∀ c, cs[r - 2]? = some c → 2 ≤ r → c < x) ∧ (∀ c, cs[r - 1]? = some c → x ≤ c)

/-- The range in which a number falls: 1, and 1 more for every cut below it. -/
def rangeOf (cs : List Int) (x : Int) : Nat := 1 + (cs.filter fun c => decide (c < x)).length

/-- The cuts rise. -/
abbrev Rising (cs : List Int) : Prop := cs.Pairwise (· < ·)

theorem rangeOf_bounds (cs : List Int) (x : Int) : 1 ≤ rangeOf cs x ∧ rangeOf cs x ≤ cs.length + 1 := by
  have := List.length_filter_le (fun c => decide (c < x)) cs
  unfold rangeOf; omega

/-- In rising cuts, the cuts below `x` are exactly the first ones. -/
theorem below_iff (cs : List Int) (h : Rising cs) (x : Int) :
    ∀ (i : Nat) (c : Int), cs[i]? = some c → (c < x ↔ i < (cs.filter fun c => decide (c < x)).length) := by
  induction cs with
  | nil => intro i c hc; simp at hc
  | cons a as ih =>
    rw [Rising, List.pairwise_cons] at h
    intro i c hc
    by_cases ha : a < x
    · cases i with
      | zero => simp at hc; subst hc; simp [ha]
      | succ j => simp at hc; have := ih h.2 j c (by simpa using hc); simp [ha]; simpa using this
    · have none : as.filter (fun c => decide (c < x)) = [] := by
        rw [List.filter_eq_nil_iff]; intro b hb; have := h.1 b hb; simp; omega
      cases i with
      | zero => simp at hc; subst hc; simp [ha, none]
      | succ j =>
        simp at hc
        have m : c ∈ as := List.mem_of_getElem? hc
        have := h.1 c m
        simp [ha, none]; omega

/-- Every number lies in the range that `rangeOf` names. -/
theorem covered (cs : List Int) (h : Rising cs) (x : Int) : InRange cs (rangeOf cs x) x := by
  have b := rangeOf_bounds cs x
  refine ⟨b.1, b.2, ?_, ?_⟩
  · intro c hc h2
    have := (below_iff cs h x _ c hc).2 (by unfold rangeOf at *; omega)
    exact this
  · intro c hc
    have := below_iff cs h x _ c hc
    have n : ¬ c < x := by rw [this]; unfold rangeOf; omega
    omega

/-- No number lies in two ranges. -/
theorem no_overlap (cs : List Int) (h : Rising cs) (x : Int) (r : Nat) (hr : InRange cs r x) : r = rangeOf cs x := by
  obtain ⟨h1, h2, lo, hi⟩ := hr
  have b := rangeOf_bounds cs x
  have up : r ≤ rangeOf cs x := by
    by_cases two : 2 ≤ r
    · have lt : r - 2 < cs.length := by omega
      have g : cs[r - 2]? = some cs[r - 2] := List.getElem?_eq_getElem lt
      have := (below_iff cs h x _ _ g).1 (lo _ g two)
      unfold rangeOf; omega
    · omega
  have down : rangeOf cs x ≤ r := by
    by_cases last : r - 1 < cs.length
    · have g : cs[r - 1]? = some cs[r - 1] := List.getElem?_eq_getElem last
      have := below_iff cs h x _ _ g
      have n := hi _ g
      have : ¬ (r - 1 < (cs.filter fun c => decide (c < x)).length) := by rw [← this]; omega
      unfold rangeOf; omega
    · omega
  omega

/-- The ranges cover every possible number and never overlap: each number lies in exactly one. -/
theorem exactly_one_range (cs : List Int) (h : Rising cs) (x : Int) : ∃ r, InRange cs r x ∧ ∀ r', InRange cs r' x → r' = r :=
  ⟨rangeOf cs x, covered cs h x, no_overlap cs h x⟩

/-! ## The distance

The score is the number of ranges between the fall and what happened. That is the ranked probability score of Epstein (1969)
for a forecast that puts everything on one range. -/

def distance (r t : Nat) : Nat := if r ≤ t then t - r else r - t

/-- The ranked probability score of the forecast "range `r`" when range `t` happens, over sixteen ordered ranges. -/
def rps (r t : Nat) : Int :=
  ((List.range 16).map fun i => (((if r ≤ i + 1 then (1 : Int) else 0) - (if t ≤ i + 1 then 1 else 0)) ^ 2)).foldl (· + ·) 0

theorem distance_is_rps : ∀ r t : Fin 16, rps (r.val + 1) (t.val + 1) = (distance (r.val + 1) (t.val + 1) : Int) := by decide

/-- A distance of nothing means the right range, and only then. -/
theorem distance_zero (r t : Nat) : distance r t = 0 ↔ r = t := by unfold distance; split <;> omega

/-! ## Near and far, for the monthly look

The sixteen ranges are put in order of nearness to what happened; of two equally near, the lower comes first. Each quarter of that order
holds four ranges, whatever happened. So for a fair throw each quarter has a chance of exactly 1 in 4. -/

def rank (r t : Nat) : Nat :=
  ((List.range 16).filter fun i => decide (distance (i + 1) t < distance r t) || (decide (distance (i + 1) t = distance r t) && decide (i + 1 < r))).length

/-- 0 is the nearest quarter, 3 the farthest. -/
def quarter (r t : Nat) : Nat := rank r t / 4

theorem quarters_are_fair : ∀ t : Fin 16, ∀ k : Fin 4, ((List.range 16).filter fun i => quarter (i + 1) (t.val + 1) == k.val).length = 4 := by decide

/-! ## The dictionary and the sentence -/

structure Question where
  id : Nat
  text : String
  /-- printed before the number, such as US$ -/
  before : String
  /-- printed after the number -/
  after : String
  /-- how many decimals the cuts have -/
  decimals : Nat
  cuts : List Int

private def commas (s : String) : String :=
  let cs := s.toList.reverse
  let rec go : List Char → List Char
    | a :: b :: c :: d :: rest => a :: b :: c :: ',' :: go (d :: rest)
    | short => short
  String.ofList (go cs).reverse

/-- A number as it is printed: `show 2 123456` is `1,234.56`. -/
def showNumber (decimals : Nat) (x : Int) : String :=
  let n := x.natAbs; let p := 10 ^ decimals
  let whole := commas (toString (n / p)); let part := toString (n % p)
  (if x < 0 then "-" else "") ++ whole ++ (if decimals = 0 then "" else "." ++ String.ofList (List.replicate (decimals - part.length) '0') ++ part)

def rangeInWords (q : Question) (r : Nat) : String :=
  let v := fun i => q.before ++ showNumber q.decimals (q.cuts.getD i 0)
  if r ≤ 1 then v 0 ++ q.after ++ " or less"
  else if r ≥ 16 then "More than " ++ v 14 ++ q.after
  else "More than " ++ v (r - 2) ++ ", up to " ++ v (r - 1) ++ q.after

end Hakata
