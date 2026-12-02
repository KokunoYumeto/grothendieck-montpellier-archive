# How the run worked: Q19_02_19_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_02_19_009

Page: cote 19, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 10:21:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:43:07 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=27
2026-12-02 09:45:11 UTC  CROP  P01 P01_c01.jpg scan_box=1038,52,1188,120 size=700x317
2026-12-02 09:45:12 UTC  CROP  P02 P02_c01.jpg scan_box=1358,49,1496,120 size=700x360
2026-12-02 09:45:12 UTC  CROP  P03 P03_c01.jpg scan_box=551,204,858,279 size=700x171
2026-12-02 09:45:12 UTC  CROP  P03 P03_c02.jpg scan_box=549,276,956,367 size=700x157
2026-12-02 09:45:12 UTC  CROP  P04 P04_c01.jpg scan_box=1239,271,1549,352 size=700x183
2026-12-02 09:45:12 UTC  CROP  P04 P04_c02.jpg scan_box=1238,337,1547,501 size=700x372
2026-12-02 09:45:12 UTC  CROP  P05 P05_c01.jpg scan_box=485,500,703,580 size=700x257
2026-12-02 09:45:12 UTC  CROP  P06 P06_c01.jpg scan_box=829,493,945,549 size=700x338
2026-12-02 09:45:13 UTC  CROP  P07 P07_c01.jpg scan_box=997,531,1628,616 size=700x94
2026-12-02 09:45:13 UTC  CROP  P08 P08_c01.jpg scan_box=771,667,870,735 size=700x481
2026-12-02 09:45:13 UTC  CROP  P11 P11_c01.jpg scan_box=1446,616,1658,706 size=700x297
2026-12-02 09:45:13 UTC  CROP  P16 P16_c01.jpg scan_box=362,834,507,904 size=700x338
2026-12-02 09:45:13 UTC  CROP  P17 P17_c01.jpg scan_box=624,801,791,898 size=700x407
2026-12-02 09:45:13 UTC  CROP  P18 P18_c01.jpg scan_box=1076,782,1283,871 size=700x301
2026-12-02 09:45:13 UTC  CROP  P19 P19_c01.jpg scan_box=1530,815,1623,869 size=700x406
2026-12-02 09:45:14 UTC  CROP  P20 P20_c01.jpg scan_box=483,917,563,984 size=700x586
2026-12-02 09:45:14 UTC  CROP  P21 P21_c01.jpg scan_box=936,892,1185,968 size=700x214
2026-12-02 09:45:14 UTC  CROP  P22 P22_c01.jpg scan_box=289,995,465,1075 size=700x318
2026-12-02 09:45:14 UTC  CROP  P24 P24_c01.jpg scan_box=1409,901,1553,998 size=700x472
2026-12-02 09:45:14 UTC  CROP  P26 P26_c01.jpg scan_box=450,1121,956,1194 size=700x101
2026-12-02 09:45:14 UTC  CROP  P26 P26_c02.jpg scan_box=790,1174,1069,1249 size=700x188
2026-12-02 09:45:15 UTC  CROP  P27 P27_c01.jpg scan_box=284,1290,522,1355 size=700x191
2026-12-02 09:45:15 UTC  CROP  P28 P28_c01.jpg scan_box=26,573,258,839 size=611x700 on=page.jpg
2026-12-02 09:45:15 UTC  CROP  P28 P28_c02.jpg scan_box=22,778,273,1056 size=632x700 on=page.jpg
2026-12-02 09:47:16 UTC  READINGS  places=21 letters=42 seen_sha256=763791690a653cfd338f7f08c7faab2e692d6193835d89cec68588c5cc875bd8
2026-12-02 09:49:05 UTC  CROP  P24 P24_c02.jpg scan_box=1239,896,1665,1010 size=700x187
2026-12-02 09:49:27 UTC  CROP  X01 X01_c01.jpg scan_box=1501,928,1668,1000 size=700x302 on=G03
2026-12-02 09:51:32 UTC  APPLY  places=21 changed=2 page_sha256=ccbb26afa378f723c64347afdc4629a434eca8b123c8a7b3a029cc9baa2df43c answers_sha256=806f2abba5a0da576d16b65a8b1fd4fcc71d7053bc19e42d40de06960040b77b unknown_commands=0
2026-12-02 09:51:32 UTC  DONE  all conditions hold
2026-12-02 10:20:27 UTC  DONE  all conditions hold
2026-12-02 10:21:05 UTC  DONE  all conditions hold
```
