
val fst : ('a1 * 'a2) -> 'a1

val snd : ('a1 * 'a2) -> 'a2



val rev_append : 'a1 list -> 'a1 list -> 'a1 list

val fold_left : ('a1 -> 'a2 -> 'a1) -> 'a2 list -> 'a1 -> 'a1

val find : ('a1 -> bool) -> 'a1 list -> 'a1 option

type ('h, 'r, 't) recovery_answer =
| Recovery_decoder of ('r * 't) list
| Recovery_conflict of 'h * 'h

val recovery_entries : ('a1 * ('a2 * 'a3)) list -> ('a2 * 'a3) list

val recovery_scan :
  ('a1 -> 'a2) -> ('a1 -> 'a3) -> ('a2 -> 'a2 -> bool) -> ('a3 -> 'a3 -> bool)
  -> 'a1 list -> ('a1 * ('a2 * 'a3)) list -> ('a1, 'a2, 'a3) recovery_answer

val recover :
  ('a1 -> 'a2) -> ('a1 -> 'a3) -> ('a2 -> 'a2 -> bool) -> ('a3 -> 'a3 -> bool)
  -> 'a1 list -> ('a1, 'a2, 'a3) recovery_answer
