# How the run worked: Q40_04_40_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_04_40_019

Page: cote 40, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:27 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=16
2026-12-02 11:38:38 UTC  CROP  P01 P01_c01.jpg scan_box=663,119,826,189 size=700x301
2026-12-02 11:38:38 UTC  CROP  P03 P03_c01.jpg scan_box=611,501,811,598 size=700x340
2026-12-02 11:38:38 UTC  CROP  P04 P04_c01.jpg scan_box=1373,491,1577,588 size=700x333
2026-12-02 11:38:38 UTC  CROP  P05 P05_c01.jpg scan_box=349,859,454,963 size=700x693
2026-12-02 11:38:38 UTC  CROP  P06 P06_c01.jpg scan_box=541,935,636,1021 size=700x634
2026-12-02 11:38:38 UTC  CROP  P06 P06_c02.jpg scan_box=833,935,960,1019 size=700x463
2026-12-02 11:38:39 UTC  CROP  P07 P07_c01.jpg scan_box=1150,922,1266,1011 size=700x537
2026-12-02 11:38:39 UTC  CROP  P08 P08_c01.jpg scan_box=90,1146,533,1233 size=700x137 on=page.jpg
2026-12-02 11:38:39 UTC  CROP  P09 P09_c01.jpg scan_box=283,1361,436,1438 size=700x352
2026-12-02 11:38:39 UTC  CROP  P10 P10_c01.jpg scan_box=1140,1284,1604,1396 size=700x169
2026-12-02 11:38:39 UTC  CROP  P11 P11_c01.jpg scan_box=761,1424,931,1507 size=700x342
2026-12-02 11:38:40 UTC  CROP  P14 P14_c01.jpg scan_box=855,1893,1422,1987 size=700x116
2026-12-02 11:38:40 UTC  CROP  P15 P15_c01.jpg scan_box=1606,1886,1710,1973 size=700x586
2026-12-02 11:38:40 UTC  CROP  P16 P16_c01.jpg scan_box=670,2055,812,2142 size=700x429
2026-12-02 11:38:40 UTC  CROP  P17 P17_c01.jpg scan_box=1323,2019,1533,2103 size=700x280
2026-12-02 11:39:45 UTC  READINGS  places=14 letters=27 seen_sha256=f00c3b12e5653c9fa9c18b003fb7e90557bc504ad29382c8d75b4f446eedeae1
2026-12-02 11:41:51 UTC  CROP  X01 X01_c01.jpg scan_box=238,267,419,373 size=700x410 on=G02
2026-12-02 11:43:09 UTC  APPLY  places=14 changed=5 page_sha256=b4963eca06feb871332b29ca88c0511b9a0e5838122479cbe598ecf9b90de43d answers_sha256=561f446ac9698c33658e90e54c84f87911886bfcca530130cc5f76fcdb6793ae unknown_commands=0
2026-12-02 11:43:09 UTC  DONE  all conditions hold
2026-12-02 12:06:51 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
