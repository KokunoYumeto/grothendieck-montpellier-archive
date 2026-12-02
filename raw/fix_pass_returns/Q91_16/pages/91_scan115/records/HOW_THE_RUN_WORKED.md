# How the run worked: Q91_16_91_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_16_91_115

Page: cote 91, scan 115. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:29 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=19
2026-12-02 12:39:15 UTC  CROP  P01 P01_c01.jpg scan_box=386,82,446,145 size=667x700
2026-12-02 12:39:16 UTC  CROP  P02 P02_c01.jpg scan_box=290,256,401,314 size=700x366
2026-12-02 12:39:16 UTC  CROP  P02 P02_c02.jpg scan_box=459,258,684,382 size=700x386
2026-12-02 12:39:16 UTC  CROP  P03 P03_c01.jpg scan_box=299,412,382,484 size=700x607
2026-12-02 12:39:17 UTC  CROP  P04 P04_c01.jpg scan_box=852,400,1085,476 size=700x228
2026-12-02 12:39:17 UTC  CROP  P05 P05_c01.jpg scan_box=1366,499,1637,600 size=700x261
2026-12-02 12:39:17 UTC  CROP  P06 P06_c01.jpg scan_box=357,592,444,696 size=586x700
2026-12-02 12:39:18 UTC  CROP  P07 P07_c01.jpg scan_box=647,581,969,662 size=700x176
2026-12-02 12:39:18 UTC  CROP  P08 P08_c01.jpg scan_box=1010,575,1291,669 size=700x234
2026-12-02 12:39:18 UTC  CROP  P08 P08_c02.jpg scan_box=1312,583,1634,667 size=700x183
2026-12-02 12:39:19 UTC  CROP  P09 P09_c01.jpg scan_box=459,737,591,796 size=700x313
2026-12-02 12:39:19 UTC  CROP  P11 P11_c01.jpg scan_box=758,954,891,1075 size=700x637
2026-12-02 12:39:19 UTC  CROP  P11 P11_c02.jpg scan_box=1024,961,1143,1042 size=700x476
2026-12-02 12:39:20 UTC  CROP  P12 P12_c01.jpg scan_box=794,1121,916,1262 size=606x700
2026-12-02 12:39:20 UTC  CROP  P12 P12_c02.jpg scan_box=952,1122,1206,1260 size=700x380
2026-12-02 12:39:20 UTC  CROP  P13 P13_c01.jpg scan_box=396,1347,714,1429 size=700x181
2026-12-02 12:39:21 UTC  CROP  P14 P14_c01.jpg scan_box=1154,1348,1271,1421 size=700x437
2026-12-02 12:39:21 UTC  CROP  P15 P15_c01.jpg scan_box=1381,1306,1626,1382 size=700x217 on=G03
2026-12-02 12:40:32 UTC  READINGS  places=14 letters=24 seen_sha256=0afcdad4732ed05c79fd2058d1f954d8329e48b4a918eb67d60460c700a97f3c
2026-12-02 12:48:51 UTC  APPLY  places=14 changed=11 page_sha256=ca365630deb726f510c4b9d609ecadef2f4241eaca8d5750cc9d7cf1e8711e97 answers_sha256=54ad953f45fe8b26bd5731593dbe582baca1eb309e29e2aa0744b911f5a93ba0 unknown_commands=0
2026-12-02 12:48:51 UTC  DONE  all conditions hold
2026-12-02 13:23:01 UTC  DONE  all conditions hold
```
