# How the run worked: Q100_07_100_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_07_100_045

Page: cote 100, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:40 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=45
2026-12-02 08:54:42 UTC  CROP  P01 P01_c01.jpg scan_box=653,13,1042,111 size=700x176
2026-12-02 08:54:42 UTC  CROP  P02 P02_c01.jpg scan_box=1110,42,1300,121 size=700x291
2026-12-02 08:54:42 UTC  CROP  P03 P03_c01.jpg scan_box=1329,19,1485,127 size=700x485
2026-12-02 08:54:43 UTC  CROP  P04 P04_c01.jpg scan_box=471,113,574,214 size=700x686
2026-12-02 08:54:43 UTC  CROP  P05 P05_c01.jpg scan_box=588,144,671,200 size=700x472
2026-12-02 08:54:43 UTC  CROP  P07 P07_c01.jpg scan_box=1302,107,1474,195 size=700x358
2026-12-02 08:54:43 UTC  CROP  P08 P08_c01.jpg scan_box=431,226,494,298 size=612x700
2026-12-02 08:54:43 UTC  CROP  P09 P09_c01.jpg scan_box=678,214,838,283 size=700x302
2026-12-02 08:54:43 UTC  CROP  P12 P12_c01.jpg scan_box=830,283,1079,357 size=700x208
2026-12-02 08:54:43 UTC  CROP  P12 P12_c02.jpg scan_box=1036,279,1297,361 size=700x220
2026-12-02 08:54:44 UTC  CROP  P17 P17_c01.jpg scan_box=1144,467,1253,543 size=700x488
2026-12-02 08:54:44 UTC  CROP  P20 P20_c01.jpg scan_box=994,563,1144,646 size=700x387
2026-12-02 08:54:44 UTC  CROP  P22 P22_c01.jpg scan_box=556,672,832,760 size=700x223
2026-12-02 08:54:44 UTC  CROP  P23 P23_c01.jpg scan_box=1181,620,1335,731 size=700x505
2026-12-02 08:54:44 UTC  CROP  P26 P26_c01.jpg scan_box=1040,740,1246,818 size=700x265
2026-12-02 08:54:44 UTC  CROP  P27 P27_c01.jpg scan_box=438,860,553,946 size=700x523
2026-12-02 08:54:44 UTC  CROP  P28 P28_c01.jpg scan_box=539,841,607,932 size=523x700
2026-12-02 08:54:45 UTC  CROP  P30 P30_c01.jpg scan_box=778,998,898,1099 size=700x589
2026-12-02 08:54:45 UTC  CROP  P31 P31_c01.jpg scan_box=936,1002,1101,1081 size=700x335
2026-12-02 08:54:45 UTC  CROP  P32 P32_c01.jpg scan_box=1131,1002,1398,1102 size=700x262
2026-12-02 08:54:45 UTC  CROP  P33 P33_c01.jpg scan_box=391,1136,467,1197 size=700x562
2026-12-02 08:54:45 UTC  CROP  P34 P34_c01.jpg scan_box=301,1230,541,1317 size=700x254 on=G04
2026-12-02 08:54:45 UTC  CROP  P40 P40_c01.jpg scan_box=861,1374,960,1436 size=700x438
2026-12-02 08:54:45 UTC  CROP  P42 P42_c01.jpg scan_box=1474,1338,1609,1400 size=700x321
2026-12-02 08:54:46 UTC  CROP  P44 P44_c01.jpg scan_box=1253,1454,1494,1533 size=700x229
2026-12-02 08:57:29 UTC  READINGS  places=25 letters=49 seen_sha256=cde35005ec304908680f8c701441519c149badb034ab648102662a819a08d8fd
2026-12-02 08:59:05 UTC  CROP  P12 P12_c03.jpg scan_box=1154,277,1272,324 size=700x279
2026-12-02 08:59:05 UTC  CROP  P27 P27_c02.jpg scan_box=330,847,641,949 size=700x230
2026-12-02 09:00:33 UTC  APPLY  places=25 changed=11 page_sha256=f331eb8e1101ecf42093458efd4a5f81785a13ca7a99164a46460f720e728fe0 answers_sha256=fc5d875eda05b575eb34dfc787f2bb218aa067ae6f48cba5de6a80f7e17da6c6 unknown_commands=0
2026-12-02 09:00:33 UTC  DONE  all conditions hold
2026-12-02 09:08:33 UTC  DONE  all conditions hold
```
