# How the run worked: P79_03_79_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_03_79_136

Page: cote 79, scan 136. Written by tools/done.py from out/progress.log, 2026-12-02 08:17:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:01:40 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=28
2026-12-02 08:02:40 UTC  CROP  P01 P01_c01.jpg scan_box=321,169,460,258 size=700x448
2026-12-02 08:02:40 UTC  CROP  P01 P01_c02.jpg scan_box=651,176,933,288 size=700x278
2026-12-02 08:02:41 UTC  CROP  P01 P01_c03.jpg scan_box=1041,176,1330,289 size=700x274
2026-12-02 08:02:41 UTC  CROP  P03 P03_c01.jpg scan_box=329,417,653,518 size=700x218
2026-12-02 08:02:42 UTC  CROP  P05 P05_c01.jpg scan_box=673,622,951,711 size=700x224
2026-12-02 08:02:42 UTC  CROP  P06 P06_c01.jpg scan_box=982,564,1211,673 size=700x333
2026-12-02 08:02:42 UTC  CROP  P10 P10_c01.jpg scan_box=966,955,1173,1043 size=700x298
2026-12-02 08:02:43 UTC  CROP  P12 P12_c01.jpg scan_box=307,1168,612,1276 size=700x248
2026-12-02 08:02:43 UTC  CROP  P13 P13_c01.jpg scan_box=832,1157,1037,1246 size=700x304
2026-12-02 08:02:43 UTC  CROP  P17 P17_c01.jpg scan_box=745,1343,1263,1462 size=700x161
2026-12-02 08:02:44 UTC  CROP  P20 P20_c01.jpg scan_box=483,1637,560,1699 size=700x564
2026-12-02 08:02:44 UTC  CROP  P21 P21_c01.jpg scan_box=293,1682,1095,1788 size=700x93
2026-12-02 08:02:44 UTC  CROP  P22 P22_c01.jpg scan_box=299,1783,750,1884 size=700x157
2026-12-02 08:02:45 UTC  CROP  P24 P24_c01.jpg scan_box=1293,1941,1401,2005 size=700x415
2026-12-02 08:02:45 UTC  CROP  P25 P25_c01.jpg scan_box=900,2036,1025,2117 size=700x454
2026-12-02 08:02:46 UTC  CROP  P26 P26_c01.jpg scan_box=519,2154,605,2236 size=700x667
2026-12-02 08:02:46 UTC  CROP  P27 P27_c01.jpg scan_box=651,2229,720,2298 size=700x700
2026-12-02 08:02:46 UTC  CROP  P28 P28_c01.jpg scan_box=1086,2205,1219,2285 size=700x421
2026-12-02 08:02:47 UTC  CROP  P29 P29_c01.jpg scan_box=15,1130,538,1683 size=662x700
2026-12-02 08:02:47 UTC  CROP  P29 P29_c02.jpg scan_box=3,1512,554,2069 size=692x700
2026-12-02 08:02:48 UTC  CROP  P29 P29_c03.jpg scan_box=0,1842,490,2336 size=694x700
2026-12-02 08:04:32 UTC  CROP  P29 P29_c04.jpg scan_box=167,1838,394,2105 size=595x700
2026-12-02 08:04:33 UTC  CROP  P29 P29_c05.jpg scan_box=19,2069,343,2308 size=700x516
2026-12-02 08:05:32 UTC  CROP  P29 P29_c06.jpg scan_box=31,2137,303,2332 size=700x502
2026-12-02 08:06:11 UTC  READINGS  places=23 letters=46 seen_sha256=503c77584dcb944325b96fcaa7549f5c987c73125128e207230eacf7edbac700
2026-12-02 08:07:25 UTC  CROP  P29 P29_c07.jpg scan_box=107,1166,355,1413 size=700x697
2026-12-02 08:09:17 UTC  APPLY  places=23 changed=7 page_sha256=5e141c0a713dd8fe043a78772c1e0af24e503dae158aaf21e4b6eadc7ce2f1f3 answers_sha256=2c590701c1b7c080ac34e47fd98b4965f7c6c455209c7f160bf60f0fe1d80614 unknown_commands=0
2026-12-02 08:09:17 UTC  DONE  all conditions hold
2026-12-02 08:17:23 UTC  DONE  all conditions hold
```
