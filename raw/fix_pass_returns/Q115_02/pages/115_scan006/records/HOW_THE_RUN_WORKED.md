# How the run worked: Q115_02_115_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_02_115_006

Page: cote 115, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:44 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=12
2026-12-02 09:19:55 UTC  CROP  P01 P01_c01.jpg scan_box=1529,65,1954,212 size=700x242
2026-12-02 09:19:55 UTC  CROP  P03 P03_c01.jpg scan_box=1559,238,2214,387 size=700x159
2026-12-02 09:19:55 UTC  CROP  P04 P04_c01.jpg scan_box=1714,382,2012,536 size=700x362
2026-12-02 09:19:55 UTC  CROP  P05 P05_c01.jpg scan_box=1684,533,2014,717 size=700x390
2026-12-02 09:19:55 UTC  CROP  P06 P06_c01.jpg scan_box=682,235,970,314 size=700x192
2026-12-02 09:19:55 UTC  CROP  P06 P06_c02.jpg scan_box=617,768,941,897 size=700x279
2026-12-02 09:19:55 UTC  CROP  P06 P06_c03.jpg scan_box=91,772,384,878 size=700x253
2026-12-02 09:19:56 UTC  CROP  P06 P06_c04.jpg scan_box=1212,774,1552,880 size=700x218
2026-12-02 09:19:56 UTC  CROP  P07 P07_c01.jpg scan_box=96,1765,271,1857 size=700x368
2026-12-02 09:19:56 UTC  CROP  P09 P09_c01.jpg scan_box=122,1967,444,2085 size=700x257
2026-12-02 09:19:56 UTC  CROP  P10 P10_c01.jpg scan_box=515,1682,1151,1909 size=700x250
2026-12-02 09:19:56 UTC  CROP  P11 P11_c01.jpg scan_box=1362,1732,1674,1834 size=700x229
2026-12-02 09:19:56 UTC  CROP  P12 P12_c01.jpg scan_box=924,1878,1151,2208 size=482x700
2026-12-02 09:19:57 UTC  CROP  P12 P12_c02.jpg scan_box=1084,2083,1848,2222 size=700x127
2026-12-02 09:19:57 UTC  CROP  P12 P12_c03.jpg scan_box=582,2309,1258,2463 size=700x159
2026-12-02 09:19:57 UTC  CROP  P12 P12_c04.jpg scan_box=1374,2314,2060,2440 size=700x129
2026-12-02 09:20:50 UTC  READINGS  places=10 letters=20 seen_sha256=62aa59af9555874fa12e6db5d8a8023352f601f2b8d9224eef2273302719ba41
2026-12-02 09:21:17 UTC  CROP  P03 P03_c02.jpg scan_box=1614,268,1691,326 size=700x527
2026-12-02 09:21:17 UTC  CROP  P12 P12_c05.jpg scan_box=1016,1965,1105,2080 size=542x700
2026-12-02 09:22:48 UTC  APPLY  places=10 changed=1 page_sha256=87a9d3eef343ea7d2282159eda8ffbffb81ec8a74cfcce01d1b6d4931ae52257 answers_sha256=18ec3be54b9ed1bbfa333deb5998e408fa05ff9b7a3e07c520fb3b83eef5d156 unknown_commands=0
2026-12-02 09:22:48 UTC  DONE  all conditions hold
2026-12-02 09:44:57 UTC  DONE  all conditions hold
```
