# How the run worked: Q12s_09_12_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_09_12_122

Page: cote 12, scan 122. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:18 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-02 15:44:47 UTC  CROP  P01 P01_c01.jpg scan_box=377,75,556,156 size=700x317 on=G01
2026-12-02 15:44:47 UTC  CROP  P03 P03_c01.jpg scan_box=261,181,598,462 size=700x584 on=G02
2026-12-02 15:44:48 UTC  CROP  P04 P04_c01.jpg scan_box=789,162,1150,228 size=700x128 on=G02
2026-12-02 15:44:48 UTC  CROP  P06 P06_c01.jpg scan_box=816,336,927,413 size=700x486 on=G02
2026-12-02 15:44:48 UTC  CROP  P06 P06_c02.jpg scan_box=1228,332,1629,409 size=700x134 on=G02
2026-12-02 15:44:48 UTC  CROP  P07 P07_c01.jpg scan_box=572,510,863,600 size=700x216 on=G02
2026-12-02 15:44:48 UTC  CROP  P08 P08_c01.jpg scan_box=732,517,1352,605 size=700x99 on=G02
2026-12-02 15:44:48 UTC  CROP  P10 P10_c01.jpg scan_box=247,759,354,833 size=700x484 on=G03
2026-12-02 15:44:49 UTC  CROP  P11 P11_c01.jpg scan_box=516,761,798,848 size=700x216 on=G03
2026-12-02 15:44:49 UTC  CROP  P11 P11_c02.jpg scan_box=928,746,1452,848 size=700x136 on=G03
2026-12-02 15:44:49 UTC  CROP  P13 P13_c01.jpg scan_box=707,879,1059,970 size=700x181 on=G03
2026-12-02 15:44:49 UTC  CROP  P15 P15_c01.jpg scan_box=1438,953,1659,1032 size=700x250 on=G03
2026-12-02 15:44:49 UTC  CROP  P16 P16_c01.jpg scan_box=1408,1039,1660,1121 size=700x228 on=G03
2026-12-02 15:44:50 UTC  CROP  P17 P17_c01.jpg scan_box=102,1169,674,1242 size=700x89 on=G04
2026-12-02 15:44:50 UTC  CROP  P18 P18_c01.jpg scan_box=290,1252,619,1316 size=700x136 on=G04
2026-12-02 15:47:35 UTC  READINGS  places=13 letters=15 seen_sha256=eca6a4a12ae2329ef0f3dc3afca785c1de20aacd5ed48ecf54d008d775424dd6
2026-12-02 15:48:26 UTC  CROP  P06 P06_c03.jpg scan_box=1422,332,1537,412 size=700x487 on=G02
2026-12-02 15:48:27 UTC  CROP  P08 P08_c02.jpg scan_box=1051,514,1169,614 size=700x593 on=G02
2026-12-02 15:52:10 UTC  APPLY  places=13 changed=4 page_sha256=2b4c40f0d6f30453dab8e6914daf06510609d99c4aa0c1e1d9c9f44bfc4517d3 answers_sha256=3e4a25bf773d729064ab263a38ac50c7c56ac744dded89f2a3b2a96feb033e40 unknown_commands=0
2026-12-02 15:52:10 UTC  DONE  all conditions hold
```
