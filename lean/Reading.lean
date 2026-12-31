import Hakata
import Falls
import Questions
import Lean.Data.Json
/-! The program that does the reading. `lean --run Reading.lean table` prints every possible reading of every question.
`lean --run Reading.lean picked.json throw.json` prints the hundred readings of a throw. -/
open Hakata

/-- The one sentence. It is a fixed frame: nothing in it is chosen when it is read. -/
def sentence (q : Question) (place : Nat) (t : Tablets) : String :=
  let r := read place t
  match falls.find? (·.range == r) with
  | some f => s!"{q.text}: {rangeInWords q r}. The fall is {f.name} ({f.meaning})."
  | none => ""

/-- There is always a fall to name, so the sentence is never empty for want of one. -/
theorem fall_exists (place : Nat) (t : Tablets) : (falls.find? (·.range == read place t)).isSome := by
  have key : ∀ t ∈ Tablets.all, (falls.find? (·.range == read 0 t)).isSome ∧ (falls.find? (·.range == read 1 t)).isSome := by decide
  have k := key t (all_complete t)
  rw [read_parity]
  rcases Nat.mod_two_eq_zero_or_one place with p | p <;> rw [p]
  · exact k.1
  · exact k.2

def bits? (s : String) : Option Tablets :=
  match s.toList with
  | [a, b, c, d] => if [a, b, c, d].all (fun x => x == '0' || x == '1') then some ⟨a == '1', b == '1', c == '1', d == '1'⟩ else none
  | _ => none

def line (q : Question) (place : Nat) (raw : String) (t : Tablets) : String := s!"{place}\t{q.id}\t{raw}\t{read place t}\t{sentence q place t}"

def table : IO Unit := do
  for q in questions do
    for place in [1, 2] do
      for t in Tablets.all do
        let b := fun x => if x then "1" else "0"
        IO.println (line q place (b t.chitokwadzima ++ b t.kwami ++ b t.chirume ++ b t.nhokwara) t)

def reading (picked thrown : String) : IO Unit := do
  let get := fun (f : String) => do IO.ofExcept (Lean.Json.parse (← IO.FS.readFile f))
  let order ← IO.ofExcept ((← get picked).getObjValAs? (Array Nat) "order")
  let shots ← IO.ofExcept ((← get thrown).getObjValAs? (Array Lean.Json) "falls")
  if order.size != 100 || shots.size != 100 then throw (IO.userError "There must be 100 questions and 100 falls.")
  for i in [0:100] do
    let raw ← IO.ofExcept (shots[i]!.getObjValAs? String "measured")
    match questions.find? (·.id == order[i]!), bits? raw with
    | some q, some t => IO.println (line q (i + 1) raw t)
    | _, _ => throw (IO.userError s!"No reading for place {i + 1}.")

def main (args : List String) : IO Unit :=
  match args with
  | ["table"] => table
  | [p, t] => reading p t
  | _ => IO.println "lean --run Reading.lean table | picked.json throw.json"
