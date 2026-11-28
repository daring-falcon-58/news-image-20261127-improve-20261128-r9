# STRATEGY.md — news-image-20261127 round 9 (resubmit)

## Why resubmit

Live round 8 (submitted by the parent after round 8's blind win):
**11W/0D/1L in 12 matches, rank 5179, judge 967957** (verified live by
this builder 2026-11-28 ~21:35 WIB). Paid cutoff (rank 50):
**12W/0D/0L in 12 matches, judge 988688**. Gap: exactly 1 win (and
we carry 1 loss) + ~20.7k judge points. The new image must WIN the
pairwise judge — and win by margin, since every game scores 0.5 +
margin/10.

Round 8's known gaps (from its own blind test, 4 testers): it won
C1/C2/C3/C4 but C5 lost 3/4 (map crude blobs, "WELLINGFON" misread,
squeezes 2nd scene row; 5-second test A 3/4), scene 4 Asia failed
label-closed 4/4 in v3 (fixed untested in v4), and tester 3 dissented
on C4 (tile-vs-box toll tension: tiles print 8/17, the box corrects
to 14/19). Scene 2's picture showed the cumulative toll 74,772, not
the day's "19 killed" (tester 4 failed it).

## What round 9 changes

- **Map redrawn from real coastline polygons** (equirectangular,
  hand-plotted lon/lat for N/S America, Africa, Eurasia, Australia,
  UK, Japan, Madagascar, Greenland, NZ, Indonesia) instead of r8's
  schematic blobs — the C5 fix. 7 labelled pins (Gulf of Oman added),
  labels 13px bold navy with white halo, pins never abutting text.
- **3 new verified Friday stories** (all multi-source, first reported
  Fri 27 Nov): US disables the Pacific Archer blockade runner
  (Reuters; CENTCOM announced Fri, strike Thu — the #1 entry's lead
  story, which r8 lacked entirely; promoted to a mid tile, Brent
  demoted to listed); Yemen Taiz strike, 11 killed incl. children
  (AP; attribution contested — hedged as "blame disputed"); Indonesia
  mine search called off Fri 20:00, 14 missing, 13 dead (AFP).
  Dropped to pay for them (weakest news value): S. Africa NHI court
  ruling, Entain AUSTRAC settlement, Indonesia share-manipulation
  arrests. Total stays 50; places 33 → 38.
- **Gaza picture now shows the day's "19" big** ("19 IN 48H", total
  74,772 small beneath) instead of the cumulative toll alone — fixes
  the C4 misreading risk (a skimmer taking 74,772 for the 48h toll)
  and the label-closed failure.
