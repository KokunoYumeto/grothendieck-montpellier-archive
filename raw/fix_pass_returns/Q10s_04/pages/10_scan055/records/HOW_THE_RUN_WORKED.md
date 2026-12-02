# How the run worked: Q10s_04_10_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_04_10_055

Page: cote 10, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 13 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 6 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:40 UTC  PLACES  places=23 pictures=6 his=2 placed_by_map=59
2026-12-02 15:47:17 UTC  CROP  P01 P01_c01.jpg scan_box=193,53,299,121 size=700x449
2026-12-02 15:47:17 UTC  CROP  P03 P03_c01.jpg scan_box=453,118,677,195 size=700x241
2026-12-02 15:47:18 UTC  CROP  P05 P05_c01.jpg scan_box=174,204,266,256 size=700x396
2026-12-02 15:47:18 UTC  CROP  P06 P06_c01.jpg scan_box=746,203,831,254 size=700x420
2026-12-02 15:47:18 UTC  CROP  P08 P08_c01.jpg scan_box=1489,202,1634,254 size=700x251
2026-12-02 15:47:18 UTC  CROP  P09 P09_c01.jpg scan_box=363,274,463,333 size=700x413
2026-12-02 15:47:18 UTC  CROP  P11 P11_c01.jpg scan_box=742,334,905,397 size=700x271
2026-12-02 15:47:18 UTC  CROP  P14 P14_c01.jpg scan_box=387,417,481,464 size=700x350
2026-12-02 15:47:18 UTC  CROP  P15 P15_c01.jpg scan_box=407,423,479,464 size=700x399
2026-12-02 15:47:19 UTC  CROP  P17 P17_c01.jpg scan_box=320,452,571,507 size=700x153
2026-12-02 15:47:19 UTC  CROP  P17 P17_c02.jpg scan_box=687,447,991,502 size=700x127
2026-12-02 15:47:19 UTC  CROP  P20 P20_c01.jpg scan_box=901,515,1051,570 size=700x257
2026-12-02 15:47:19 UTC  CROP  P30 P30_c01.jpg scan_box=598,763,701,816 size=700x360
2026-12-02 15:47:19 UTC  CROP  P35 P35_c01.jpg scan_box=474,900,631,977 size=700x343
2026-12-02 15:47:19 UTC  CROP  P38 P38_c01.jpg scan_box=1002,974,1328,1045 size=700x152
2026-12-02 15:47:44 UTC  CROP  P38 P38_c02.jpg scan_box=1173,982,1244,1042 size=700x592
2026-12-02 15:47:44 UTC  CROP  P39 P39_c01.jpg scan_box=1326,976,1453,1043 size=700x369
2026-12-02 15:47:44 UTC  CROP  P40 P40_c01.jpg scan_box=483,1054,545,1113 size=700x666
2026-12-02 15:47:44 UTC  CROP  P47 P47_c01.jpg scan_box=1354,1167,1648,1260 size=700x221
2026-12-02 15:47:44 UTC  CROP  P48 P48_c01.jpg scan_box=366,1247,642,1333 size=700x218
2026-12-02 15:47:44 UTC  CROP  P50 P50_c01.jpg scan_box=177,1331,514,1395 size=700x133
2026-12-02 15:47:44 UTC  CROP  P51 P51_c01.jpg scan_box=1582,1495,1662,1555 size=700x525
2026-12-02 15:47:45 UTC  CROP  P55 P55_c01.jpg scan_box=1543,1763,1662,1827 size=700x376
2026-12-02 15:47:45 UTC  CROP  P58 P58_c01.jpg scan_box=180,2024,636,2110 size=700x132
2026-12-02 15:47:45 UTC  CROP  P60 P60_c01.jpg scan_box=0,1669,87,2119 size=135x700 on=page.jpg
2026-12-02 15:47:45 UTC  CROP  P60 P60_c02.jpg scan_box=49,34,166,162 size=640x700 on=page.jpg
2026-12-02 15:48:17 UTC  CROP  P60 P60_c03.jpg scan_box=18,1749,113,2051 size=220x700 on=page.jpg
2026-12-02 15:48:44 UTC  CROP  P60 P60_c04.jpg scan_box=30,1904,163,2112 size=448x700 on=page.jpg
2026-12-02 15:48:44 UTC  CROP  P60 P60_c05.jpg scan_box=30,1616,163,1938 size=289x700 on=page.jpg
2026-12-02 15:49:47 UTC  READINGS  places=23 letters=25 seen_sha256=4602b7982a4c645d1b354d750eb45ef3fa9a9a0e94b09a0219707ad6606a8177
2026-12-02 15:50:38 UTC  CROP  P60 P60_c06.jpg scan_box=26,1258,159,1662 size=230x700 on=page.jpg
2026-12-02 15:50:38 UTC  CROP  P60 P60_c07.jpg scan_box=26,925,159,1288 size=256x700 on=page.jpg
2026-12-02 15:53:54 UTC  APPLY  places=23 changed=17 page_sha256=ab396e41cf2eec21e24ab5921727fb87349bce2231146f8642c34672e7fdb27a answers_sha256=7faa8913f4cbd0ff9787c325d86072ca87daccf2173ecb65bab8f372b93826a8 unknown_commands=0
2026-12-02 15:53:54 UTC  DONE  all conditions hold
```
