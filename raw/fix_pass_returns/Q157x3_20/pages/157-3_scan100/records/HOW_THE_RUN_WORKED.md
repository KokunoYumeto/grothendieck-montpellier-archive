# How the run worked: Q157x3_20_157-3_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_20_157-3_100

Page: cote 157-3, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:48 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=22
2026-12-03 15:46:41 UTC  CROP  P01 P01_c01.jpg scan_box=1360,97,1564,193 size=700x329
2026-12-03 15:46:42 UTC  CROP  P05 P05_c01.jpg scan_box=254,497,548,599 size=700x243
2026-12-03 15:46:42 UTC  CROP  P08 P08_c01.jpg scan_box=255,936,353,1035 size=693x700
2026-12-03 15:46:42 UTC  CROP  P10 P10_c01.jpg scan_box=948,862,1191,944 size=700x236
2026-12-03 15:46:42 UTC  CROP  P18 P18_c01.jpg scan_box=1137,1548,1548,1662 size=700x194
2026-12-03 15:46:42 UTC  CROP  P20 P20_c01.jpg scan_box=393,1842,602,1923 size=700x271
2026-12-03 15:46:43 UTC  CROP  P22 P22_c01.jpg scan_box=879,2058,1276,2222 size=700x289
2026-12-03 15:47:44 UTC  READINGS  places=7 letters=7 seen_sha256=adad188ca3eb810ce09f03003bcc65a387015837ac5e849f4cf5f480998ac461
2026-12-03 15:48:28 UTC  CROP  P22 P22_c02.jpg scan_box=731,2184,991,2329 size=700x390
2026-12-03 15:49:20 UTC  APPLY  places=7 changed=7 page_sha256=09b796943d0dac643605cd1f5f1e9dc62bc42ecbad1fc1388957eaef6d879168 answers_sha256=07aa9e71be1d7f0c9ec77419c887c464f205de74121905b1e32e9006235de829 unknown_commands=0
2026-12-03 15:49:20 UTC  DONE  all conditions hold
2026-12-03 15:55:12 UTC  DONE  all conditions hold
```
