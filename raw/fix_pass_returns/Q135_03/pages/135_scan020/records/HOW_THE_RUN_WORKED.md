# How the run worked: Q135_03_135_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_03_135_020

Page: cote 135, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:37 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=24
2026-12-02 12:07:43 UTC  CROP  P01 P01_c01.jpg scan_box=210,48,689,164 size=700x170
2026-12-02 12:07:44 UTC  CROP  P02 P02_c01.jpg scan_box=258,163,461,239 size=700x262
2026-12-02 12:07:44 UTC  CROP  P03 P03_c01.jpg scan_box=979,211,1262,281 size=700x173
2026-12-02 12:07:44 UTC  CROP  P06 P06_c01.jpg scan_box=1149,525,1286,590 size=700x332
2026-12-02 12:07:44 UTC  CROP  P07 P07_c01.jpg scan_box=1400,526,1630,591 size=700x198
2026-12-02 12:07:44 UTC  CROP  P08 P08_c01.jpg scan_box=613,605,773,666 size=700x267
2026-12-02 12:07:44 UTC  CROP  P10 P10_c01.jpg scan_box=1340,646,1611,714 size=700x176
2026-12-02 12:07:45 UTC  CROP  P13 P13_c01.jpg scan_box=1219,853,1288,911 size=700x588
2026-12-02 12:07:45 UTC  CROP  P14 P14_c01.jpg scan_box=321,1034,616,1219 size=700x439
2026-12-02 12:07:45 UTC  CROP  P15 P15_c01.jpg scan_box=719,1032,965,1119 size=700x248
2026-12-02 12:07:45 UTC  CROP  P15 P15_c02.jpg scan_box=848,1090,1069,1163 size=700x231
2026-12-02 12:07:45 UTC  CROP  P15 P15_c03.jpg scan_box=1035,1003,1471,1098 size=700x153
2026-12-02 12:07:45 UTC  CROP  P16 P16_c01.jpg scan_box=1052,1246,1569,1399 size=700x207
2026-12-02 12:07:46 UTC  CROP  P16 P16_c02.jpg scan_box=989,1352,1462,1461 size=700x161
2026-12-02 12:07:46 UTC  CROP  P16 P16_c03.jpg scan_box=1205,1464,1659,1572 size=700x167
2026-12-02 12:07:46 UTC  CROP  P17 P17_c01.jpg scan_box=581,1621,765,1706 size=700x323
2026-12-02 12:07:46 UTC  CROP  P18 P18_c01.jpg scan_box=827,1626,1123,1708 size=700x194
2026-12-02 12:07:46 UTC  CROP  P19 P19_c01.jpg scan_box=646,1785,738,1862 size=700x586
2026-12-02 12:07:46 UTC  CROP  P20 P20_c01.jpg scan_box=880,1852,1107,1928 size=700x234
2026-12-02 12:07:47 UTC  CROP  P21 P21_c01.jpg scan_box=1328,1894,1630,1984 size=700x209
2026-12-02 12:07:47 UTC  CROP  P23 P23_c01.jpg scan_box=1010,1970,1373,2049 size=700x152
2026-12-02 12:07:47 UTC  CROP  P24 P24_c01.jpg scan_box=848,2024,1052,2124 size=700x343
2026-12-02 12:07:47 UTC  CROP  P24 P24_c02.jpg scan_box=1100,2021,1366,2117 size=700x253
2026-12-02 12:07:47 UTC  CROP  P25 P25_c01.jpg scan_box=63,1959,188,2138 size=489x700 on=G06
2026-12-02 12:07:47 UTC  CROP  P26 P26_c01.jpg scan_box=166,2126,360,2215 size=700x321 on=G06
2026-12-02 12:09:46 UTC  READINGS  places=20 letters=39 seen_sha256=4678d1b96b8511ac7617441b4bd8f4620c27e6be941b6893bd53c31af787c7f4
2026-12-02 12:13:46 UTC  CROP  X01 X01_c01.jpg scan_box=1487,268,1596,334 size=700x424 on=G01
2026-12-02 12:16:11 UTC  APPLY  places=20 changed=9 page_sha256=93d1d7799416d10dd6ff9b33396bcabfc32e76f59ea01139dceeeac6d40ceda1 answers_sha256=bbc535a78866af27befe1adf7e63189b9aafe4961c9508f12cd0548fdb1f1ca6 unknown_commands=0
2026-12-02 12:16:12 UTC  DONE  all conditions hold
2026-12-02 12:17:37 UTC  APPLY  places=20 changed=9 page_sha256=93d1d7799416d10dd6ff9b33396bcabfc32e76f59ea01139dceeeac6d40ceda1 answers_sha256=0e06eb5426759041890c0b4f10f9ae2b973b054ac6ccbf27de463bc613b0ca23 unknown_commands=0
2026-12-02 12:17:38 UTC  DONE  all conditions hold
2026-12-02 12:19:44 UTC  DONE  all conditions hold
```
