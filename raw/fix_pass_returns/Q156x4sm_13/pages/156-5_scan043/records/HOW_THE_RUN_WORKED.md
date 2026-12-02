# How the run worked: Q156x4sm_13_156-5_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4sm_13_156-5_043

Page: cote 156-5, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:39 UTC  PLACES  places=21 pictures=9 his=0 placed_by_map=25
2026-12-02 15:56:17 UTC  CROP  P01 P01_c01.jpg scan_box=454,148,545,229 size=700x623
2026-12-02 15:56:17 UTC  CROP  P02 P02_c01.jpg scan_box=1035,155,1143,241 size=700x557
2026-12-02 15:56:17 UTC  CROP  P03 P03_c01.jpg scan_box=1475,182,1577,263 size=700x556
2026-12-02 15:56:17 UTC  CROP  P04 P04_c01.jpg scan_box=543,217,747,303 size=700x295
2026-12-02 15:56:17 UTC  CROP  P05 P05_c01.jpg scan_box=477,316,937,396 size=700x122
2026-12-02 15:56:18 UTC  CROP  P06 P06_c01.jpg scan_box=1320,315,1498,401 size=700x338
2026-12-02 15:56:18 UTC  CROP  P07 P07_c01.jpg scan_box=506,386,645,469 size=700x418
2026-12-02 15:56:18 UTC  CROP  P08 P08_c01.jpg scan_box=870,379,1194,462 size=700x179
2026-12-02 15:56:18 UTC  CROP  P09 P09_c01.jpg scan_box=1237,390,1533,450 size=700x142
2026-12-02 15:56:18 UTC  CROP  P10 P10_c01.jpg scan_box=346,469,461,526 size=700x347
2026-12-02 15:56:18 UTC  CROP  P13 P13_c01.jpg scan_box=494,560,946,652 size=700x142
2026-12-02 15:56:19 UTC  CROP  P14 P14_c01.jpg scan_box=983,800,1111,867 size=700x366
2026-12-02 15:56:19 UTC  CROP  P15 P15_c01.jpg scan_box=1109,782,1552,885 size=700x163
2026-12-02 15:56:19 UTC  CROP  P16 P16_c01.jpg scan_box=941,901,1037,952 size=700x372
2026-12-02 15:56:19 UTC  CROP  P22 P22_c01.jpg scan_box=1014,1698,1440,1797 size=700x163
2026-12-02 15:56:19 UTC  CROP  P24 P24_c01.jpg scan_box=1213,2186,1300,2281 size=641x700
2026-12-02 15:56:19 UTC  CROP  P25 P25_c01.jpg scan_box=1084,2263,1295,2335 size=700x239
2026-12-02 15:56:20 UTC  CROP  P28 P28_c01.jpg scan_box=19,410,255,614 size=700x605 on=page.jpg
2026-12-02 15:56:20 UTC  CROP  P29 P29_c01.jpg scan_box=31,750,416,1021 size=700x493 on=M02
2026-12-02 15:56:20 UTC  CROP  P30 P30_c01.jpg scan_box=1008,936,1679,1387 size=700x470 on=page.jpg
2026-12-02 15:56:20 UTC  CROP  P31 P31_c01.jpg scan_box=844,1013,1137,1318 size=672x700 on=M03
2026-12-02 15:56:20 UTC  CROP  X01 X01_c01.jpg scan_box=973,518,1170,582 size=700x227 on=G02
2026-12-02 15:56:20 UTC  CROP  X02 X02_c01.jpg scan_box=1183,515,1386,577 size=700x214 on=G02
2026-12-02 15:58:17 UTC  READINGS  places=21 letters=28 seen_sha256=ab9148ca7992200fb2dffed37d9726ebb0a2d060da467f25c303a9ec468fe188
2026-12-02 16:01:06 UTC  CROP  X03 X03_c01.jpg scan_box=579,2150,668,2200 size=700x393 on=G06
2026-12-02 16:02:57 UTC  APPLY  places=21 changed=13 page_sha256=622c9639eca46717e0d7b436c8c47a5e620ed2946c38a1590a010487c29dd1a0 answers_sha256=60fbf5493b25955f37f4e4a38ad70cc846a6cae9b4c637fd089d9f81849d3c43 unknown_commands=0
2026-12-02 16:02:57 UTC  DONE  all conditions hold
```
