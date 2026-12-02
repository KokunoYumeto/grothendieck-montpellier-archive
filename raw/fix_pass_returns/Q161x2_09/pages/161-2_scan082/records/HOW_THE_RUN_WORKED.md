# How the run worked: Q161x2_09_161-2_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_09_161-2_082

Page: cote 161-2, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:24 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=13
2026-12-02 08:29:13 UTC  CROP  P01 P01_c01.jpg scan_box=325,104,469,201 size=700x472
2026-12-02 08:29:13 UTC  CROP  P04 P04_c01.jpg scan_box=489,585,735,698 size=700x322 on=G02
2026-12-02 08:29:13 UTC  CROP  P05 P05_c01.jpg scan_box=1063,714,1345,786 size=700x179 on=G03
2026-12-02 08:29:13 UTC  CROP  P06 P06_c01.jpg scan_box=210,797,544,893 size=700x201 on=G03
2026-12-02 08:29:13 UTC  CROP  P07 P07_c01.jpg scan_box=723,794,921,899 size=700x371 on=G03
2026-12-02 08:29:13 UTC  CROP  P07 P07_c02.jpg scan_box=915,871,1258,983 size=700x229 on=G03
2026-12-02 08:29:14 UTC  CROP  P08 P08_c01.jpg scan_box=737,997,1210,1061 size=700x95 on=G04
2026-12-02 08:29:14 UTC  CROP  P08 P08_c02.jpg scan_box=823,1056,1294,1115 size=700x88 on=G04
2026-12-02 08:29:14 UTC  CROP  P09 P09_c01.jpg scan_box=344,991,689,1093 size=700x207 on=G04
2026-12-02 08:29:14 UTC  CROP  P10 P10_c01.jpg scan_box=1058,1154,1656,1254 size=700x117
2026-12-02 08:29:14 UTC  CROP  P11 P11_c01.jpg scan_box=435,1238,845,1381 size=700x244
2026-12-02 08:29:14 UTC  CROP  P12 P12_c01.jpg scan_box=211,1381,940,1528 size=700x141
2026-12-02 08:29:15 UTC  CROP  P13 P13_c01.jpg scan_box=397,1533,900,1604 size=700x99
2026-12-02 08:29:15 UTC  CROP  P15 P15_c01.jpg scan_box=1064,234,1642,368 size=700x162 on=G01
2026-12-02 08:29:15 UTC  CROP  P15 P15_c02.jpg scan_box=1186,367,1671,491 size=700x179 on=G01
2026-12-02 08:29:15 UTC  CROP  P15 P15_c03.jpg scan_box=1208,472,1655,535 size=700x99 on=G02
2026-12-02 08:30:24 UTC  CROP  P05 P05_c02.jpg scan_box=1093,719,1268,785 size=700x264 on=G03
2026-12-02 08:30:24 UTC  CROP  P08 P08_c03.jpg scan_box=927,1060,1109,1102 size=700x162 on=G04
2026-12-02 08:30:24 UTC  CROP  P16 P16_c01.jpg scan_box=1180,656,1648,722 size=700x99 on=G02
2026-12-02 08:30:24 UTC  CROP  P01 P01_c02.jpg scan_box=494,160,828,234 size=700x155 on=G01
2026-12-02 08:31:12 UTC  READINGS  places=12 letters=23 seen_sha256=2b8120769b25568dc7c1daf7d880cb67594369bcdf7a77a968c946e34e356f8f
2026-12-02 08:32:52 UTC  APPLY  places=12 changed=2 page_sha256=5064d9cab4c52adcff4bdf07dedd3023efa64aef6f7b75b2eab64f58b518e121 answers_sha256=16e3d3aa263987477e85d2764ba4613dc6d281ff744777b17196fad8ea2e5712 unknown_commands=0
2026-12-02 08:32:52 UTC  DONE  all conditions hold
2026-12-02 09:05:15 UTC  DONE  all conditions hold
```
