(* Raw proposals. Each row names the lengths of the A and B pieces,
   the face and one representative of a rotation class. *)
open Face
open Experiment

let four = [
  (([4], [4]), Tie), Necklace "AAAABBBB";
  (([1;3], [1;3]), Keep), Necklace "AAABABBB";
  (([1;3], [2;2]), Tie), Necklace "AAABBABB";
  (([1;3], [1;3]), Turn), Necklace "AAABBBAB";
  (([2;2], [1;3]), Tie), Necklace "AABAABBB";
  (([1;1;2], [1;1;2]), Keep), Necklace "AABABABB";
  (([1;1;2], [1;1;2]), Tie), Necklace "AABABBAB";
  (([2;2], [2;2]), Tie), Necklace "AABBAABB";
  (([1;1;2], [1;1;2]), Turn), Necklace "AABBABAB";
  (([1;1;1;1], [1;1;1;1]), Tie), Necklace "ABABABAB";
]

let three = [
  (([3], [3]), Tie), Necklace "AAABBB";
  (([1;2], [1;2]), Keep), Necklace "AABABB";
  (([1;2], [1;2]), Turn), Necklace "AABBAB";
  (([1;1;1], [1;1;1]), Tie), Necklace "ABABAB";
]

let stock_alone = Recovery.Conflict ("AAABABBB", "AAABBBAB")
let face_alone = Recovery.Conflict ("AAAABBBB", "AAABBABB")
let five = Recovery.Conflict ("AABABABABB", "AABABABBAB")
