# How the run worked: Q157x1_34_157-1_171

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_34_157-1_171

Page: cote 157-1, scan 171. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 1 |

## Places

20 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 4 |
| low | 10 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:56 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=26
2026-12-03 15:16:00 UTC  CROP  P01 P01_c01.jpg scan_box=360,91,636,157 size=700x167
2026-12-03 15:16:01 UTC  CROP  P02 P02_c01.jpg scan_box=724,159,853,221 size=700x336
2026-12-03 15:16:01 UTC  CROP  P04 P04_c01.jpg scan_box=1308,100,1663,259 size=700x314
2026-12-03 15:16:01 UTC  CROP  P05 P05_c01.jpg scan_box=896,229,1009,282 size=700x328
2026-12-03 15:16:01 UTC  CROP  P07 P07_c01.jpg scan_box=1312,209,1663,296 size=700x174
2026-12-03 15:16:02 UTC  CROP  P09 P09_c01.jpg scan_box=800,318,1296,401 size=700x117
2026-12-03 15:16:02 UTC  CROP  P13 P13_c01.jpg scan_box=400,454,580,515 size=700x237
2026-12-03 15:16:02 UTC  CROP  P14 P14_c01.jpg scan_box=1080,604,1281,698 size=700x327
2026-12-03 15:16:02 UTC  CROP  P15 P15_c01.jpg scan_box=282,662,526,754 size=700x264
2026-12-03 15:16:02 UTC  CROP  P17 P17_c01.jpg scan_box=1358,662,1528,747 size=700x350
2026-12-03 15:16:02 UTC  CROP  P18 P18_c01.jpg scan_box=319,976,537,1085 size=700x350
2026-12-03 15:16:03 UTC  CROP  P19 P19_c01.jpg scan_box=1319,1153,1559,1245 size=700x268
2026-12-03 15:16:03 UTC  CROP  P20 P20_c01.jpg scan_box=338,1297,763,1397 size=700x165
2026-12-03 15:16:03 UTC  CROP  P21 P21_c01.jpg scan_box=1191,1338,1501,1477 size=700x314
2026-12-03 15:16:03 UTC  CROP  P23 P23_c01.jpg scan_box=325,1737,685,1858 size=700x235
2026-12-03 15:16:04 UTC  CROP  P24 P24_c01.jpg scan_box=233,1980,392,2069 size=700x392
2026-12-03 15:16:04 UTC  CROP  P25 P25_c01.jpg scan_box=1149,1936,1659,2048 size=700x154
2026-12-03 15:16:04 UTC  CROP  P27 P27_c01.jpg scan_box=19,75,256,303 size=700x673
2026-12-03 15:16:04 UTC  CROP  P28 P28_c01.jpg scan_box=11,351,423,1066 size=403x700
2026-12-03 15:16:05 UTC  CROP  P28 P28_c02.jpg scan_box=11,1001,412,1796 size=353x700
2026-12-03 15:16:05 UTC  CROP  P29 P29_c01.jpg scan_box=11,1748,439,2347 size=500x700
2026-12-03 15:16:58 UTC  CROP  P19 P19_c02.jpg scan_box=1300,1019,1598,1134 size=700x270
2026-12-03 15:18:08 UTC  READINGS  places=20 letters=20 seen_sha256=ec292041ed5fe9b83053d7c19b1cb9ede322674f4695deb0d07a64990122f088
2026-12-03 15:20:59 UTC  CROP-REFUSED  P23 used=22 cap=22
2026-12-03 15:20:59 UTC  CROP  X01 X01_c01.jpg scan_box=362,160,482,224 size=700x373 on=G01
2026-12-03 15:22:07 UTC  CROP  X02 X02_c01.jpg scan_box=726,1443,829,1512 size=700x469 on=G02
2026-12-03 15:22:07 UTC  CROP  X03 X03_c01.jpg scan_box=1209,1737,1313,1789 size=700x350 on=G03
2026-12-03 15:23:55 UTC  APPLY  places=20 changed=17 page_sha256=0a7b150e632de9aa626d1323c88fd52d9f660d44ab69f862f55b1095e6ea389b answers_sha256=dd90a24bd470e74b65acb291746491141765cc7bba711d747f26c8b7f7800b81 unknown_commands=0
2026-12-03 15:23:55 UTC  DONE  all conditions hold
```
