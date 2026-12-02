# How the run worked: Q93_25_93_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_25_93_081

Page: cote 93, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:11 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=24
2026-12-02 08:38:53 UTC  CROP  P01 P01_c01.jpg scan_box=753,28,1002,175 size=700x413
2026-12-02 08:38:53 UTC  CROP  P01 P01_c02.jpg scan_box=365,128,682,426 size=700x658
2026-12-02 08:38:53 UTC  CROP  P02 P02_c01.jpg scan_box=173,488,515,619 size=700x268
2026-12-02 08:38:53 UTC  CROP  P03 P03_c01.jpg scan_box=175,672,470,734 size=700x147 on=G02
2026-12-02 08:38:54 UTC  CROP  P04 P04_c01.jpg scan_box=259,731,452,792 size=700x221 on=G02
2026-12-02 08:38:54 UTC  CROP  P05 P05_c01.jpg scan_box=187,797,396,966 size=700x566 on=G02
2026-12-02 08:38:54 UTC  CROP  P06 P06_c01.jpg scan_box=638,701,1310,885 size=700x192
2026-12-02 08:38:54 UTC  CROP  P07 P07_c01.jpg scan_box=148,961,310,1090 size=700x557
2026-12-02 08:38:54 UTC  CROP  P08 P08_c01.jpg scan_box=123,1104,526,1252 size=700x257
2026-12-02 08:38:55 UTC  CROP  P09 P09_c01.jpg scan_box=545,1019,720,1103 size=700x336
2026-12-02 08:38:55 UTC  CROP  P10 P10_c01.jpg scan_box=751,1023,1159,1105 size=700x141
2026-12-02 08:38:55 UTC  CROP  P11 P11_c01.jpg scan_box=697,1115,1306,1248 size=700x153
2026-12-02 08:38:55 UTC  CROP  P12 P12_c01.jpg scan_box=769,1231,1308,1382 size=700x196
2026-12-02 08:38:55 UTC  CROP  P13 P13_c01.jpg scan_box=325,1364,610,1497 size=700x327
2026-12-02 08:39:22 UTC  CROP  P02 P02_c02.jpg scan_box=544,451,622,535 size=650x700
2026-12-02 08:39:22 UTC  CROP  P11 P11_c02.jpg scan_box=1086,1054,1205,1129 size=700x441 on=G03
2026-12-02 08:39:23 UTC  CROP  P12 P12_c02.jpg scan_box=166,1260,748,1362 size=700x123
2026-12-02 08:39:23 UTC  CROP  P15 P15_c01.jpg scan_box=290,1522,707,1709 size=700x314
2026-12-02 08:39:23 UTC  CROP  P16 P16_c01.jpg scan_box=164,1786,571,1886 size=700x172
2026-12-02 08:39:23 UTC  CROP  P17 P17_c01.jpg scan_box=991,1765,1127,1830 size=700x335
2026-12-02 08:39:23 UTC  CROP  P18 P18_c01.jpg scan_box=108,1784,236,1882 size=700x536
2026-12-02 08:39:24 UTC  CROP  P20 P20_c01.jpg scan_box=263,1930,338,2035 size=500x700
2026-12-02 08:39:24 UTC  CROP  P21 P21_c01.jpg scan_box=331,1941,562,2024 size=700x252
2026-12-02 08:39:24 UTC  CROP  P22 P22_c01.jpg scan_box=638,1882,1141,2029 size=700x205
2026-12-02 08:39:24 UTC  CROP  P23 P23_c01.jpg scan_box=1098,2036,1464,2219 size=700x350
2026-12-02 08:39:25 UTC  CROP  P25 P25_c01.jpg scan_box=1108,16,1440,200 size=700x388 on=G01
2026-12-02 08:48:02 UTC  READINGS  places=22 letters=43 seen_sha256=8ca248d6a906addee03a50d8b74e0997e6e3c4c028e186410d9ac22ce78f716d
2026-12-02 08:48:52 UTC  CROP  P15 P15_c02.jpg scan_box=727,1526,1244,1674 size=700x200
2026-12-02 08:48:52 UTC  CROP  P16 P16_c02.jpg scan_box=392,1681,733,1784 size=700x211
2026-12-02 08:48:53 UTC  CROP  P18 P18_c02.jpg scan_box=698,1803,1056,1895 size=700x180
2026-12-02 08:52:25 UTC  APPLY  places=22 changed=11 page_sha256=f550cefba91fe54252ac0a8f04d1eb3e14abc018f5ce23ba0849d34ad113976e answers_sha256=3c0c5a9850ac1a023c3d6ec81f6489ea88c074af365e5360952cf0182831f243 unknown_commands=0
2026-12-02 08:52:25 UTC  DONE  all conditions hold
2026-12-02 09:32:47 UTC  DONE  all conditions hold
```
