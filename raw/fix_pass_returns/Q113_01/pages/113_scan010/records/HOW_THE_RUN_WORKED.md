# How the run worked: Q113_01_113_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q113_01_113_010

Page: cote 113, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 19:56:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:49:58 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-02 19:50:43 UTC  CROP  P01 P01_c01.jpg scan_box=400,215,761,336 size=700x235
2026-12-02 19:50:44 UTC  CROP  P01 P01_c02.jpg scan_box=1342,221,1888,502 size=700x360
2026-12-02 19:50:44 UTC  CROP  P02 P02_c01.jpg scan_box=1283,873,1735,1030 size=700x243
2026-12-02 19:50:45 UTC  CROP  P04 P04_c01.jpg scan_box=1123,1141,1319,1246 size=700x375
2026-12-02 19:50:46 UTC  CROP  P05 P05_c01.jpg scan_box=627,1293,799,1394 size=700x411
2026-12-02 19:50:46 UTC  CROP  P07 P07_c01.jpg scan_box=1223,1587,1819,1709 size=700x143
2026-12-02 19:50:47 UTC  CROP  P08 P08_c01.jpg scan_box=1268,1729,1803,1886 size=700x205
2026-12-02 19:50:48 UTC  CROP  P09 P09_c01.jpg scan_box=636,1887,726,1960 size=700x568
2026-12-02 19:50:49 UTC  CROP  P11 P11_c01.jpg scan_box=716,2067,959,2139 size=700x207
2026-12-02 19:50:49 UTC  CROP  P12 P12_c01.jpg scan_box=1226,2469,1767,2595 size=700x163
2026-12-02 19:50:49 UTC  CROP  P12 P12_c02.jpg scan_box=1536,2214,2200,2346 size=700x139
2026-12-02 19:50:50 UTC  CROP  P12 P12_c03.jpg scan_box=1199,2590,1871,2780 size=700x198
2026-12-02 19:50:50 UTC  CROP  P13 P13_c01.jpg scan_box=139,2795,454,2889 size=700x209
2026-12-02 19:50:51 UTC  CROP  P14 P14_c01.jpg scan_box=83,1323,192,1443 size=636x700
2026-12-02 19:50:51 UTC  CROP  P15 P15_c01.jpg scan_box=1257,1913,2049,2020 size=700x95 on=G03
2026-12-02 19:50:52 UTC  CROP  P17 P17_c01.jpg scan_box=1641,2331,2206,2477 size=700x181 on=G04
2026-12-02 19:51:31 UTC  CROP  P02 P02_c02.jpg scan_box=1082,906,1371,1038 size=700x320
2026-12-02 19:51:32 UTC  CROP  P12 P12_c04.jpg scan_box=1670,2456,2211,2612 size=700x202
2026-12-02 19:52:09 UTC  READINGS  places=13 letters=23 seen_sha256=17386d4ae8c97d3b352a55ffbbefc37d2fd373c9a407e386527bc97d571792ed
2026-12-02 19:53:42 UTC  CROP  X01 X01_c01.jpg scan_box=505,2220,710,2337 size=700x400 on=G04
2026-12-02 19:55:12 UTC  CROP-REFUSED  P15 used=19 cap=18
2026-12-02 19:56:18 UTC  APPLY  places=13 changed=10 page_sha256=b4c9819dfbfe5305ac3d72eb3353da6125e1634bd6edcc849b0f571964fc2736 answers_sha256=72906504edb6e24311011eaed764c22bc75013ddc5f3c88c529191de11e83437 unknown_commands=0
2026-12-02 19:56:18 UTC  DONE  all conditions hold
2026-12-02 19:56:43 UTC  DONE  all conditions hold
```
