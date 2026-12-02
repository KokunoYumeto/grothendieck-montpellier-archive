# How the run worked: Q134x2_18_134-2_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_18_134-2_010

Page: cote 134-2, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 2 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: P07 (none (G03 x0.92)), P11 (none (G03 x0.92)).

## The log

```
2026-12-02 12:36:16 UTC  PLACES  places=15 pictures=6 his=2 placed_by_map=18
2026-12-02 12:37:31 UTC  CROP  P01 P01_c01.jpg scan_box=770,255,841,326 size=700x700
2026-12-02 12:37:31 UTC  CROP  P02 P02_c01.jpg scan_box=1242,315,1368,369 size=700x300
2026-12-02 12:37:31 UTC  CROP  P03 P03_c01.jpg scan_box=1284,395,1556,517 size=700x314
2026-12-02 12:37:31 UTC  CROP  P06 P06_c01.jpg scan_box=686,620,789,689 size=700x469
2026-12-02 12:37:31 UTC  CROP  P08 P08_c01.jpg scan_box=596,1009,737,1085 size=700x377
2026-12-02 12:37:32 UTC  CROP  P13 P13_c01.jpg scan_box=685,1425,1015,1500 size=700x159
2026-12-02 12:37:32 UTC  CROP  P14 P14_c01.jpg scan_box=285,1474,672,1530 size=700x101
2026-12-02 12:37:32 UTC  CROP  P16 P16_c01.jpg scan_box=1434,1512,1624,1565 size=700x195
2026-12-02 12:37:33 UTC  CROP  P17 P17_c01.jpg scan_box=646,1718,898,1796 size=700x217
2026-12-02 12:37:33 UTC  CROP  P18 P18_c01.jpg scan_box=669,2018,740,2082 size=700x631
2026-12-02 12:37:33 UTC  CROP  P19 P19_c01.jpg scan_box=11,820,279,1080 size=700x679 on=page.jpg
2026-12-02 12:37:33 UTC  CROP  P19 P19_c02.jpg scan_box=7,1013,252,1327 size=546x700 on=page.jpg
2026-12-02 12:38:55 UTC  READINGS  places=15 letters=26 seen_sha256=03adeb1fa42a267c8abb405280e221e9d18f2aa05fd991a71da4a360889a3e2e
2026-12-02 12:41:57 UTC  CROP  P03 P03_c02.jpg scan_box=1417,396,1527,458 size=700x395
2026-12-02 12:41:57 UTC  CROP  X01 X01_c01.jpg scan_box=349,133,660,208 size=700x169 on=page.jpg
2026-12-02 12:41:58 UTC  CROP  X02 X02_c01.jpg scan_box=736,630,792,682 size=700x650 on=G02
2026-12-02 12:41:58 UTC  CROP  X03 X03_c01.jpg scan_box=665,2019,736,2082 size=700x621 on=G06
2026-12-02 12:41:58 UTC  CROP  X04 X04_c01.jpg scan_box=491,2082,597,2135 size=700x350 on=G06
2026-12-02 12:44:39 UTC  APPLY  places=15 changed=7 page_sha256=642d8b27ddc1b2d8c1ce49e390d08a0ffcdac28f1d2b8a327364877c948b13a9 answers_sha256=d63d3c5c0e8209f8eeefe6dcda5354a0a9d490395317d27fcfb9be333a095859 unknown_commands=0
2026-12-02 12:44:39 UTC  DONE  all conditions hold
2026-12-02 13:03:56 UTC  APPLY  places=15 changed=9 page_sha256=fcf30eca5d1f0a73dd28d9147e92ce69ed26f45e6fbe2d7c5678936d14e4d185 answers_sha256=0e34e3bcad05403c3cd2ce90daf1096dcd773bbe60dd4e428b20de1319ecaeac unknown_commands=2
2026-12-02 13:03:56 UTC  DONE  all conditions hold
2026-12-02 13:04:31 UTC  APPLY  places=15 changed=9 page_sha256=9f89aeb724c8308d8e53f01c6bbaa83539d9f453bbc695af6c050e51f95d4e24 answers_sha256=a163af338f933bbae55c38e4d94aa8b17fb1a3f0b22318c017b0033bee3877fa unknown_commands=0
2026-12-02 13:04:32 UTC  DONE  all conditions hold
2026-12-02 13:06:40 UTC  DONE  all conditions hold
```
