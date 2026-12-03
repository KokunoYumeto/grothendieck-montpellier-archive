# How the run worked: Q157x4_19_157-4_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_19_157-4_095

Page: cote 157-4, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:00 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=26
2026-12-03 20:13:10 UTC  CROP  P01 P01_c01.jpg scan_box=784,16,947,95 size=700x339
2026-12-03 20:13:10 UTC  CROP  P02 P02_c01.jpg scan_box=205,96,677,279 size=700x271
2026-12-03 20:13:10 UTC  CROP  P02 P02_c02.jpg scan_box=660,80,1510,191 size=700x91
2026-12-03 20:13:10 UTC  CROP  P03 P03_c01.jpg scan_box=224,346,459,432 size=700x256
2026-12-03 20:13:11 UTC  CROP  P04 P04_c01.jpg scan_box=217,615,358,732 size=700x581
2026-12-03 20:13:11 UTC  CROP  P09 P09_c01.jpg scan_box=216,872,488,968 size=700x247
2026-12-03 20:13:11 UTC  CROP  P11 P11_c01.jpg scan_box=355,948,520,1063 size=700x488
2026-12-03 20:13:11 UTC  CROP  P12 P12_c01.jpg scan_box=918,938,1148,1039 size=700x307
2026-12-03 20:13:11 UTC  CROP  P20 P20_c01.jpg scan_box=221,1839,449,1977 size=700x424
2026-12-03 20:13:11 UTC  CROP  P24 P24_c01.jpg scan_box=512,2124,1165,2259 size=700x145
2026-12-03 20:13:11 UTC  CROP  P27 P27_c01.jpg scan_box=11,1893,375,2304 size=620x700 on=page.jpg
2026-12-03 20:13:11 UTC  CROP  P27 P27_c02.jpg scan_box=1147,1905,1666,2344 size=700x592 on=page.jpg
2026-12-03 20:13:26 UTC  READINGS  places=10 letters=10 seen_sha256=f3173d769964c17ca9b30118a579fd5e96bf8a1c3898a0f8d91cd3f2637e20d2
2026-12-03 20:13:32 UTC  CROP  P18 P18_c01.jpg scan_box=1118,1485,1628,1615 size=700x178 on=G04
2026-12-03 20:13:32 UTC  CROP  P06 P06_c01.jpg scan_box=325,565,871,695 size=700x167 on=G02
2026-12-03 20:14:10 UTC  APPLY  places=10 changed=3 page_sha256=5fd50b9768389e28fb1bc8234b1ff02823918dd1647de60bcf09c82486113720 answers_sha256=64b6f72eba653569f9941717deeae81ce69f57cc18512c6f5eadd032086ccabf unknown_commands=0
2026-12-03 20:14:10 UTC  DONE  all conditions hold
2026-12-03 20:16:50 UTC  DONE  all conditions hold
2026-12-03 20:17:52 UTC  DONE  all conditions hold
```
