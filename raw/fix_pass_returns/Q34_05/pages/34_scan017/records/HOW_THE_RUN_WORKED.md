# How the run worked: Q34_05_34_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_05_34_017

Page: cote 34, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:23 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=23
2026-12-02 12:40:29 UTC  CROP  P01 P01_c01.jpg scan_box=275,74,422,159 size=700x405
2026-12-02 12:40:30 UTC  CROP  P01 P01_c02.jpg scan_box=541,56,1080,201 size=700x188
2026-12-02 12:40:30 UTC  CROP  P02 P02_c01.jpg scan_box=1220,206,1527,427 size=700x504
2026-12-02 12:40:30 UTC  CROP  P03 P03_c01.jpg scan_box=288,738,394,819 size=700x535
2026-12-02 12:40:30 UTC  CROP  P04 P04_c01.jpg scan_box=842,713,1067,789 size=700x236
2026-12-02 12:40:31 UTC  CROP  P05 P05_c01.jpg scan_box=1344,677,1542,764 size=700x308
2026-12-02 12:40:31 UTC  CROP  P06 P06_c01.jpg scan_box=1338,777,1429,859 size=700x631
2026-12-02 12:40:31 UTC  CROP  P07 P07_c01.jpg scan_box=319,913,425,994 size=700x535
2026-12-02 12:40:32 UTC  CROP  P08 P08_c01.jpg scan_box=867,879,1132,963 size=700x222
2026-12-02 12:40:32 UTC  CROP  P10 P10_c01.jpg scan_box=553,1062,627,1148 size=602x700
2026-12-02 12:40:32 UTC  CROP  P11 P11_c01.jpg scan_box=762,1034,986,1152 size=700x369
2026-12-02 12:40:33 UTC  CROP  P12 P12_c01.jpg scan_box=670,1123,855,1213 size=700x341
2026-12-02 12:40:33 UTC  CROP  P13 P13_c01.jpg scan_box=1300,1106,1443,1181 size=700x367
2026-12-02 12:40:33 UTC  CROP  P14 P14_c01.jpg scan_box=1280,1254,1421,1344 size=700x447
2026-12-02 12:40:33 UTC  CROP  P16 P16_c01.jpg scan_box=536,1487,677,1575 size=700x437
2026-12-02 12:40:34 UTC  CROP  P17 P17_c01.jpg scan_box=903,1474,1140,1554 size=700x236
2026-12-02 12:40:34 UTC  CROP  P20 P20_c01.jpg scan_box=302,1588,720,1675 size=700x146
2026-12-02 12:42:49 UTC  CROP  P01 P01_c03.jpg scan_box=1104,692,1291,783 size=700x341 on=G03
2026-12-02 12:43:18 UTC  READINGS  places=16 letters=32 seen_sha256=4f4d51e8fe36e48558ff5db1c58f023799f0f21684138535e278dd0cc704da23
2026-12-02 12:46:56 UTC  CROP  P13 P13_c02.jpg scan_box=1014,798,1122,864 size=700x428 on=G03
2026-12-02 12:49:11 UTC  APPLY  places=16 changed=9 page_sha256=f6ffea298d61bb1a4c8c206bfb46c9fc34b1226eeb69b4d6a34257a0340ea937 answers_sha256=96ed61b1fc4294900494144bd858942af369cf18665c5ae3a8f456620dcea7ad unknown_commands=0
2026-12-02 12:49:11 UTC  DONE  all conditions hold
2026-12-02 12:52:15 UTC  DONE  all conditions hold
```
