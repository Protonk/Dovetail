
(** val fst : ('a1 * 'a2) -> 'a1 **)

let fst = function
| (x, _) -> x

(** val snd : ('a1 * 'a2) -> 'a2 **)

let snd = function
| (_, y) -> y



(** val rev_append : 'a1 list -> 'a1 list -> 'a1 list **)

let rec rev_append l l' =
  match l with
  | [] -> l'
  | a :: l0 -> rev_append l0 (a :: l')

(** val fold_left : ('a1 -> 'a2 -> 'a1) -> 'a2 list -> 'a1 -> 'a1 **)

let rec fold_left f l a0 =
  match l with
  | [] -> a0
  | b :: l0 -> fold_left f l0 (f a0 b)

(** val find : ('a1 -> bool) -> 'a1 list -> 'a1 option **)

let rec find f = function
| [] -> None
| x :: tl -> if f x then Some x else find f tl

type ('h, 'r, 't) recovery_answer =
| Recovery_decoder of ('r * 't) list
| Recovery_conflict of 'h * 'h

(** val recovery_entries : ('a1 * ('a2 * 'a3)) list -> ('a2 * 'a3) list **)

let recovery_entries seen =
  rev_append (fold_left (fun acc item -> (snd item) :: acc) seen []) []

(** val recovery_scan :
    ('a1 -> 'a2) -> ('a1 -> 'a3) -> ('a2 -> 'a2 -> bool) -> ('a3 -> 'a3 ->
    bool) -> 'a1 list -> ('a1 * ('a2 * 'a3)) list -> ('a1, 'a2, 'a3)
    recovery_answer **)

let rec recovery_scan observe target equal_record equal_target todo seen =
  match todo with
  | [] -> Recovery_decoder (recovery_entries seen)
  | h :: rest ->
    let r = observe h in
    let t = target h in
    (match find (fun item -> equal_record r (fst (snd item))) seen with
     | Some item ->
       if equal_target t (snd (snd item))
       then recovery_scan observe target equal_record equal_target rest seen
       else Recovery_conflict (h, (fst item))
     | None ->
       recovery_scan observe target equal_record equal_target rest ((h, (r,
         t)) :: seen))

(** val recover :
    ('a1 -> 'a2) -> ('a1 -> 'a3) -> ('a2 -> 'a2 -> bool) -> ('a3 -> 'a3 ->
    bool) -> 'a1 list -> ('a1, 'a2, 'a3) recovery_answer **)

let recover observe target equal_record equal_target rows =
  recovery_scan observe target equal_record equal_target rows []
