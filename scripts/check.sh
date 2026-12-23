#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 - <<'PY'
import pathlib, re, sys
print("Python", sys.version.split()[0], "reference", pathlib.Path(".python-version").read_text().strip())
if sys.version_info < (3, 9) or not __debug__:
    sys.exit("requires Python 3.9+ with assertions")
for folder in ("Dovetail", "clients", "reports/sol-15/work"):
    for p in pathlib.Path(folder).rglob("*.lean"):
        if re.search(r'\b(sorry|sorryAx|admit|axioms?|native_decide|native_compute|implemented_by|unsafe)\b', p.read_text()):
            sys.exit("unchecked Lean declaration or placeholder in "+str(p))
PY
./scripts/connections
lake build Client
python3 -B experiments/near_bridge.py
for file in Dovetail/*.lean clients/Client/*.lean clients/Client.lean; do
    mod=${file#clients/}
    lake env leanchecker "$(printf '%s' "${mod%.lean}" | tr / .)"
done
audit=$(mktemp -d)
trap 'rm -f "$audit/Audit.lean" "$audit/out" "$audit/small"; rmdir "$audit"' EXIT
{
    echo "import Client"
    for n in inward turns sandwich powers fraction Sheet.drops neighbours band width date twelfth sharp witnesses; do echo "#print axioms Client.ExactCuts.$n"; done
    for n in nine pair gap errors; do echo "#print axioms Client.ExactNames.$n"; done
    for n in arrows debit books ray; do echo "#print axioms Client.ExactSignal.$n"; done
    for n in desk index turn strict clock mixture; do echo "#print axioms Client.ExactPrice.$n"; done
    for n in root pins side diagonal; do echo "#print axioms Client.ExactString.$n"; done
    for n in exclude line37 destinations string; do echo "#print axioms Client.ExactJoin.$n"; done
    for n in extend positive nonpositive radius; do echo "#print axioms Dovetail.Stopping.$n"; done
    for n in gaps splitGap copy account limits reversal noReversal; do echo "#print axioms Client.Stop.$n"; done
    for n in basis bounds dates witness; do echo "#print axioms Client.SeamNames.$n"; done
    for n in budget pitch width mass; do echo "#print axioms Client.SeamSignal.$n"; done
    for n in least earlier splitGap shelf; do echo "#print axioms Client.SeamGaps.$n"; done
    for n in meter lifted visit charge; do echo "#print axioms Client.SeamString.$n"; done
    echo '#print axioms Client.SeamJoin.returns'
    for n in path side rate twice; do echo "#print axioms Client.AgainTen.$n"; done
    for n in outside touch visit repair; do echo "#print axioms Client.AgainSignal.$n"; done
    for n in previous first blind pooled; do echo "#print axioms Client.AgainDesk.$n"; done
    for n in pins station separate rival; do echo "#print axioms Client.AgainPins.$n"; done
    echo '#print axioms Client.AgainJoin.window'
    for n in ruler rank drop localStep tail quote mask; do echo "#print axioms Client.NearSheet.$n"; done
    for n in lead order rise back crest errors; do echo "#print axioms Client.NearIndex.$n"; done
    for n in slope fourth date peak scale retreat; do echo "#print axioms Client.NearScale.$n"; done
    for n in steps strip rounding bit rehearsal; do echo "#print axioms Client.NearPins.$n"; done
    echo '#print axioms Client.NearJoin.send'
    for n in slope exactPeak existsWinner bounds paid response paired lastPair window squared three; do echo "#print axioms Dovetail.CutPeak.$n"; done
    for n in rise close bounded location polynomial; do echo "#print axioms Client.Runge.$n"; done
    for n in retreat hundredth; do echo "#print axioms Client.Packet.$n"; done
    for n in Fits Can Ends Reversal band accept doubled keep lost unchanged pair triple single Shift EitherCut translate twoEnds enough firstCut block; do echo "#print axioms Dovetail.Commission.$n"; done
    for n in difference balance bound; do echo "#print axioms Client.CutString.$n"; done
    for n in cubic receipts late fee; do echo "#print axioms Client.CutOrder.$n"; done
    for n in account three frequency; do echo "#print axioms Client.CutSum.$n"; done
    for n in fold rates trial remainder peak; do echo "#print axioms Client.CutScale.$n"; done
    echo '#print axioms Client.CutJoin.winner'
    for n in pencil change blocks; do echo "#print axioms Client.Diary.$n"; done
    for n in centre largest; do echo "#print axioms Client.MarkFile.$n"; done
    for n in residual transfer; do echo "#print axioms Client.GridLabel.$n"; done
    for n in rulers entry bill table classes extension; do echo "#print axioms Client.MarkBill.$n"; done
    echo '#print axioms Client.Turnpike.cut'
    for n in parity factor centre change window; do echo "#print axioms Client.SignSlip.$n"; done
    for n in contrast signed precision change window; do echo "#print axioms Client.GaugeSlip.$n"; done
    for n in crossing opening marks factors change window; do echo "#print axioms Client.OrderSlip.$n"; done
    for n in reserve lastPiece gap share marked readShare stages byTail change window; do echo "#print axioms Client.CutSlip.$n"; done
    for n in window; do echo "#print axioms Client.FourSlips.$n"; done
    for n in chord remainder equalSteps actualLength endpoint whole clearance agrees last atOne atEvent productSign squareOrder bounds; do echo "#print axioms Dovetail.Lantern.$n"; done
    for n in replies slips account correction mirror accumulated witch rate nine ticket string writeBit; do echo "#print axioms Client.Lantern.$n"; done
    for n in unique expand bezout available; do echo "#print axioms Dovetail.TwoReadings.$n"; done
    for n in coordinate difference cyclic minor old halves recover twoReplies; do echo "#print axioms Client.Halves.$n"; done
    for n in readings nearest price reprice triple bend shared ratio; do echo "#print axioms Client.Fifth.$n"; done
    for n in determinant shear counterfeit factor price column receipt; do echo "#print axioms Client.Rulers.$n"; done
    for n in price diagonal synchronized thresholds; do echo "#print axioms Client.Join.$n"; done
    for n in axis_iff unused_if_strict active_criterion lift_active precision_unused; do echo "#print axioms Dovetail.ActiveRows.$n"; done
    for n in noPrecision equality next tight padded; do echo "#print axioms Client.ActiveRows.$n"; done
    for n in found_iff accepted eventually change_schedule universal conditional paired; do echo "#print axioms Dovetail.Certificate.$n"; done
    for n in sound same_truth one_bit identical_prefix; do echo "#print axioms Client.Release.$n"; done
    for n in sublist combine lower cut; do echo "#print axioms Dovetail.Deletion.$n"; done
    echo '#print axioms Client.ZeroEditor.atMost'
    for n in bend scored replay square; do echo "#print axioms Dovetail.Connections.$n"; done
    for n in noDirection oneMore compare; do echo "#print axioms Client.Connections.$n"; done
    for n in reaches area cutoff; do echo "#print axioms Dovetail.Depth.$n"; done
    for n in east same blocked receipts; do echo "#print axioms Client.Depth.$n"; done
    for n in through failure recover; do echo "#print axioms Dovetail.Meeting.$n"; done
    for n in moving latest twelve twice; do echo "#print axioms Client.Meeting.$n"; done
    for n in balance additiveError vertical telescope path backwards; do echo "#print axioms Dovetail.Diagonals.$n"; done
    for n in rectangle terminal fromLeaves; do echo "#print axioms Client.Diagonals.$n"; done
    for n in sufficient distinguish replay run; do echo "#print axioms Dovetail.AfterReading.$n"; done
    for n in eastOnly losesNorth overwrite losesBranch branch; do echo "#print axioms Client.AfterReading.$n"; done
    for n in keeps_integer even midpoint enough; do echo "#print axioms Dovetail.RoundOdd.$n"; done
    for n in at31 losesSide losesNearest walk; do echo "#print axioms Client.RoundOdd.$n"; done
    for n in size width total terminal affordable; do echo "#print axioms Dovetail.SignRows.$n"; done
    for n in instruction three repeated; do echo "#print axioms Client.SignRows.$n"; done
    for n in pair upper; do echo "#print axioms Dovetail.GramError.$n"; done
    echo '#print axioms Client.GramError.eight'
    for n in recover six contrast; do echo "#print axioms Dovetail.GramTests.$n"; done
    for n in both defect onLine; do echo "#print axioms Client.GramTests.$n"; done
    for n in reaches depth shift; do echo "#print axioms Dovetail.ThirdDirection.$n"; done
    echo '#print axioms ThirdDirection.margin'
    for n in uniform adjacent; do echo "#print axioms Dovetail.Origin.$n"; done
    for n in bound vanishes; do echo "#print axioms Dovetail.CommonEstimate.$n"; done
    for n in mem_candidates unique_of_loss_one bounds of_reading stable; do echo "#print axioms Dovetail.VisibleDimension.$n"; done
    for n in mem_replies times_double forget double_iff exact_of_killed; do echo "#print axioms Dovetail.LocalCosets.$n"; done
    for n in factor other_other same_residual gap_sq root_of_gap intersections; do echo "#print axioms Dovetail.ResidualChord.$n"; done
    for n in product_append transfer product_weighted locate product_add onGenerators; do echo "#print axioms Dovetail.LocalSigns.$n"; done
    for n in Attains.project exact_iff Decoder.correct Decoder.extend; do echo "#print axioms Dovetail.JointImage.$n"; done
    for n in mem_survivors detects_perm sole_iff_indispensable detects_prune; do echo "#print axioms Dovetail.VanishingTests.$n"; done
    for n in necessary criterion pair at_visit; do echo "#print axioms Dovetail.Exchange.$n"; done
    for n in back apart replay loses hidden two_visits first_three; do echo "#print axioms Client.Exchange.$n"; done
    for n in Learns.not_before on_receipt issuer cross before; do echo "#print axioms Dovetail.Request.$n"; done
    for n in valid first_notice works already alone signed_call signed_request opening two_inputs; do echo "#print axioms Client.Request.$n"; done
    for n in criterion same_rivals clear; do echo "#print axioms Dovetail.Interchange.$n"; done
    for n in replace image read_difference exchange separately together no_halves; do echo "#print axioms Client.Interchange.$n"; done
    for n in check_iff merge_iff keep_iff realize recover separate; do echo "#print axioms Dovetail.Promises.$n"; done
    for n in diagonal needs_four read odd_multiple abscissa same_point keep273 keep3003 need13 before13; do echo "#print axioms Client.Promises.$n"; done
    for n in spent all_writers; do echo "#print axioms Dovetail.Anonymous.$n"; done
    for n in realize unnamed three owes; do echo "#print axioms Client.Anonymous.$n"; done
    for n in criterion opposite rectangle must_tell; do echo "#print axioms Dovetail.JointMoves.$n"; done
    for n in walk law realize restore permitted rivals handoff common keep47 invisible together missed repair; do echo "#print axioms Client.JointMoves.$n"; done
    for n in capacity criterion recover; do echo "#print axioms Dovetail.PublicHints.$n"; done
    for n in eight no_four change transport prepared unprepared follow opposite fill three; do echo "#print axioms Client.PublicHints.$n"; done
    for n in before_implies_after before_iff_of_agreement before_iff_of_reading before_iff_of_injective no_common_of_separated local_of_projection; do
        echo "#print axioms Dovetail.Continuation.$n"
    done
    for n in above chain; do echo "#print axioms Dovetail.$n"; done
    for n in noCross fromContact meeting crossing synchronize fromSafe toContact chase approximate fixed_iff protect equal_iff; do
        echo "#print axioms Dovetail.Reports.$n"
    done
    echo '#print axioms Dovetail.Reader.finiteUse'
    echo '#print axioms Dovetail.Reader.jointUse'
    echo '#print axioms Dovetail.Reader.noYes'
    echo '#print axioms Dovetail.Reader.obstructionByStage'
    for n in finite certifies_iff transfer; do echo "#print axioms Dovetail.Recognition.$n"; done
    for n in identifies noGap; do echo "#print axioms Delayed.$n"; done
    for n in signed_slack signed_progress signed_close; do echo "#print axioms Dovetail.Reports.$n"; done
    echo '#print axioms oneShort'
    for n in online learns interval forced; do echo "#print axioms Dovetail.Revision.$n"; done
    for n in within robust extend compatible transfer; do echo "#print axioms Dovetail.Signs.$n"; done
    for n in reversal spend; do echo "#print axioms CommonSigns.$n"; done
    for n in square zero_iff ambiguous; do echo "#print axioms Dovetail.Unsigned.$n"; done
    for n in two three; do echo "#print axioms LaterReports.$n"; done
    echo '#print axioms Mixed.oneFoil'
    echo '#print axioms Mixed.obstruction'
    for n in named common noStage settles; do echo "#print axioms Appointments.$n"; done
    echo '#print axioms atStop'
    echo '#print axioms allInputs'
    echo '#print axioms lateChange'
    echo '#print axioms hidden'
    echo '#print axioms bothShort'
} > "$audit/Audit.lean"
lake env lean "$audit/Audit.lean" > "$audit/out" || { cat "$audit/out"; exit 1; }
cat "$audit/out"
if grep -q 'sorryAx' "$audit/out"; then exit 1; fi
# Replay the new users' programs. S.lean is the example printed in the paper.
for example in reports/sol-15/work/*.lean; do lake env lean "$example"; done
python3 -m unittest discover -s experiments -v
for name in walk curves reader controls; do python3 "experiments/$name.py"; done
for name in small companions four five dated389; do
    record="notes/$name-run.txt"
    if [ "$name" = small ]; then record=notes/first-run.txt; fi
    if [ "$name" = dated389 ]; then record=notes/389-run.txt; fi
    python3 "experiments/$name.py" > "$audit/small"
    cat "$audit/small"
    diff -u "$record" "$audit/small"
done
./scripts/read --check
