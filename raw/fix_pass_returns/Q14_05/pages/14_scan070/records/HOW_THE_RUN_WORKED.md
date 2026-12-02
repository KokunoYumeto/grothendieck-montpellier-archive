# How the run worked: Q14_05_14_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_05_14_070

Page: cote 14, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:32 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=18
2026-12-02 12:47:01 UTC  CROP  P01 P01_c01.jpg scan_box=807,63,1086,161 size=700x246
2026-12-02 12:47:02 UTC  CROP  P02 P02_c01.jpg scan_box=612,415,824,527 size=700x370
2026-12-02 12:47:02 UTC  CROP  P02 P02_c02.jpg scan_box=896,532,1091,672 size=700x503
2026-12-02 12:47:02 UTC  CROP  P02 P02_c03.jpg scan_box=935,250,1054,370 size=694x700
2026-12-02 12:47:03 UTC  CROP  P03 P03_c01.jpg scan_box=996,668,1458,756 size=700x133
2026-12-02 12:47:03 UTC  CROP  P04 P04_c01.jpg scan_box=1004,770,1139,834 size=700x332
2026-12-02 12:47:03 UTC  CROP  P05 P05_c01.jpg scan_box=901,808,1130,881 size=700x223
2026-12-02 12:47:04 UTC  CROP  P05 P05_c02.jpg scan_box=343,860,980,922 size=700x68
2026-12-02 12:47:04 UTC  CROP  P06 P06_c01.jpg scan_box=467,886,848,1001 size=700x211
2026-12-02 12:47:04 UTC  CROP  P08 P08_c01.jpg scan_box=1164,1099,1334,1183 size=700x346
2026-12-02 12:47:05 UTC  CROP  P09 P09_c01.jpg scan_box=1310,1089,1464,1164 size=700x341 on=G03
2026-12-02 12:47:05 UTC  CROP  P10 P10_c01.jpg scan_box=258,1231,553,1311 size=700x190
2026-12-02 12:47:06 UTC  CROP  P11 P11_c01.jpg scan_box=548,1177,670,1259 size=700x470
2026-12-02 12:47:06 UTC  CROP  P12 P12_c01.jpg scan_box=947,1212,1097,1291 size=700x369
2026-12-02 12:47:06 UTC  CROP  P13 P13_c01.jpg scan_box=464,1360,529,1419 size=700x635
2026-12-02 12:47:07 UTC  CROP  P14 P14_c01.jpg scan_box=1140,1300,1255,1421 size=665x700
2026-12-02 12:47:07 UTC  CROP  P15 P15_c01.jpg scan_box=274,1579,361,1634 size=700x443
2026-12-02 12:47:07 UTC  CROP  P16 P16_c01.jpg scan_box=612,1626,987,1723 size=700x181
2026-12-02 12:47:08 UTC  CROP  P17 P17_c01.jpg scan_box=1372,1688,1637,1780 size=700x243
2026-12-02 12:48:48 UTC  READINGS  places=17 letters=34 seen_sha256=9638e126b1be6d415dc16e26d121aba2e287b676d34c7245a981415ad1745ad4
2026-12-02 12:51:48 UTC  CROP  P05 P05_c03.jpg scan_box=1137,831,1585,898 size=700x105
2026-12-02 12:53:50 UTC  APPLY  places=17 changed=8 page_sha256=e3dc34c39b6deaa58e9de112417665e4d4135e3566d20be581d15b3acb8556f3 answers_sha256=27f1104e65074a13a230628c3b56db4805de7dfa4bd3f99381575d52167e8eb4 unknown_commands=0
2026-12-02 12:53:50 UTC  DONE  all conditions hold
2026-12-02 12:56:04 UTC  DONE  all conditions hold
```
