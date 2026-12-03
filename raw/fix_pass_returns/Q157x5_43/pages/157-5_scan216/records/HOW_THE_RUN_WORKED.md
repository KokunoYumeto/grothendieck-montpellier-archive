# How the run worked: Q157x5_43_157-5_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_43_157-5_216

Page: cote 157-5, scan 216. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:35 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=16
2026-12-03 15:28:28 UTC  CROP  P01 P01_c01.jpg scan_box=1033,116,1314,200 size=700x209
2026-12-03 15:28:28 UTC  CROP  P07 P07_c01.jpg scan_box=1120,905,1233,994 size=700x551
2026-12-03 15:28:28 UTC  CROP  P08 P08_c01.jpg scan_box=683,1051,1193,1184 size=700x183
2026-12-03 15:28:28 UTC  CROP  P11 P11_c01.jpg scan_box=272,1354,436,1450 size=700x410
2026-12-03 15:28:29 UTC  CROP  P14 P14_c01.jpg scan_box=383,2090,871,2176 size=700x123
2026-12-03 15:28:29 UTC  CROP  P14 P14_c02.jpg scan_box=647,2135,854,2191 size=700x189
2026-12-03 15:28:29 UTC  CROP  X01 X01_c01.jpg scan_box=1430,2144,1649,2226 size=700x262 on=G04
2026-12-03 15:28:59 UTC  READINGS  places=5 letters=5 seen_sha256=ada796f0fd4c50c26cc6cec45e3e0f3bb340955eeb565a6521d269e967d7915f
2026-12-03 15:29:26 UTC  CROP  P07 P07_c02.jpg scan_box=1133,918,1357,994 size=700x238
2026-12-03 15:30:38 UTC  APPLY  places=5 changed=6 page_sha256=56bed0a21fb20a6a2e6436b0c1541ba5e069080ae45a3fb3348801b83bb9d2cc answers_sha256=9d342dad437f77a40d535983771c92103eb5abc6e450b02c6419e434bde584a5 unknown_commands=0
2026-12-03 15:30:38 UTC  DONE  all conditions hold
```
