# How the run worked: Q80_07_80_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_07_80_042

Page: cote 80, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:50 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 09:04:27 UTC  CROP  P02 P02_c01.jpg scan_box=225,420,453,485 size=700x200
2026-12-02 09:04:28 UTC  CROP  P03 P03_c01.jpg scan_box=341,500,440,590 size=700x636
2026-12-02 09:04:28 UTC  CROP  P05 P05_c01.jpg scan_box=294,730,360,784 size=700x573
2026-12-02 09:04:29 UTC  CROP  P07 P07_c01.jpg scan_box=1510,710,1588,778 size=700x610
2026-12-02 09:04:29 UTC  CROP  P08 P08_c01.jpg scan_box=276,855,382,929 size=700x489
2026-12-02 09:04:30 UTC  CROP  P09 P09_c01.jpg scan_box=435,789,797,901 size=700x217
2026-12-02 09:04:30 UTC  CROP  P10 P10_c01.jpg scan_box=1204,754,1657,847 size=700x144
2026-12-02 09:04:31 UTC  CROP  P11 P11_c01.jpg scan_box=865,831,943,908 size=700x691
2026-12-02 09:04:31 UTC  CROP  P12 P12_c01.jpg scan_box=1014,870,1195,938 size=700x263
2026-12-02 09:04:31 UTC  CROP  P13 P13_c01.jpg scan_box=980,979,1156,1042 size=700x251
2026-12-02 09:04:32 UTC  CROP  P15 P15_c01.jpg scan_box=795,1022,1095,1119 size=700x226
2026-12-02 09:04:32 UTC  CROP  P16 P16_c01.jpg scan_box=282,1177,371,1248 size=700x558
2026-12-02 09:04:33 UTC  CROP  P17 P17_c01.jpg scan_box=528,1127,1190,1237 size=700x116
2026-12-02 09:04:33 UTC  CROP  P20 P20_c01.jpg scan_box=504,1288,959,1429 size=700x217
2026-12-02 09:04:34 UTC  CROP  P21 P21_c01.jpg scan_box=818,1407,933,1480 size=700x444
2026-12-02 09:04:34 UTC  CROP  P22 P22_c01.jpg scan_box=614,1486,994,1614 size=700x236
2026-12-02 09:04:34 UTC  CROP  P24 P24_c01.jpg scan_box=604,1944,976,2029 size=700x160
2026-12-02 09:05:42 UTC  READINGS  places=17 letters=34 seen_sha256=83ba7488c26a529a58c6cc76abf7f68e132c7fb9ee166423298fb12ea1cdf78f
2026-12-02 09:07:18 UTC  CROP  P08 P08_c02.jpg scan_box=238,808,402,881 size=700x312
2026-12-02 09:07:18 UTC  CROP  P15 P15_c02.jpg scan_box=970,985,1087,1086 size=700x604
2026-12-02 09:07:19 UTC  CROP  X01 X01_c01.jpg scan_box=876,147,1200,209 size=700x134 on=G01
2026-12-02 09:10:58 UTC  APPLY  places=17 changed=6 page_sha256=d42cbd3b21fe0e956c0b857388a389a7d8e47da4588c2114180fd9ebddcc681f answers_sha256=abc72006773d5974cdc8f717d56138191b17215cdc13ce44da339a18e447c5b7 unknown_commands=0
2026-12-02 09:10:58 UTC  DONE  all conditions hold
2026-12-02 09:45:01 UTC  APPLY  places=17 changed=8 page_sha256=fa96ed15b6cdef637dae8e71375e4c4138d195be2cbee4a5082c04b25c6c39d5 answers_sha256=b414772419ba8ba348ab92f27a5ab48f5f35cbd2f3879523fdc7c65fd2c02dda unknown_commands=0
2026-12-02 09:45:01 UTC  DONE  all conditions hold
2026-12-02 09:47:29 UTC  DONE  all conditions hold
```
