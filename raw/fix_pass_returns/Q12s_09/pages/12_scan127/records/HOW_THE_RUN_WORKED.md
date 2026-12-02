# How the run worked: Q12s_09_12_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_09_12_127

Page: cote 12, scan 127. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:04 UTC  PLACES  places=12 pictures=5 his=1 placed_by_map=24
2026-12-02 15:55:32 UTC  CROP  P01 P01_c01.jpg scan_box=177,75,445,150 size=700x196 on=G01
2026-12-02 15:55:32 UTC  CROP  P05 P05_c01.jpg scan_box=565,397,657,459 size=700x472 on=G02
2026-12-02 15:55:32 UTC  CROP  P07 P07_c01.jpg scan_box=217,503,523,578 size=700x172 on=G02
2026-12-02 15:55:32 UTC  CROP  P12 P12_c01.jpg scan_box=1288,822,1544,900 size=700x213 on=G03
2026-12-02 15:55:32 UTC  CROP  P15 P15_c01.jpg scan_box=284,1011,1358,1077 size=700x43 on=G03
2026-12-02 15:55:32 UTC  CROP  P16 P16_c01.jpg scan_box=1469,1129,1664,1202 size=700x262 on=G03
2026-12-02 15:55:33 UTC  CROP  P17 P17_c01.jpg scan_box=285,1285,568,1393 size=700x267 on=G04
2026-12-02 15:55:33 UTC  CROP  P17 P17_c02.jpg scan_box=558,1278,790,1391 size=700x341 on=G04
2026-12-02 15:55:33 UTC  CROP  P17 P17_c03.jpg scan_box=797,1270,1211,1394 size=700x210 on=G04
2026-12-02 15:55:33 UTC  CROP  P20 P20_c01.jpg scan_box=237,1598,347,1728 size=592x700 on=G04
2026-12-02 15:55:33 UTC  CROP  P21 P21_c01.jpg scan_box=338,1731,504,1789 size=700x245 on=G05
2026-12-02 15:55:33 UTC  CROP  P22 P22_c01.jpg scan_box=910,1699,1017,1764 size=700x425 on=G05
2026-12-02 15:55:34 UTC  CROP  P23 P23_c01.jpg scan_box=1171,1885,1299,1955 size=700x383 on=G05
2026-12-02 15:55:34 UTC  CROP  P24 P24_c01.jpg scan_box=1180,1945,1447,2068 size=700x322 on=G05
2026-12-02 15:57:03 UTC  CROP  P15 P15_c02.jpg scan_box=384,1016,694,1069 size=700x120 on=G03
2026-12-02 15:57:38 UTC  READINGS  places=12 letters=13 seen_sha256=72823c4dba9ab89032d49d90c23d5b06c6182aec4e93187b0dd617407aba78eb
2026-12-02 16:00:15 UTC  CROP  X01 X01_c01.jpg scan_box=805,77,1027,144 size=700x211 on=G01
2026-12-02 16:00:15 UTC  CROP  X02 X02_c01.jpg scan_box=988,618,1489,733 size=700x161 on=page.jpg
2026-12-02 16:01:46 UTC  APPLY  places=12 changed=9 page_sha256=0e715609ad850fbe4fa25826384ff553ddad3daf7942fad6deac73550b4d704c answers_sha256=78487342203084be3b4038838c0a5715e76dbe2ed664a916ee6bfc54f72098a3 unknown_commands=0
2026-12-02 16:01:46 UTC  DONE  all conditions hold
```
