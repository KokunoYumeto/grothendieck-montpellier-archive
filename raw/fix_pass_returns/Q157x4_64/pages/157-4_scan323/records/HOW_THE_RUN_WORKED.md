# How the run worked: Q157x4_64_157-4_323

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_64_157-4_323

Page: cote 157-4, scan 323. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:50 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=23
2026-12-03 16:06:05 UTC  CROP  P01 P01_c01.jpg scan_box=705,19,801,111 size=700x671
2026-12-03 16:06:06 UTC  CROP  P02 P02_c01.jpg scan_box=944,94,1043,148 size=700x382
2026-12-03 16:06:06 UTC  CROP  P03 P03_c01.jpg scan_box=627,168,739,243 size=700x469
2026-12-03 16:06:06 UTC  CROP  P04 P04_c01.jpg scan_box=377,248,653,348 size=700x254
2026-12-03 16:06:07 UTC  CROP  P04 P04_c02.jpg scan_box=808,216,1007,320 size=700x366
2026-12-03 16:06:07 UTC  CROP  P08 P08_c01.jpg scan_box=290,757,407,860 size=700x616
2026-12-03 16:06:07 UTC  CROP  P10 P10_c01.jpg scan_box=501,859,666,966 size=700x454
2026-12-03 16:06:07 UTC  CROP  P11 P11_c01.jpg scan_box=1164,771,1330,909 size=700x582
2026-12-03 16:06:08 UTC  CROP  P12 P12_c01.jpg scan_box=302,1098,475,1229 size=700x530
2026-12-03 16:06:08 UTC  CROP  P14 P14_c01.jpg scan_box=1042,964,1513,1107 size=700x213
2026-12-03 16:06:08 UTC  CROP  P21 P21_c01.jpg scan_box=938,1735,1260,1830 size=700x207
2026-12-03 16:06:08 UTC  CROP  P22 P22_c01.jpg scan_box=924,1767,1378,1942 size=700x270
2026-12-03 16:07:56 UTC  READINGS  places=11 letters=11 seen_sha256=c69704af9e60fec55476eac407d939cd937ce37cd4b047df5f9040b548a9f04a
2026-12-03 16:09:39 UTC  CROP  P12 P12_c02.jpg scan_box=379,1086,520,1189 size=700x511
2026-12-03 16:09:39 UTC  CROP  X01 X01_c01.jpg scan_box=299,2193,731,2341 size=700x240 on=page.jpg
2026-12-03 16:11:46 UTC  APPLY  places=11 changed=10 page_sha256=fceee104ec34125b3b77fc2289d04f271d09871ec6a20ae4aca5d41c024f64a2 answers_sha256=fee340f139bd3cea79272e639150880313b5a31ab639ff591b67959eb56c46ae unknown_commands=0
2026-12-03 16:11:46 UTC  DONE  all conditions hold
2026-12-03 16:12:11 UTC  DONE  all conditions hold
```
