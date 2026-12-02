# How the run worked: Q91_18_91_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_18_91_140

Page: cote 91, scan 140. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:00 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=7
2026-12-02 11:50:58 UTC  CROP  P01 P01_c01.jpg scan_box=805,85,1354,188 size=700x131
2026-12-02 11:50:58 UTC  CROP  P02 P02_c01.jpg scan_box=22,278,432,413 size=700x230 on=page.jpg
2026-12-02 11:50:58 UTC  CROP  P03 P03_c01.jpg scan_box=886,552,1035,658 size=700x498
2026-12-02 11:50:58 UTC  CROP  P03 P03_c02.jpg scan_box=1216,545,1460,659 size=700x327
2026-12-02 11:50:58 UTC  CROP  P04 P04_c01.jpg scan_box=982,842,1120,927 size=700x431
2026-12-02 11:50:59 UTC  CROP  P05 P05_c01.jpg scan_box=1218,955,1334,1028 size=700x441
2026-12-02 11:50:59 UTC  CROP  P06 P06_c01.jpg scan_box=187,1108,835,1224 size=700x125
2026-12-02 11:50:59 UTC  CROP  P06 P06_c02.jpg scan_box=540,1249,1191,1363 size=700x123
2026-12-02 11:50:59 UTC  CROP  P07 P07_c01.jpg scan_box=344,1519,472,1645 size=700x689
2026-12-02 11:50:59 UTC  CROP  P07 P07_c02.jpg scan_box=237,1675,732,1800 size=700x177
2026-12-02 11:50:59 UTC  CROP  P07 P07_c03.jpg scan_box=790,1672,1077,1784 size=700x273
2026-12-02 11:52:29 UTC  READINGS  places=7 letters=14 seen_sha256=ab1045d00a1e6ac535c95063f0b5166268110d35fd5797957395063b6acf3236
2026-12-02 11:55:45 UTC  APPLY  places=7 changed=5 page_sha256=d64c995a4675b18964dc1d91f661300b651011ccdb8ef1cc70dda41534f6e80f answers_sha256=bf100226e8080075942f0867622ab4567dcba47ef1bf3b6c2697c4ecfab07274 unknown_commands=0
2026-12-02 11:55:45 UTC  DONE  all conditions hold
2026-12-02 12:13:39 UTC  DONE  all conditions hold
```
