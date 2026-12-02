# How the run worked: Q101_07_101_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_07_101_040

Page: cote 101, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:26 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=21
2026-12-02 09:25:57 UTC  CROP  P02 P02_c01.jpg scan_box=1284,370,1637,462 size=700x182
2026-12-02 09:25:57 UTC  CROP  P03 P03_c01.jpg scan_box=643,687,828,762 size=700x284
2026-12-02 09:25:57 UTC  CROP  P03 P03_c02.jpg scan_box=1443,680,1611,755 size=700x312
2026-12-02 09:25:57 UTC  CROP  P04 P04_c01.jpg scan_box=1144,796,1353,862 size=700x221
2026-12-02 09:25:58 UTC  CROP  P08 P08_c01.jpg scan_box=589,1453,702,1516 size=700x390
2026-12-02 09:25:58 UTC  CROP  P11 P11_c01.jpg scan_box=524,1535,624,1602 size=700x469 on=G04
2026-12-02 09:25:58 UTC  CROP  P12 P12_c01.jpg scan_box=1003,1795,1709,1863 size=700x67
2026-12-02 09:25:58 UTC  CROP  P13 P13_c01.jpg scan_box=793,1847,1214,1927 size=700x133
2026-12-02 09:25:58 UTC  CROP  P14 P14_c01.jpg scan_box=1249,1850,1574,1921 size=700x153
2026-12-02 09:25:58 UTC  CROP  P15 P15_c01.jpg scan_box=1579,1847,1702,1914 size=700x381
2026-12-02 09:25:59 UTC  CROP  P16 P16_c01.jpg scan_box=921,1971,1026,2043 size=700x480
2026-12-02 09:25:59 UTC  CROP  P17 P17_c01.jpg scan_box=1398,1903,1705,2005 size=700x233
2026-12-02 09:25:59 UTC  CROP  P18 P18_c01.jpg scan_box=401,2073,644,2159 size=700x248
2026-12-02 09:25:59 UTC  CROP  P19 P19_c01.jpg scan_box=691,2006,1020,2074 size=700x145
2026-12-02 09:25:59 UTC  CROP  P20 P20_c01.jpg scan_box=880,2041,1192,2126 size=700x191
2026-12-02 09:25:59 UTC  CROP  P20 P20_c02.jpg scan_box=1263,2002,1678,2104 size=700x172
2026-12-02 09:26:00 UTC  CROP  P21 P21_c01.jpg scan_box=1187,2122,1340,2192 size=700x320
2026-12-02 09:26:00 UTC  CROP  P22 P22_c01.jpg scan_box=173,578,331,705 size=700x563 on=page.jpg
2026-12-02 09:27:12 UTC  CROP  P22 P22_c02.jpg scan_box=1507,0,1732,110 size=700x342 on=page.jpg
2026-12-02 09:27:46 UTC  READINGS  places=16 letters=29 seen_sha256=5d4399a41240e2189de180c049cc42811471e131db5a3356760268d251326fcc
2026-12-02 09:30:23 UTC  APPLY  places=16 changed=6 page_sha256=80a891f9bc51fb2c9b440c5eb19caab076a06ce5155605c8c16a2cca06fa187b answers_sha256=f254e74e5c6e72bb14428b7224369c445aa244060f8523db040b9865f3108c4b unknown_commands=0
2026-12-02 09:30:24 UTC  DONE  all conditions hold
2026-12-02 09:54:50 UTC  DONE  all conditions hold
```
