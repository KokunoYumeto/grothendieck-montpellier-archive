# How the run worked: Q43_04_43_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_04_43_165

Page: cote 43, scan 165. Written by tools/done.py from out/progress.log, 2026-12-02 09:30:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:36 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=15
2026-12-02 08:46:56 UTC  CROP  P01 P01_c01.jpg scan_box=24,16,693,425 size=700x428
2026-12-02 08:46:56 UTC  CROP  P01 P01_c02.jpg scan_box=678,26,1226,425 size=700x510
2026-12-02 08:46:56 UTC  CROP  P01 P01_c03.jpg scan_box=1192,28,1664,409 size=700x565
2026-12-02 08:46:56 UTC  CROP  P01 P01_c04.jpg scan_box=660,442,1255,644 size=700x238
2026-12-02 08:46:56 UTC  CROP  P01 P01_c05.jpg scan_box=1203,503,1642,727 size=700x357
2026-12-02 08:46:57 UTC  CROP  P02 P02_c01.jpg scan_box=581,855,1244,984 size=700x136 on=G01
2026-12-02 08:46:57 UTC  CROP  P03 P03_c01.jpg scan_box=631,996,1335,1166 size=700x169 on=G01
2026-12-02 08:46:57 UTC  CROP  P04 P04_c01.jpg scan_box=257,1321,352,1388 size=700x494 on=G02
2026-12-02 08:46:57 UTC  CROP  P07 P07_c01.jpg scan_box=252,1428,548,1490 size=700x147 on=G02
2026-12-02 08:46:57 UTC  CROP  P09 P09_c01.jpg scan_box=367,1647,496,1734 size=700x472
2026-12-02 08:46:57 UTC  CROP  P09 P09_c02.jpg scan_box=704,1632,965,1735 size=700x276
2026-12-02 08:46:57 UTC  CROP  P11 P11_c01.jpg scan_box=779,1744,936,1818 size=700x330
2026-12-02 08:46:58 UTC  CROP  P15 P15_c01.jpg scan_box=434,1909,688,1992 size=700x229
2026-12-02 08:46:58 UTC  CROP  P15 P15_c02.jpg scan_box=847,1909,1314,1984 size=700x112
2026-12-02 08:46:58 UTC  CROP  P17 P17_c01.jpg scan_box=1102,1384,1648,1646 size=700x336 on=G02
2026-12-02 08:46:58 UTC  CROP  P18 P18_c01.jpg scan_box=1091,1632,1650,1745 size=700x142 on=G03
2026-12-02 08:48:25 UTC  CROP  P03 P03_c02.jpg scan_box=1013,1067,1381,1160 size=700x177 on=G01
2026-12-02 08:49:33 UTC  READINGS  places=12 letters=23 seen_sha256=4901e96810a56b062a78b7efd30c18addb790fefd3c34b51f31df3d322493fab
2026-12-02 08:52:18 UTC  CROP-REFUSED  P15 used=17 cap=17
2026-12-02 08:52:18 UTC  CROP  X01 X01_c01.jpg scan_box=1141,1321,1245,1382 size=700x411 on=G02
2026-12-02 08:54:02 UTC  APPLY  places=12 changed=10 page_sha256=b405329a3e119644d0a2b752fad7e58dfaf2de14d07bb9f42d1f4f2a33c8bfd2 answers_sha256=71a35cf3017ab207a3e81d1e199c34f11df8ea9ed1a8c40a4dbb0effee954f05 unknown_commands=0
2026-12-02 08:54:02 UTC  DONE  all conditions hold
2026-12-02 09:30:47 UTC  DONE  all conditions hold
```
