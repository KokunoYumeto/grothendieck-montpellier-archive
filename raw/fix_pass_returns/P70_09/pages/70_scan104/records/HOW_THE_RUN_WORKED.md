# How the run worked: P70_09_70_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_09_70_104

Page: cote 70, scan 104. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 1 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:04 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=22
2026-12-02 08:00:29 UTC  CROP  P01 P01_c01.jpg scan_box=1140,2224,1459,2325 size=700x222 on=G06
2026-12-02 08:00:29 UTC  CROP  P01 P01_c02.jpg scan_box=671,2233,1039,2330 size=700x185 on=G06
2026-12-02 08:00:29 UTC  CROP  P02 P02_c01.jpg scan_box=994,2114,1272,2238 size=700x312 on=G06
2026-12-02 08:00:29 UTC  CROP  P02 P02_c02.jpg scan_box=91,2109,285,2228 size=700x429 on=G06
2026-12-02 08:00:29 UTC  CROP  P03 P03_c01.jpg scan_box=1138,1892,1452,2030 size=700x308 on=G05
2026-12-02 08:00:29 UTC  CROP  P04 P04_c01.jpg scan_box=731,1975,1046,2115 size=700x311 on=G05
2026-12-02 08:00:29 UTC  CROP  P04 P04_c02.jpg scan_box=906,1740,1122,1867 size=700x412 on=G05
2026-12-02 08:00:30 UTC  CROP  P04 P04_c03.jpg scan_box=200,1813,644,2086 size=700x430 on=G05
2026-12-02 08:00:30 UTC  CROP  P05 P05_c01.jpg scan_box=917,1478,1121,1575 size=700x333 on=G04
2026-12-02 08:00:30 UTC  CROP  P06 P06_c01.jpg scan_box=27,1373,354,1513 size=700x300 on=G04
2026-12-02 08:00:30 UTC  CROP  P07 P07_c01.jpg scan_box=609,1291,772,1408 size=700x502 on=G04
2026-12-02 08:00:30 UTC  CROP  P08 P08_c01.jpg scan_box=1246,995,1470,1171 size=700x550 on=G04
2026-12-02 08:00:30 UTC  CROP  P09 P09_c01.jpg scan_box=798,963,1115,1176 size=700x470 on=G03
2026-12-02 08:00:30 UTC  CROP  P10 P10_c01.jpg scan_box=431,816,685,1044 size=700x628 on=G03
2026-12-02 08:00:30 UTC  CROP  P10 P10_c02.jpg scan_box=271,706,619,834 size=700x257 on=G03
2026-12-02 08:00:31 UTC  CROP  P10 P10_c03.jpg scan_box=41,493,243,654 size=700x558 on=G02
2026-12-02 08:00:31 UTC  CROP  P11 P11_c01.jpg scan_box=1362,726,1500,925 size=485x700 on=G03
2026-12-02 08:00:31 UTC  CROP  P13 P13_c01.jpg scan_box=976,662,1241,741 size=700x209 on=G03
2026-12-02 08:00:31 UTC  CROP  P14 P14_c01.jpg scan_box=438,545,703,660 size=700x304 on=G02
2026-12-02 08:00:31 UTC  CROP  P16 P16_c01.jpg scan_box=470,403,862,496 size=700x166 on=G02
2026-12-02 08:00:31 UTC  CROP  P17 P17_c01.jpg scan_box=402,338,543,428 size=700x447 on=G01
2026-12-02 08:00:31 UTC  CROP  P17 P17_c02.jpg scan_box=788,346,977,405 size=700x219 on=G01
2026-12-02 08:00:32 UTC  CROP  P18 P18_c01.jpg scan_box=815,251,1039,345 size=700x294 on=G01
2026-12-02 08:00:32 UTC  CROP  P20 P20_c01.jpg scan_box=1279,122,1419,229 size=700x535 on=G01
2026-12-02 08:00:32 UTC  CROP  P20 P20_c02.jpg scan_box=804,135,972,220 size=700x354 on=G01
2026-12-02 08:00:32 UTC  CROP  P22 P22_c01.jpg scan_box=66,128,422,223 size=700x187 on=G01
2026-12-02 08:01:37 UTC  READINGS  places=22 letters=44 seen_sha256=a34761d47557bb6c25a1b80901184a6f744470918f1630c20c6d05693fcbc63c
2026-12-02 08:03:04 UTC  CROP  P05 P05_c02.jpg scan_box=280,1559,453,1648 size=700x360 on=G04
2026-12-02 08:03:04 UTC  CROP  P10 P10_c04.jpg scan_box=509,711,612,801 size=700x612 on=G03
2026-12-02 08:05:28 UTC  APPLY  places=22 changed=8 page_sha256=ab3cea3c8ca5990db2eb7f7045df101069f063ebbede1e30da060429744a2c15 answers_sha256=6ccd7c9162d759e17ba81b15d6a98dbac46cde850ea5aa83d955f601d1f3b473 unknown_commands=0
2026-12-02 08:05:28 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:06:17 UTC  CROP-REFUSED  P21 used=28 cap=28
2026-12-02 08:07:31 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=22
2026-12-02 08:07:32 UTC  CROP  P21 P21_c01.jpg scan_box=713,73,775,261 size=231x700 on=G01
2026-12-02 08:13:47 UTC  APPLY  places=22 changed=8 page_sha256=ab3cea3c8ca5990db2eb7f7045df101069f063ebbede1e30da060429744a2c15 answers_sha256=382079c96a44fe157bda7337a5676332609ac875a713e3e83687d40f4b9d37b4 unknown_commands=0
2026-12-02 08:13:48 UTC  DONE  all conditions hold
2026-12-02 08:28:51 UTC  DONE  all conditions hold
```
