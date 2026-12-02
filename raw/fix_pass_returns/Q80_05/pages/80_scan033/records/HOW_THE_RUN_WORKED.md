# How the run worked: Q80_05_80_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_05_80_033

Page: cote 80, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:05 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=21
2026-12-02 12:51:37 UTC  CROP  P02 P02_c01.jpg scan_box=722,219,1001,341 size=700x306
2026-12-02 12:51:38 UTC  CROP  P04 P04_c01.jpg scan_box=372,333,667,485 size=700x361
2026-12-02 12:51:39 UTC  CROP  P06 P06_c01.jpg scan_box=824,380,1022,446 size=700x233
2026-12-02 12:51:39 UTC  CROP  P07 P07_c01.jpg scan_box=1115,373,1219,448 size=700x505
2026-12-02 12:51:40 UTC  CROP  P08 P08_c01.jpg scan_box=579,483,836,588 size=700x286
2026-12-02 12:51:41 UTC  CROP  P08 P08_c02.jpg scan_box=994,472,1244,579 size=700x300
2026-12-02 12:51:42 UTC  CROP  P09 P09_c01.jpg scan_box=573,754,715,854 size=700x493
2026-12-02 12:51:43 UTC  CROP  P11 P11_c01.jpg scan_box=1155,1471,1375,1569 size=700x312
2026-12-02 12:51:43 UTC  CROP  P13 P13_c01.jpg scan_box=273,1686,691,1767 size=700x136
2026-12-02 12:51:44 UTC  CROP  P14 P14_c01.jpg scan_box=402,1800,608,1868 size=700x231
2026-12-02 12:51:45 UTC  CROP  P15 P15_c01.jpg scan_box=901,1789,1013,1875 size=700x538
2026-12-02 12:51:45 UTC  CROP  P16 P16_c01.jpg scan_box=693,1887,865,1942 size=700x224
2026-12-02 12:51:46 UTC  CROP  P17 P17_c01.jpg scan_box=666,1925,986,2041 size=700x254
2026-12-02 12:51:47 UTC  CROP  P18 P18_c01.jpg scan_box=771,2049,1075,2118 size=700x159
2026-12-02 12:51:48 UTC  CROP  P19 P19_c01.jpg scan_box=749,2118,1019,2236 size=700x306
2026-12-02 12:51:49 UTC  CROP  P21 P21_c01.jpg scan_box=1331,2179,1626,2274 size=700x225
2026-12-02 12:53:22 UTC  READINGS  places=15 letters=30 seen_sha256=7516b258b134aa5626aa24b2c5436a7c8ce70e143c1ac552132a22d6df90c2be
2026-12-02 12:55:25 UTC  CROP  X01 X01_c01.jpg scan_box=1147,947,1669,1060 size=700x152 on=page.jpg
2026-12-02 12:55:25 UTC  CROP  P18 P18_c02.jpg scan_box=822,2052,1042,2110 size=700x185
2026-12-02 12:55:26 UTC  CROP  P21 P21_c02.jpg scan_box=859,2182,1145,2285 size=700x252 on=G04
2026-12-02 12:55:44 UTC  CROP  X01 X01_c02.jpg scan_box=1131,1063,1657,1179 size=700x154 on=page.jpg
2026-12-02 12:57:31 UTC  APPLY  places=15 changed=5 page_sha256=4afa7c5805649f2dbb40632803769c2b57f338286843359336081f2782df5663 answers_sha256=9695fc53110d9cc8c7c8dab8d8224aaeaa08b45f58e70376da73b576751ee60f unknown_commands=0
2026-12-02 12:57:31 UTC  DONE  all conditions hold
2026-12-02 13:29:19 UTC  DONE  all conditions hold
```
