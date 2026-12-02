# How the run worked: Q10s_01_10_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_01_10_016

Page: cote 10, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:17 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=35
2026-12-02 15:52:12 UTC  CROP  P02 P02_c01.jpg scan_box=882,17,1135,88 size=700x196
2026-12-02 15:52:12 UTC  CROP  P03 P03_c01.jpg scan_box=1460,32,1667,152 size=700x406
2026-12-02 15:52:12 UTC  CROP  P05 P05_c01.jpg scan_box=858,322,1068,401 size=700x263
2026-12-02 15:52:13 UTC  CROP  P08 P08_c01.jpg scan_box=1286,491,1454,575 size=700x350
2026-12-02 15:52:13 UTC  CROP  P08 P08_c02.jpg scan_box=1440,478,1660,589 size=700x353
2026-12-02 15:52:13 UTC  CROP  P10 P10_c01.jpg scan_box=1402,614,1547,682 size=700x328
2026-12-02 15:52:13 UTC  CROP  P16 P16_c01.jpg scan_box=312,848,813,974 size=700x176
2026-12-02 15:52:13 UTC  CROP  P16 P16_c02.jpg scan_box=917,812,1394,906 size=700x138
2026-12-02 15:52:13 UTC  CROP  P24 P24_c01.jpg scan_box=293,1226,446,1328 size=700x467
2026-12-02 15:52:14 UTC  CROP  P32 P32_c01.jpg scan_box=437,1938,560,2009 size=700x404
2026-12-02 15:52:14 UTC  CROP  P34 P34_c01.jpg scan_box=824,1983,1106,2071 size=700x218
2026-12-02 15:52:14 UTC  CROP  P36 P36_c01.jpg scan_box=28,586,283,806 size=700x604
2026-12-02 15:52:14 UTC  CROP  X01 X01_c01.jpg scan_box=1232,402,1483,493 size=700x254 on=G02
2026-12-02 15:52:14 UTC  CROP  P25 P25_c01.jpg scan_box=1109,1161,1323,1261 size=700x327
2026-12-02 15:53:36 UTC  READINGS  places=11 letters=11 seen_sha256=d3cb7556605d4d0d864549e33a97ebc0dbf03f905b540af7afb484b9e466da36
2026-12-02 15:56:41 UTC  CROP  X02 X02_c01.jpg scan_box=625,565,674,615 size=686x700 on=G02
2026-12-02 15:58:33 UTC  APPLY  places=11 changed=8 page_sha256=23bc68a380ae4b69d521548b16c73644bfb3fdfdd4f899608b3d3f2dabd4e908 answers_sha256=c7234f266105cf8e3aae0fc4c3df5c387cd6a90623a87f82e4a6e11d93d61f94 unknown_commands=0
2026-12-02 15:58:33 UTC  DONE  all conditions hold
```
