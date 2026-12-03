# How the run worked: Q157x1_34_157-1_175

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_34_157-1_175

Page: cote 157-1, scan 175. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:31 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=18
2026-12-03 15:42:49 UTC  CROP  P01 P01_c01.jpg scan_box=236,82,323,168 size=700x692
2026-12-03 15:42:50 UTC  CROP  P03 P03_c01.jpg scan_box=1343,275,1475,333 size=700x308
2026-12-03 15:42:50 UTC  CROP  P06 P06_c01.jpg scan_box=1081,924,1575,1037 size=700x160
2026-12-03 15:42:50 UTC  CROP  P08 P08_c01.jpg scan_box=783,979,1135,1109 size=700x259
2026-12-03 15:42:50 UTC  CROP  P09 P09_c01.jpg scan_box=1368,1098,1565,1189 size=700x323
2026-12-03 15:42:51 UTC  CROP  P10 P10_c01.jpg scan_box=509,1287,933,1419 size=700x218
2026-12-03 15:42:51 UTC  CROP  P15 P15_c01.jpg scan_box=340,1761,507,1862 size=700x423
2026-12-03 15:42:51 UTC  CROP  P16 P16_c01.jpg scan_box=1079,1823,1283,1902 size=700x271
2026-12-03 15:42:51 UTC  CROP  P17 P17_c01.jpg scan_box=924,1933,1296,2023 size=700x169 on=G06
2026-12-03 15:42:51 UTC  CROP  P18 P18_c01.jpg scan_box=1100,2063,1304,2227 size=700x563 on=G06
2026-12-03 15:42:52 UTC  CROP  X01 X01_c01.jpg scan_box=450,1560,522,1617 size=700x554 on=G05
2026-12-03 15:44:45 UTC  READINGS  places=9 letters=9 seen_sha256=1b1e4ba7f431d33a49b0e94f6447999ac5b5aadbb619a1e5f6955edfa2f4d5e6
2026-12-03 15:48:22 UTC  CROP  X02 X02_c01.jpg scan_box=1080,2045,1395,2255 size=700x467 on=G06
2026-12-03 15:50:26 UTC  APPLY  places=9 changed=8 page_sha256=8dd1e41b4eb5b3a9d0b2eac3e19fd4dd3562bdf68166b1c046242eb035529813 answers_sha256=b5c2ca6831502f61559b344c32214bb1b12b8f656711c3edf723c3cc0ec99657 unknown_commands=0
2026-12-03 15:50:26 UTC  DONE  all conditions hold
2026-12-03 15:58:58 UTC  DONE  all conditions hold
```
