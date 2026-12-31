import Hakata
/-! Written by code/build_lean.py from pool/falls.csv. Do not edit. -/
namespace Hakata

structure Fall where
  range : Nat
  tablets : Tablets
  name : String
  meaning : String

/-- The sixteen falls. Names and meanings: Kalanga, Francistown, from van Binsbergen (1995). -/
def falls : List Fall := [
  ⟨1, ⟨false, false, false, false⟩, "Mashangula", "sleeping mats; the fall that gives no information"⟩,
  ⟨2, ⟨false, false, false, true⟩, "Ntakwala", "two notches, a bright interlaced design"⟩,
  ⟨3, ⟨false, false, true, false⟩, "Lumwe", "little tongue: speech, doubt, a free choice"⟩,
  ⟨4, ⟨false, false, true, true⟩, "Mitengwe", "women's skirts, a knot, things tied together"⟩,
  ⟨5, ⟨false, true, false, false⟩, "Kwami", "house, stone, eye: what is permanent"⟩,
  ⟨6, ⟨false, true, false, true⟩, "Mbango", "fence post, home, dust"⟩,
  ⟨7, ⟨false, true, true, false⟩, "Take", "shoe: the one who asks already knows the problem"⟩,
  ⟨8, ⟨false, true, true, true⟩, "Kwaga", "to receive, to take"⟩,
  ⟨9, ⟨true, false, false, false⟩, "Chilume", "maleness, spear, axe, sorcery"⟩,
  ⟨10, ⟨true, false, false, true⟩, "Mpululu", "ululation, in joy or in mourning"⟩,
  ⟨11, ⟨true, false, true, false⟩, "Zvibili", "a pair, with movement"⟩,
  ⟨12, ⟨true, false, true, true⟩, "Ntagwana", "father's sister: directness in time and place"⟩,
  ⟨13, ⟨true, true, false, false⟩, "Mbizimbili", "a pair, as in a grave"⟩,
  ⟨14, ⟨true, true, false, true⟩, "Ku-lela", "rule, rightful property"⟩,
  ⟨15, ⟨true, true, true, false⟩, "Vuba", "mixture, heat, determination, to find"⟩,
  ⟨16, ⟨true, true, true, true⟩, "Mbunga", "coming together, meeting, collection"⟩]

/-- The table and the sum agree on every row, and the rows run from 1 to 16. -/
theorem table_is_the_sum : ∀ f ∈ falls, number f.tablets = f.range := by decide
theorem table_is_complete : falls.map Fall.range = (List.range 16).map (· + 1) := by decide
/-- No name stands twice. -/
theorem names_differ : (falls.map Fall.name).Nodup := by decide

end Hakata
