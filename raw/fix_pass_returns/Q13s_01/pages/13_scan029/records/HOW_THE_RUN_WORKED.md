# How the run worked: Q13s_01_13_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q13s_01_13_029

Page: cote 13, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:04:14 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=36
2026-12-02 16:05:30 UTC  CROP  P01 P01_c01.jpg scan_box=245,14,850,62 size=700x56
2026-12-02 16:05:31 UTC  CROP  P04 P04_c01.jpg scan_box=1182,15,1653,88 size=700x108
2026-12-02 16:05:31 UTC  CROP  P06 P06_c01.jpg scan_box=1065,108,1282,216 size=700x348
2026-12-02 16:05:32 UTC  CROP  P06 P06_c02.jpg scan_box=1279,126,1493,214 size=700x288
2026-12-02 16:05:32 UTC  CROP  P09 P09_c01.jpg scan_box=1033,294,1280,374 size=700x227
2026-12-02 16:05:32 UTC  CROP  P12 P12_c01.jpg scan_box=252,431,895,494 size=700x69
2026-12-02 16:05:33 UTC  CROP  P14 P14_c01.jpg scan_box=253,512,584,587 size=700x159
2026-12-02 16:05:33 UTC  CROP  P17 P17_c01.jpg scan_box=257,614,504,679 size=700x184
2026-12-02 16:05:34 UTC  CROP  P19 P19_c01.jpg scan_box=251,693,405,770 size=700x350
2026-12-02 16:05:34 UTC  CROP  P22 P22_c01.jpg scan_box=1181,742,1439,830 size=700x239
2026-12-02 16:05:35 UTC  CROP  P26 P26_c01.jpg scan_box=266,1360,363,1405 size=700x325
2026-12-02 16:05:35 UTC  CROP  P27 P27_c01.jpg scan_box=623,1346,744,1407 size=700x353
2026-12-02 16:05:36 UTC  CROP  P32 P32_c01.jpg scan_box=683,1615,898,1691 size=700x247
2026-12-02 16:05:36 UTC  CROP  P32 P32_c02.jpg scan_box=947,1608,1175,1690 size=700x252
2026-12-02 16:05:37 UTC  CROP  P33 P33_c01.jpg scan_box=559,1865,704,1931 size=700x319
2026-12-02 16:05:37 UTC  CROP  P34 P34_c01.jpg scan_box=710,1846,904,1922 size=700x274
2026-12-02 16:05:38 UTC  CROP  P36 P36_c01.jpg scan_box=964,2037,1230,2093 size=700x147
2026-12-02 16:05:38 UTC  CROP  P16 P16_c01.jpg scan_box=1298,492,1538,560 size=700x198 on=G02
2026-12-02 16:05:38 UTC  CROP  P03 P03_c01.jpg scan_box=1109,45,1193,123 size=700x650 on=G01
2026-12-02 16:23:24 UTC  READINGS  places=15 letters=17 seen_sha256=2a25c3c8d4fa3b38005f352d4e7deaffa2c111cd87adfd7f6563619515d4b88c
2026-12-02 16:26:05 UTC  CROP  X01 X01_c01.jpg scan_box=1297,495,1539,562 size=700x194 on=G02
2026-12-02 16:28:11 UTC  APPLY  places=15 changed=7 page_sha256=a9f6b0479e139ddbe92a2a18d727f1405c0aa25c9af6997049f2c792a65efb72 answers_sha256=b82fd9724c7bf50f5a06d4c1e80e5520387bdbc7903c76fb2907efe5915d1c87 unknown_commands=0
2026-12-02 16:28:11 UTC  DONE  all conditions hold
2026-12-02 16:29:23 UTC  DONE  all conditions hold
```
