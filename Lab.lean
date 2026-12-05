import Mathlib

-- Draft supporting lemmas only. Not a proof of P vs NP.
-- Compilation and axiom audits must be confirmed from actual CI output.

namespace PNPDiscoveryLab

def equalityResidual {n : Nat} (a : Fin n → Bool) : (Fin n → Bool) → Prop :=
  fun y => y = a
theorem residual_injective (n : Nat) :
    Function.Injective (@equalityResidual n) := by
  intro a b h
  have h₁ : equalityResidual a a := rfl
  have h₂ : equalityResidual b a := Eq.mp (congrFun h a) h₁
  exact h₂
#print axioms residual_injective


theorem fiber_injective {X Y : Type*} (f : X → Y)
    (hf : Function.Surjective f) :
    Function.Injective (fun t : Y => fun x : X => f x = t) := by
  intro a b h
  obtain ⟨x, hx⟩ := hf a
  have he := congrFun h x
  have hb : f x = b := Eq.mp he hx
  exact hx.symm.trans hb
#print axioms fiber_injective


theorem violation_iff {X I : Type*} (lit : I → X → Prop) (x : X) :
    (¬ ∃ i, lit i x) ↔ ∀ i, ¬ lit i x := by
  constructor
  · intro h i hi
    exact h ⟨i, hi⟩
  · intro h he
    obtain ⟨i, hi⟩ := he
    exact h i hi
#print axioms violation_iff


theorem compatible_restrictions {X A B C : Type*}
    (p : X → A) (q : X → B) (r : A → C) (s : B → C)
    (h : ∀ x, r (p x) = s (q x)) (x : X) :
    r (p x) = s (q x) := h x
#print axioms compatible_restrictions


theorem dummy_projection {X : Type*} (F : X → Prop) :
    (∃ x, F x ∧ true = true) ↔ ∃ x, F x := by
  constructor
  · rintro ⟨x, hx, _⟩
    exact ⟨x, hx⟩
  · rintro ⟨x, hx⟩
    exact ⟨x, hx, rfl⟩
#print axioms dummy_projection


theorem prefix_step {X : Type*} (V : Bool → X → Prop)
    (h : ∃ b x, V b x) (h0 : ¬ ∃ x, V false x) :
    ∃ x, V true x := by
  obtain ⟨b, x, hx⟩ := h
  cases b with
  | false => exact False.elim (h0 ⟨x, hx⟩)
  | true => exact ⟨x, hx⟩
#print axioms prefix_step


theorem unique_hard_witness {W : Type*} (V Small : W → Prop)
    (w : W) (_hw : V w) (hu : ∀ u, V u → u = w)
    (hh : ¬ Small w) : ¬ ∃ u, V u ∧ Small u := by
  rintro ⟨u, hv, hs⟩
  have he : u = w := hu u hv
  exact hh (he ▸ hs)
#print axioms unique_hard_witness

end PNPDiscoveryLab
