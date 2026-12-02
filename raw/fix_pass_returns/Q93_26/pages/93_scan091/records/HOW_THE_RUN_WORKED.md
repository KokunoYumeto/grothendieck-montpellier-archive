# How the run worked: Q93_26_93_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_26_93_091

Page: cote 93, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:33 UTC  PLACES  places=23 pictures=3 his=0 placed_by_map=30
2026-12-02 08:47:40 UTC  CROP  P01 P01_c01.jpg scan_box=525,18,777,64 size=700x128
2026-12-02 08:47:40 UTC  CROP  P03 P03_c01.jpg scan_box=285,120,542,174 size=700x147
2026-12-02 08:47:41 UTC  CROP  P04 P04_c01.jpg scan_box=287,183,468,256 size=700x282
2026-12-02 08:47:41 UTC  CROP  P06 P06_c01.jpg scan_box=1003,153,1380,217 size=700x119
2026-12-02 08:47:41 UTC  CROP  P08 P08_c01.jpg scan_box=272,319,373,384 size=700x450
2026-12-02 08:47:41 UTC  CROP  P09 P09_c01.jpg scan_box=500,292,1159,382 size=700x96
2026-12-02 08:47:41 UTC  CROP  P10 P10_c01.jpg scan_box=292,451,468,528 size=700x306 on=G01
2026-12-02 08:47:42 UTC  CROP  P11 P11_c01.jpg scan_box=466,438,672,517 size=700x268
2026-12-02 08:47:42 UTC  CROP  P12 P12_c01.jpg scan_box=682,453,752,514 size=700x610
2026-12-02 08:47:42 UTC  CROP  P14 P14_c01.jpg scan_box=1092,512,1179,603 size=669x700
2026-12-02 08:47:42 UTC  CROP  P16 P16_c01.jpg scan_box=549,597,852,673 size=700x176
2026-12-02 08:47:42 UTC  CROP  P17 P17_c01.jpg scan_box=869,653,979,717 size=700x407
2026-12-02 08:47:42 UTC  CROP  P18 P18_c01.jpg scan_box=979,660,1127,714 size=700x255
2026-12-02 08:47:43 UTC  CROP  P19 P19_c01.jpg scan_box=649,691,1248,779 size=700x103
2026-12-02 08:47:43 UTC  CROP  P20 P20_c01.jpg scan_box=707,742,1143,818 size=700x122
2026-12-02 08:47:43 UTC  CROP  P21 P21_c01.jpg scan_box=297,828,622,927 size=700x213
2026-12-02 08:47:43 UTC  CROP  P22 P22_c01.jpg scan_box=699,804,803,874 size=700x471
2026-12-02 08:47:43 UTC  CROP  P23 P23_c01.jpg scan_box=282,924,377,983 size=700x435
2026-12-02 08:47:44 UTC  CROP  P24 P24_c01.jpg scan_box=468,889,856,979 size=700x162
2026-12-02 08:47:44 UTC  CROP  P25 P25_c01.jpg scan_box=945,875,1223,941 size=700x166 on=G03
2026-12-02 08:47:44 UTC  CROP  P26 P26_c01.jpg scan_box=1117,961,1366,1028 size=700x188
2026-12-02 08:47:44 UTC  CROP  P29 P29_c01.jpg scan_box=430,1228,907,1319 size=700x134
2026-12-02 08:47:44 UTC  CROP  P29 P29_c02.jpg scan_box=932,1203,1339,1286 size=700x143
2026-12-02 08:47:44 UTC  CROP  P30 P30_c01.jpg scan_box=619,1306,813,1389 size=700x299
2026-12-02 08:48:36 UTC  CROP  P06 P06_c02.jpg scan_box=293,252,475,327 size=700x288
2026-12-02 08:48:36 UTC  CROP  P26 P26_c02.jpg scan_box=1019,950,1373,1023 size=700x144
2026-12-02 08:49:53 UTC  READINGS  places=23 letters=45 seen_sha256=be493ca57b474e162ee708f2a66310ef6a178164c7755206c9cbb6886d92eebd
2026-12-02 08:51:42 UTC  CROP  X01 X01_c01.jpg scan_box=976,661,1080,706 size=700x303 on=G02
2026-12-02 08:53:49 UTC  APPLY  places=23 changed=8 page_sha256=68b472420c0bee1337e5f4d34a76f640ec35097a94bf79e0ac369a65f753e279 answers_sha256=d0d58e0e9e6358bef0e9b1a7df037ca73cb174a62464588c207ea7003eab416d unknown_commands=0
2026-12-02 08:53:49 UTC  DONE  all conditions hold
2026-12-02 09:00:49 UTC  APPLY  places=23 changed=8 page_sha256=278d48737315f333dbda4a61ce87fe9fb0ef061faf8661deb88027d614783572 answers_sha256=fe4387857eb66f02bcea75e74a154da69011d73d30f57311398da781c2a82d1e unknown_commands=0
2026-12-02 09:00:50 UTC  DONE  all conditions hold
2026-12-02 09:06:40 UTC  DONE  all conditions hold
```
