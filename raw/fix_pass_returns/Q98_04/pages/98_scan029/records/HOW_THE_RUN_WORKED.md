# How the run worked: Q98_04_98_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_04_98_029

Page: cote 98, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:03 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=30
2026-12-02 08:31:56 UTC  CROP  P02 P02_c01.jpg scan_box=1023,125,1113,201 size=700x591
2026-12-02 08:31:56 UTC  CROP  P04 P04_c01.jpg scan_box=285,192,468,262 size=700x268
2026-12-02 08:31:56 UTC  CROP  P05 P05_c01.jpg scan_box=482,180,632,262 size=700x383
2026-12-02 08:31:57 UTC  CROP  P10 P10_c01.jpg scan_box=742,355,880,438 size=700x421
2026-12-02 08:31:57 UTC  CROP  P13 P13_c01.jpg scan_box=267,543,741,623 size=700x118
2026-12-02 08:31:57 UTC  CROP  P14 P14_c01.jpg scan_box=1359,517,1536,609 size=700x364
2026-12-02 08:31:57 UTC  CROP  P16 P16_c01.jpg scan_box=1152,616,1668,711 size=700x129
2026-12-02 08:31:57 UTC  CROP  P17 P17_c01.jpg scan_box=25,354,237,686 size=447x700 on=G01
2026-12-02 08:31:57 UTC  CROP  P18 P18_c01.jpg scan_box=122,391,215,595 size=319x700 on=G01
2026-12-02 08:31:57 UTC  CROP  P19 P19_c01.jpg scan_box=126,349,230,451 size=700x687 on=G01
2026-12-02 08:31:58 UTC  CROP  P20 P20_c01.jpg scan_box=29,413,148,560 size=567x700 on=G01
2026-12-02 08:31:58 UTC  CROP  P21 P21_c01.jpg scan_box=37,531,221,685 size=700x586 on=G01
2026-12-02 08:32:30 UTC  CROP  P24 P24_c01.jpg scan_box=1012,1028,1163,1101 size=700x338
2026-12-02 08:32:30 UTC  CROP  P25 P25_c01.jpg scan_box=1164,1032,1255,1098 size=700x508
2026-12-02 08:32:30 UTC  CROP  P26 P26_c01.jpg scan_box=546,1458,630,1525 size=700x558
2026-12-02 08:32:30 UTC  CROP  P27 P27_c01.jpg scan_box=645,1392,1427,1520 size=700x115
2026-12-02 08:32:31 UTC  CROP  P35 P35_c01.jpg scan_box=373,2030,790,2121 size=700x153
2026-12-02 08:32:31 UTC  CROP  X01 X01_c01.jpg scan_box=348,1035,505,1134 size=700x441 on=G02
2026-12-02 08:32:31 UTC  CROP  X02 X02_c01.jpg scan_box=276,625,407,716 size=700x486 on=G01
2026-12-02 08:33:29 UTC  READINGS  places=17 letters=34 seen_sha256=4056d658e0d0a9eb2de034ff9e12b4677c9c3bed78b5ca95cf0949e76218279d
2026-12-02 08:36:16 UTC  APPLY  places=17 changed=8 page_sha256=e4ac3ff21bc017fc95b0824ac13d9539002908e020599be0443f8611fd0453bc answers_sha256=539514a5b00270470c071e7089de23b814dacd86a53e38c03d405473e7177919 unknown_commands=0
2026-12-02 08:36:16 UTC  DONE  all conditions hold
2026-12-02 09:02:44 UTC  APPLY  places=17 changed=8 page_sha256=e4ac3ff21bc017fc95b0824ac13d9539002908e020599be0443f8611fd0453bc answers_sha256=8957e7b0ecf4c9ec03f025b1ccf70a5dc8214a55e47e9d1509f7a5f8628b2027 unknown_commands=0
2026-12-02 09:02:44 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
