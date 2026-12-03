# How the run worked: Q157x4_08_157-4_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_08_157-4_038

Page: cote 157-4, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 17:16:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:14:21 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=23
2026-12-03 17:14:49 UTC  CROP  P05 P05_c01.jpg scan_box=949,623,1161,707 size=700x277
2026-12-03 17:14:49 UTC  CROP  P08 P08_c01.jpg scan_box=542,1174,844,1259 size=700x197
2026-12-03 17:14:49 UTC  CROP  P09 P09_c01.jpg scan_box=1243,1127,1327,1214 size=676x700
2026-12-03 17:14:49 UTC  CROP  P09 P09_c02.jpg scan_box=1015,1152,1191,1269 size=700x465
2026-12-03 17:14:49 UTC  CROP  P13 P13_c01.jpg scan_box=654,1718,825,1848 size=700x532
2026-12-03 17:14:50 UTC  CROP  P13 P13_c02.jpg scan_box=982,1689,1215,1833 size=700x433
2026-12-03 17:14:50 UTC  CROP  P14 P14_c01.jpg scan_box=381,1848,758,1952 size=700x193
2026-12-03 17:14:50 UTC  CROP  P20 P20_c01.jpg scan_box=293,2306,397,2337 size=700x209
2026-12-03 17:15:28 UTC  READINGS  places=6 letters=6 seen_sha256=a3b90e4d491f0d9ddaaa1a14aedb78f35c67db8bac612e43a58ce83c6649eaeb
2026-12-03 17:16:16 UTC  APPLY  places=6 changed=4 page_sha256=e413448144cc9f06703ca2a33ba28668e70b5324219973bd0f616e23062299fd answers_sha256=aab21dc15d05b7ba955d876eab9a246c2b43cb8609f26d8e282fc698c5886e86 unknown_commands=0
2026-12-03 17:16:16 UTC  DONE  all conditions hold
```