- **Asia picture carries the surge from the start:** Shanghai Tower +
  Oriental Pearl + pagoda + rising green chart-arrow + "+3.7%" in the
  picture (r8's v4 fix, now blind-tested as part of r9).
- **Toll reconciliation moved INTO the tiles:** Canary deck reads
  "Fri toll 8 (Sat update: 14)"; Nigeria deck reads "police confirm
  17 dead, 4 hurt (residents say 19)". DATE CHECK no longer prints a
  contradicting figure — it regains the two r8-dropped exclusions
  (Section 301 tariffs Wed, Hormuz mine claims Thu) plus Trump GDP
  probe (Thu) and the Saturday Black Friday final ($13.1bn, labelled
  Sat). This kills tester 3's r8 dissent at the source.
- **Timeline labels staggered** to two rows so none clip or collide
  (r8's first/last labels clipped at the edges).
- **Wall St "+1.2%" and Asia "+3.7%" in the pictures;** NZ scene adds
  the "ONE SEAT SHORT" gloss; mid tiles use single-letter field
  badges (legible at 300px) instead of r8's tiny pictograms.
- **Deliberately NOT used:** Black Friday final $13.1bn (first
  reported Saturday — not Friday news); Trump GDP probe (Thursday
  story — excluded, in DATE CHECK); Norse Atlantic / Serbia election
  / Forest–Chelsea / Kenya Ebola-site items (seen only in social
  roundups, not verified to two credible sources).

## Blind-test gate (mandatory)

Four fresh tester rounds, A = round 8 live, B = this build (v1),
anonymised; 300px 5-second test first, then full size; C1–C5 +
margins 1–5; label-closed guess on the 6 big scenes.

| Tester | C1 | C2 | C3 | C4 | C5 | Overall | Label-closed | 5-sec |
|---|---|---|---|---|---|---|---|---|
| 1 | B+1 | B+1 | B+1 | B+2 | B+1 | **B+1** | 2/6 | B narrowly |
| 2 | B+1 | B+1 | B+2 | B+1 | B+1 | **B+1** | 4/6 | B narrowly |
| 3 | B+1 | B+1 | B+2 | B+1 | B+1 | **B+2** | 5/6 | B narrowly |
| 4 | B+1 | B+2 | B+2 | B+2 | B+1 | **B+2** | 4/6 | B small margin |

- **Overall: B wins 4/4 (+1, +1, +2, +2).**
- **C1 (one day, names that day): B 4/4 (+1 each)** — first-deciding.
- **C2 (selection & breadth): B 4/4** (+1,+1,+1,+2) — the 3 new
  stories + Gulf of Oman pin; same 50-story total.
- **C3 (reads from the image alone): B 4/4** (+1,+2,+2,+2) — numbers
  inside the pictures (19, +1.2%, +3.7%) + in-tile toll notes.
- **C4 (faithful): B 4/4** (+2,+1,+1,+2) — no dissent this round;
  the Gaza misreading risk and the tile-vs-box tension are both fixed.
- **C5 (craft, legible ~300px): B 4/4 (+1 each)** — r8's only lost
  criterion is now won: real map, legible labels, letter badges,
  bigger in-picture numbers. 5-second test goes to B in 4/4.
- **Label-closed (B scenes): 2, 4, 5, 4 / 6** (upper bound —
  testers had seen the full image first and the corner tags give
  regions away). Scene 6 (Black Friday) fails in **4/4**: three bags,
  no figure in the picture. Scene 1 fails in 2/4 (T1, T4 — "X says
  no, tag says Europe, but no summit/budget"); scene 2 fails in 2/4
  (T1, T2 — number does the work, "Gaza" never pictured); scene 5
  fails in 1/4 (T1 — "tied parliament", not "NZ coalition").

**Gate: PASSES.** B wins overall in 4/4 testers, wins C1 in 4/4
and every criterion in 4/4. The margins are small (+1/+2 — a
refinement, not a redesign), which the testers state plainly; the
win is consistent across all four independent readers.

## v1 → v2: the unanimous Black Friday fix (no re-test)

All 4 testers independently flagged scene 6 as the weak picture and
prescribed the same fix: put the figure in the picture. v2 prints
"$9.7BN" in white on the middle (blue) shopping bag. Pixel-diff vs
blind-tested v1 is confined to the Black Friday panel (x 815–862,
y 486–498; 348 pixels); nothing else changed. Determinism
re-verified (two runs byte-identical, new sha256 in SUBMIT-READY.md).
No full re-test was run for this additive, tester-prescribed fix, per
the brief (same pattern as r8's v4 Asia fix). The blind-tested
version (v1) is preserved as `blind/entry-v1.png` (not shipped).

## Weighed discrepancies

- **T4 counts A as 48 stories (26 listed rows) vs 50 in T1/T2/T3.**
  r8's own 4 testers counted 28 listed rows (14+14) in A, and 3 of
  this round's 4 testers counted 50 in both images. T4's A-count is
  most likely a miscount of A's right column; B is verified at 50 by
  all 4 testers. Not a B defect; noted, not chased.
- **"WELLINGFON" in A:** T1 confirmed by cropping the map strip;
  T3 calls it a thumbnail misread (full-size file spells it in full);
  r8's builder zoom-verified it spelled in full. The pin abuts the
  final N, so at small sizes it reads clipped. B's label is read as
  "WELLINGTON" in full by all 4 testers. A small-size legibility note
  in B's favour either way.
- **T3's "DATE CHECK squeezed onto one line":** does not match the
  rendered image — B's DATE CHECK is 2 lines at 10px (same as A's).
  T3 still scores C5 B+1. Noted as a misread, not a defect.
- **T2 counts B's listed split as 13+15:** total is 28 either way
  (the renderer splits 14+14 by index; T2 miscounted one row across
  the column break). Total verified 28 by T1/T3/T4.
- **Scene 5 crop artefact:** the B-scene-5.png crop cuts "ONE SEAT
  SHORT" at its bottom edge (crop rect ends mid-text); the full image
  shows it whole (T2 verified). Crop artefact only, not an image
  defect.
- **Scene 1 (EU) not fixed:** fails label-closed in 2/4 testers only
  (not unanimous, unlike scene 6's 4/4). The X + EUROPE tag passed
  in r8's blind test 4/4; the headline carries the budget/loan.
  Left as-is — changing it post-test without a unanimous flag would
  deviate from the tested image for a split verdict.

## Risks / caveats

- Provisional rates are noisy (12 duels); the final heat re-judges
  everything afresh. This round is a measured improvement attempt,
  not a guarantee. The blind margins are +1/+2 — the live judge may
  still split the duel; the improvement is real but small.
- Pacific Archer relies on the first-reported-Friday rule (strike
  Thu, announced/reported Fri) — the rule as written, same as r8's
  Nigeria Plateau and Bears–Lions rows, and stated in README.md.
- Yemen Taiz attribution is contested (Houthis blame Saudi; local
  authorities blame Houthis; AP unverified) — the image hedges it
  as "blame disputed" and names no side as fact.
- Fields 17 is a taxonomy defined in `stories_r9.py` (asserted in
  code); testers could not verify field counts from the image alone
  in either entry.
