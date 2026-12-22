(** The finite observation reader from Toromi, rocq/Toromi/Records.v
    through End Record. Pinned at 21497d2c5f175259ac7baea1776362e619e45592.
    Only declaration indentation has changed for the local proof audit.

MIT License

Copyright (c) 2026 Toromi contributors

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
*)
From Stdlib Require Import List Bool.
Import ListNotations.
Set Implicit Arguments.

Inductive verdict (A : Type) := unattained | value (a : A) | ambiguous.
Arguments unattained {A}.
Arguments ambiguous {A}.
Arguments value {A} _.

Section Classify.
  Context {A : Type} (eqA : forall x y : A, {x=y}+{x<>y}).
Definition classify (l : list A) : verdict A :=
    match l with
    | [] => unattained
    | a::xs => if forallb (fun b => if eqA b a then true else false) xs then value a else ambiguous
    end.

Lemma attained_iff xs a : classify xs = value a <-> In a xs /\ forall b, In b xs -> b=a.
  Proof.
    destruct xs as [|x xs]; cbn; [intuition discriminate|].
    destruct (forallb _ xs) eqn:E.
    - rewrite forallb_forall in E. split.
      + intro h; inversion h; subst. split; [auto|]. intros b [<-|hin]; auto.
        specialize (E b hin). destruct (eqA b a); congruence.
      + intros [_ h]. now rewrite (h x (or_introl eq_refl)).
    - split; [discriminate|]. intros [_ h].
      assert (x=a) by (apply h; auto). subst x.
      assert (forallb (fun b => if eqA b a then true else false) xs = true).
      { apply forallb_forall. intros b hin. destruct (eqA b a); intuition. }
      congruence.
  Qed.
End Classify.

Section Record.
  Context {S R Q A : Type} (eqR : forall x y : R, {x=y}+{x<>y})
    (eqA : forall x y : A, {x=y}+{x<>y}).
  Variable legal : list S.
  Variable obs : S -> R.
  Variable ask : S -> Q -> A.
Definition compatible r := filter (fun s => if eqR (obs s) r then true else false) legal.
Definition lookup r q := classify eqA (map (fun s => ask s q) (compatible r)).
Lemma fiber_spec r s : In s (compatible r) <-> In s legal /\ obs s = r.
  Proof. unfold compatible. rewrite filter_In. destruct (eqR (obs s) r); intuition discriminate. Qed.

Theorem lookup_iff r q a : lookup r q = value a <->
    (exists s, In s legal /\ obs s = r) /\ forall s, In s legal -> obs s = r -> ask s q = a.
  Proof.
    unfold lookup. rewrite attained_iff, in_map_iff. split.
    - intros [[s [_ Hs]] all]. apply fiber_spec in Hs. split; [now exists s|].
      intros t ht he. apply all, in_map_iff. exists t. split; [reflexivity|now apply fiber_spec].
    - intros [[s [hs he]] all]. split.
      + exists s. split; [auto|now apply fiber_spec].
      + intros b Hb. apply in_map_iff in Hb as [t [<- Ht]]. apply fiber_spec in Ht. now apply all.
  Qed.
Theorem unattained_iff r q : lookup r q = unattained <-> forall s, In s legal -> obs s <> r.
  Proof.
    unfold lookup. destruct (compatible r) as [|s rest] eqn:H.
    - split; auto. intros _ t ht same.
      assert (In t (compatible r)) by (apply fiber_spec; auto). now rewrite H in H0.
    - cbn. destruct (forallb _ _); split; try discriminate; intros impossible;
        assert (In s (compatible r)) by (rewrite H; now left);
        apply fiber_spec in H0 as [hs he]; now destruct (impossible s hs he).
  Qed.
Theorem decoder_iff_same_answers :
    (exists read : R -> Q -> verdict A, forall s, In s legal -> forall q, read (obs s) q = value (ask s q)) <->
    forall s, In s legal -> forall t, In t legal -> obs s = obs t -> forall q, ask s q = ask t q.
  Proof.
    split.
    - intros [read h] s hs t ht e q. specialize (h s hs q) as a. rewrite e, (h t ht q) in a. congruence.
    - intros h. exists lookup. intros s hs q. apply lookup_iff. split; [now exists s|].
      intros t ht e. now apply h.
  Qed.
End Record.
