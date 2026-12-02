# How the run worked: Q86_06_86_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_06_86_032

Page: cote 86, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:03:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:47 UTC  PLACES  places=16 pictures=2 his=0 placed_by_map=5
2026-12-02 11:49:47 UTC  CROP  P01 P01_c01.jpg scan_box=184,26,675,427 size=700x572
2026-12-02 11:49:48 UTC  CROP  P02 P02_c01.jpg scan_box=782,15,1103,430 size=541x700
2026-12-02 11:49:48 UTC  CROP  P04 P04_c01.jpg scan_box=591,523,755,598 size=700x320
2026-12-02 11:49:48 UTC  CROP  P05 P05_c01.jpg scan_box=170,619,576,1194 size=494x700
2026-12-02 11:49:48 UTC  CROP  P05 P05_c02.jpg scan_box=562,736,1044,951 size=700x312
2026-12-02 11:49:49 UTC  CROP  P05 P05_c03.jpg scan_box=566,937,1150,1207 size=700x324
2026-12-02 11:49:49 UTC  CROP  P05 P05_c04.jpg scan_box=168,1157,593,1462 size=700x502
2026-12-02 11:49:49 UTC  CROP  P05 P05_c05.jpg scan_box=198,1493,647,1908 size=700x647
2026-12-02 11:49:49 UTC  CROP  P05 P05_c06.jpg scan_box=975,1807,1567,1912 size=700x124
2026-12-02 11:49:49 UTC  CROP  P05 P05_c07.jpg scan_box=761,2034,1110,2323 size=700x580
2026-12-02 11:49:49 UTC  CROP  P05 P05_c08.jpg scan_box=1349,699,1658,1018 size=678x700
2026-12-02 11:50:18 UTC  CROP  P08 P08_c01.jpg scan_box=1213,1999,1281,2053 size=700x556
2026-12-02 11:50:18 UTC  CROP  P10 P10_c01.jpg scan_box=1288,2004,1362,2066 size=700x586
2026-12-02 11:50:18 UTC  CROP  P11 P11_c01.jpg scan_box=1328,1947,1411,2007 size=700x506
2026-12-02 11:50:19 UTC  CROP  P12 P12_c01.jpg scan_box=1228,1919,1292,1992 size=614x700
2026-12-02 11:50:19 UTC  CROP  P13 P13_c01.jpg scan_box=1182,1949,1251,2007 size=700x588
2026-12-02 11:50:19 UTC  CROP  P14 P14_c01.jpg scan_box=1152,2049,1217,2116 size=679x700
2026-12-02 11:50:19 UTC  CROP  P15 P15_c01.jpg scan_box=1167,2008,1230,2074 size=668x700
2026-12-02 11:50:19 UTC  CROP  P16 P16_c01.jpg scan_box=1221,2103,1286,2165 size=700x668
2026-12-02 11:50:19 UTC  CROP  P17 P17_c01.jpg scan_box=1241,2049,1316,2116 size=700x625
2026-12-02 11:51:51 UTC  READINGS  places=16 letters=31 seen_sha256=d14c2b39b454aae36681412dbfbb8c9d9ae75496ceddf6612296ffc033336e9f
2026-12-02 11:56:52 UTC  APPLY  places=16 changed=2 page_sha256=aaf234f2675696a93834454d63caeac48e0ee67b453247647f4e279453ae3fc6 answers_sha256=2e9f16835a6c28540018b9e42197e335ef4fb5a103a446b875938b1099d57cbe unknown_commands=2
2026-12-02 11:56:52 UTC  DONE  all conditions hold
2026-12-02 12:01:39 UTC  APPLY  places=16 changed=2 page_sha256=aaf234f2675696a93834454d63caeac48e0ee67b453247647f4e279453ae3fc6 answers_sha256=6280d3ac61e73142ada12188ae69b087710c474d9333ee6b7465b6030b1c1e76 unknown_commands=2
2026-12-02 12:01:39 UTC  DONE  all conditions hold
2026-12-02 12:03:25 UTC  DONE  all conditions hold
```
