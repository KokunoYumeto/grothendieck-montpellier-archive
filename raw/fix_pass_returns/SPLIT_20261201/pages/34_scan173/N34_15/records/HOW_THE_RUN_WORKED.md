# How the run worked: N34_15_34_173

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_15_34_173

Page: cote 34, scan 173. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:57:14 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=12
2026-12-01 17:58:12 UTC  CROP  P02 P02_c01.jpg scan_box=995,167,1411,232 size=700x109
2026-12-01 17:58:12 UTC  CROP  P03 P03_c01.jpg scan_box=295,249,395,322 size=700x511
2026-12-01 17:58:13 UTC  CROP  P05 P05_c01.jpg scan_box=222,315,325,408 size=700x632
2026-12-01 17:58:13 UTC  CROP  P06 P06_c01.jpg scan_box=318,326,464,394 size=700x326
2026-12-01 17:58:13 UTC  CROP  P09 P09_c01.jpg scan_box=382,398,730,465 size=700x135
2026-12-01 17:58:14 UTC  CROP  P10 P10_c01.jpg scan_box=619,519,728,592 size=700x469
2026-12-01 17:58:14 UTC  CROP  P12 P12_c01.jpg scan_box=1334,651,1642,743 size=700x209
2026-12-01 17:58:14 UTC  CROP  P15 P15_c01.jpg scan_box=900,846,1144,923 size=700x221
2026-12-01 17:58:15 UTC  CROP  P18 P18_c01.jpg scan_box=1265,966,1547,1069 size=700x256
2026-12-01 17:58:15 UTC  CROP  P19 P19_c01.jpg scan_box=562,1091,946,1194 size=700x188
2026-12-01 17:58:15 UTC  CROP  P19 P19_c02.jpg scan_box=1127,1060,1436,1152 size=700x208
2026-12-01 17:58:15 UTC  CROP  P08 P08_c01.jpg scan_box=1432,294,1657,380 size=700x268
2026-12-01 17:59:17 UTC  READINGS  places=10 letters=20 seen_sha256=d353590ecdefece31af4d969992688ff403af6ac64d7707cdb4c9335331583fd
2026-12-01 18:00:06 UTC  CROP  P02 P02_c02.jpg scan_box=615,167,1048,241 size=700x120
2026-12-01 18:01:54 UTC  APPLY  places=10 changed=7 page_sha256=ac165d7ae96e6f07678b7d56018eb1fe586841e9cd724e6f4c4564659076f8b4 answers_sha256=712784ae28837de294a72f0f2e0b5c20b6805c1559c7582f206755610a55e833 unknown_commands=0
2026-12-01 18:01:54 UTC  DONE  all conditions hold
2026-12-01 18:09:41 UTC  DONE  all conditions hold
```
