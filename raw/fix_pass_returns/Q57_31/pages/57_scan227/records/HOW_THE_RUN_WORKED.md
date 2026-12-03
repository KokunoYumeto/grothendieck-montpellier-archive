# How the run worked: Q57_31_57_227

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_31_57_227

Page: cote 57, scan 227. Written by tools/done.py from out/progress.log, 2026-12-03 15:43:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:57 UTC  PLACES  places=8 pictures=9 his=0 placed_by_map=16
2026-12-03 15:37:58 UTC  CROP  P03 P03_c01.jpg scan_box=531,529,669,592 size=700x320
2026-12-03 15:37:59 UTC  CROP  P06 P06_c01.jpg scan_box=630,666,1034,746 size=700x139
2026-12-03 15:37:59 UTC  CROP  P06 P06_c02.jpg scan_box=1040,671,1407,790 size=700x227
2026-12-03 15:37:59 UTC  CROP  P06 P06_c03.jpg scan_box=633,738,1081,820 size=700x128
2026-12-03 15:37:59 UTC  CROP  P07 P07_c01.jpg scan_box=720,881,914,963 size=700x296
2026-12-03 15:38:00 UTC  CROP  P07 P07_c02.jpg scan_box=940,870,1238,960 size=700x211
2026-12-03 15:38:00 UTC  CROP  P08 P08_c01.jpg scan_box=867,1025,1081,1110 size=700x278
2026-12-03 15:38:00 UTC  CROP  P11 P11_c01.jpg scan_box=1075,1226,1344,1314 size=700x229
2026-12-03 15:38:00 UTC  CROP  P14 P14_c01.jpg scan_box=975,1625,1225,1703 size=700x218
2026-12-03 15:38:01 UTC  CROP  P15 P15_c01.jpg scan_box=506,1765,594,1833 size=700x541
2026-12-03 15:38:01 UTC  CROP  P16 P16_c01.jpg scan_box=716,1836,1102,1931 size=700x172
2026-12-03 15:38:01 UTC  CROP  X01 X01_c01.jpg scan_box=348,605,458,658 size=700x337 on=G03
2026-12-03 15:38:42 UTC  CROP  P06 P06_c04.jpg scan_box=701,684,779,788 size=525x700
2026-12-03 15:38:43 UTC  CROP  P06 P06_c05.jpg scan_box=867,671,1012,746 size=700x362
2026-12-03 15:39:30 UTC  READINGS  places=8 letters=16 seen_sha256=401bfab7870f62ade68815f9b167911d666b6f495087f99c20f4c5e0f03157f1
2026-12-03 15:42:37 UTC  APPLY  places=8 changed=2 page_sha256=2dd5dfd14fc4bad3c01901a325076c6d1b2191e18723a9be6c689f58195f1de9 answers_sha256=5f8b655a6ecb1fe3693813d8a5cb8489c046a929a3b073034ec2245102ba4421 unknown_commands=0
2026-12-03 15:42:37 UTC  DONE  all conditions hold
2026-12-03 15:43:48 UTC  DONE  all conditions hold
```
