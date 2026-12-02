# How the run worked: Q64_04_64_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_04_64_146

Page: cote 64, scan 146. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:24:07 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-02 13:25:04 UTC  CROP  P02 P02_c01.jpg scan_box=277,268,465,337 size=700x257
2026-12-02 13:25:04 UTC  CROP  P03 P03_c01.jpg scan_box=606,324,724,410 size=700x510
2026-12-02 13:25:05 UTC  CROP  P04 P04_c01.jpg scan_box=615,604,761,656 size=700x249
2026-12-02 13:25:05 UTC  CROP  P06 P06_c01.jpg scan_box=1134,805,1220,862 size=700x464
2026-12-02 13:25:05 UTC  CROP  P07 P07_c01.jpg scan_box=1402,786,1570,889 size=700x429
2026-12-02 13:25:05 UTC  CROP  P08 P08_c01.jpg scan_box=293,1063,414,1151 size=700x509
2026-12-02 13:25:05 UTC  CROP  P09 P09_c01.jpg scan_box=617,1163,759,1264 size=700x498
2026-12-02 13:25:06 UTC  CROP  P11 P11_c01.jpg scan_box=1232,1253,1459,1340 size=700x268
2026-12-02 13:25:06 UTC  CROP  P15 P15_c01.jpg scan_box=609,1734,865,1815 size=700x221
2026-12-02 13:25:06 UTC  CROP  P15 P15_c02.jpg scan_box=976,1739,1243,1819 size=700x210
2026-12-02 13:25:06 UTC  CROP  P16 P16_c01.jpg scan_box=621,1915,953,2043 size=700x270
2026-12-02 13:25:06 UTC  CROP  P16 P16_c02.jpg scan_box=1232,1886,1668,1999 size=700x181
2026-12-02 13:25:06 UTC  CROP  P17 P17_c01.jpg scan_box=1300,2119,1464,2176 size=700x243
2026-12-02 13:25:07 UTC  CROP  P18 P18_c01.jpg scan_box=300,2207,611,2313 size=700x239
2026-12-02 13:25:07 UTC  CROP  P19 P19_c01.jpg scan_box=666,2202,973,2271 size=700x157
2026-12-02 13:25:07 UTC  CROP  P20 P20_c01.jpg scan_box=1282,2176,1369,2270 size=648x700
2026-12-02 13:26:49 UTC  CROP  X01 X01_c01.jpg scan_box=583,1660,722,1721 size=700x307 on=G03
2026-12-02 13:26:49 UTC  CROP  X02 X02_c01.jpg scan_box=1225,2187,1339,2244 size=700x350 on=G04
2026-12-02 13:28:45 UTC  READINGS  places=13 letters=25 seen_sha256=1b016ee285aca0eface833f99cd69517302335a5e1e5a5c53c30a6eabb6e4fbe
2026-12-02 13:38:46 UTC  APPLY  places=13 changed=8 page_sha256=e3c77a14d0e4cc25f47bf6348e086239cef549f5b0f6316c6bd93785fc4aa185 answers_sha256=a2aacfc9a1063f32769b1edbdeaaa370abeb349e30751cc52ccff05c46dfffa7 unknown_commands=0
2026-12-02 13:38:46 UTC  DONE  all conditions hold
2026-12-02 13:40:36 UTC  APPLY  places=13 changed=8 page_sha256=2963436fc1f3adf3b8199d1220e9a40d5ee9787142d4ffba54d2d65d9910eec7 answers_sha256=6bdb9217693432e2975759cdcb9adf5d4e53bf7f3ad2a73adfc72edb81fffdd4 unknown_commands=0
2026-12-02 13:40:36 UTC  DONE  all conditions hold
2026-12-02 13:41:12 UTC  DONE  all conditions hold
```
