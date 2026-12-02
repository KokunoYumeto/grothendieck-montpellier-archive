# How the run worked: Q161x4_03_161-4_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_03_161-4_013

Page: cote 161-4, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 16 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:08 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=28
2026-12-02 09:06:36 UTC  CROP  P01 P01_c01.jpg scan_box=142,14,661,132 size=700x159
2026-12-02 09:06:36 UTC  CROP  P02 P02_c01.jpg scan_box=305,38,666,112 size=700x143
2026-12-02 09:06:36 UTC  CROP  P04 P04_c01.jpg scan_box=1180,77,1415,169 size=700x274
2026-12-02 09:06:36 UTC  CROP  P05 P05_c01.jpg scan_box=84,231,157,298 size=700x642
2026-12-02 09:06:36 UTC  CROP  P08 P08_c01.jpg scan_box=78,344,405,399 size=700x118
2026-12-02 09:06:37 UTC  CROP  P09 P09_c01.jpg scan_box=355,329,723,395 size=700x126
2026-12-02 09:06:37 UTC  CROP  P10 P10_c01.jpg scan_box=815,320,1030,393 size=700x238
2026-12-02 09:06:37 UTC  CROP  P11 P11_c01.jpg scan_box=1360,330,1570,389 size=700x197
2026-12-02 09:06:37 UTC  CROP  P12 P12_c01.jpg scan_box=937,326,1396,510 size=700x281
2026-12-02 09:06:37 UTC  CROP  P13 P13_c01.jpg scan_box=407,519,492,565 size=700x379
2026-12-02 09:06:37 UTC  CROP  P15 P15_c01.jpg scan_box=275,753,472,828 size=700x266
2026-12-02 09:06:38 UTC  CROP  P16 P16_c01.jpg scan_box=1370,785,1472,837 size=700x357
2026-12-02 09:06:38 UTC  CROP  P17 P17_c01.jpg scan_box=296,824,929,926 size=700x113
2026-12-02 09:06:38 UTC  CROP  P18 P18_c01.jpg scan_box=1037,720,1331,824 size=700x248
2026-12-02 09:06:38 UTC  CROP  P21 P21_c01.jpg scan_box=407,1196,525,1274 size=700x463
2026-12-02 09:06:38 UTC  CROP  P22 P22_c01.jpg scan_box=545,1207,647,1267 size=700x412
2026-12-02 09:06:38 UTC  CROP  P23 P23_c01.jpg scan_box=837,1196,943,1249 size=700x350
2026-12-02 09:06:39 UTC  CROP  P27 P27_c01.jpg scan_box=926,1544,1149,1619 size=700x235
2026-12-02 09:06:39 UTC  CROP  P30 P30_c01.jpg scan_box=6,445,144,647 size=478x700 on=G02
2026-12-02 09:06:39 UTC  CROP  P31 P31_c01.jpg scan_box=11,2087,149,2190 size=700x522
2026-12-02 09:08:14 UTC  CROP  P02 P02_c02.jpg scan_box=184,11,619,72 size=700x98
2026-12-02 09:08:14 UTC  CROP  P04 P04_c02.jpg scan_box=1395,78,1637,126 size=700x139
2026-12-02 09:08:14 UTC  CROP  P31 P31_c02.jpg scan_box=11,9,221,284 size=535x700 on=G01
2026-12-02 09:08:14 UTC  CROP  P14 P14_c01.jpg scan_box=158,575,352,635 size=700x216
2026-12-02 09:09:03 UTC  READINGS  places=25 letters=50 seen_sha256=22df7e77f16cc81a46d7492421e15b94556f057bb42406f092038a4976685ec0
2026-12-02 09:09:51 UTC  CROP  P28 P28_c01.jpg scan_box=247,1615,345,1669 size=700x386
2026-12-02 09:09:52 UTC  CROP  X01 X01_c01.jpg scan_box=480,841,770,934 size=700x224 on=G03
2026-12-02 09:09:52 UTC  CROP  X02 X02_c01.jpg scan_box=578,1323,704,1403 size=700x444 on=G04
2026-12-02 09:09:52 UTC  CROP  X03 X03_c01.jpg scan_box=11,23,315,122 size=700x228 on=page.jpg
2026-12-02 09:13:19 UTC  APPLY  places=25 changed=8 page_sha256=ce1e04550cdc1aa66cb1a39ebfc765c19b6e08931afc35a9a3d1e983b95efa30 answers_sha256=7ae43ba6d6e93cc7cc51d264e71d4943055293c33eda41b8b817b9949c163d72 unknown_commands=0
2026-12-02 09:13:19 UTC  DONE  all conditions hold
2026-12-02 09:44:12 UTC  DONE  all conditions hold
```
