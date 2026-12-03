# How the run worked: Q157x1_37_157-1_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_37_157-1_187

Page: cote 157-1, scan 187. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:27 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=23
2026-12-03 15:26:23 UTC  CROP  P03 P03_c01.jpg scan_box=1309,143,1462,210 size=700x307
2026-12-03 15:26:23 UTC  CROP  P07 P07_c01.jpg scan_box=780,641,985,728 size=700x297
2026-12-03 15:26:23 UTC  CROP  P10 P10_c01.jpg scan_box=1304,682,1615,773 size=700x205
2026-12-03 15:26:23 UTC  CROP  P13 P13_c01.jpg scan_box=438,1062,526,1137 size=700x597
2026-12-03 15:26:24 UTC  CROP  P13 P13_c02.jpg scan_box=515,1050,681,1125 size=700x316
2026-12-03 15:26:24 UTC  CROP  P17 P17_c01.jpg scan_box=1423,1625,1676,1707 size=700x227
2026-12-03 15:26:24 UTC  CROP  P21 P21_c01.jpg scan_box=393,2179,936,2299 size=700x155
2026-12-03 15:26:25 UTC  CROP  P22 P22_c01.jpg scan_box=1456,2161,1624,2262 size=700x421
2026-12-03 15:26:25 UTC  CROP  P23 P23_c01.jpg scan_box=691,2263,932,2356 size=700x270
2026-12-03 15:26:25 UTC  CROP  P23 P23_c02.jpg scan_box=1057,2261,1239,2356 size=700x365
2026-12-03 15:28:01 UTC  READINGS  places=8 letters=8 seen_sha256=f8a3b5c9378b66db63e860d7e18e54095ca4ffde9c667138354b494ae377e402
2026-12-03 15:29:38 UTC  CROP-REFUSED  P23 used=10 cap=10
2026-12-03 15:31:03 UTC  APPLY  places=8 changed=8 page_sha256=b407d4b00c53b64f4f601fc85de79811c14fecc304b1e56eae5310120c69c1f5 answers_sha256=a260970eb6786175f12b967de2838aae6117c7ced41daad2334fa5d968f42366 unknown_commands=0
2026-12-03 15:31:03 UTC  DONE  all conditions hold
```
