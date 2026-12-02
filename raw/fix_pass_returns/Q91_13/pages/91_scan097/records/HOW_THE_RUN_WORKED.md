# How the run worked: Q91_13_91_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_13_91_097

Page: cote 91, scan 97. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:30 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=17
2026-12-02 09:23:37 UTC  CROP  P02 P02_c01.jpg scan_box=901,208,1177,281 size=700x185
2026-12-02 09:23:37 UTC  CROP  P03 P03_c01.jpg scan_box=976,279,1282,354 size=700x172
2026-12-02 09:23:38 UTC  CROP  P05 P05_c01.jpg scan_box=267,481,596,606 size=700x266
2026-12-02 09:23:38 UTC  CROP  P06 P06_c01.jpg scan_box=844,487,1139,577 size=700x214
2026-12-02 09:23:38 UTC  CROP  P07 P07_c01.jpg scan_box=318,729,717,805 size=700x133
2026-12-02 09:23:38 UTC  CROP  P08 P08_c01.jpg scan_box=649,822,774,939 size=700x655
2026-12-02 09:23:38 UTC  CROP  P08 P08_c02.jpg scan_box=1029,806,1256,936 size=700x401
2026-12-02 09:23:38 UTC  CROP  P09 P09_c01.jpg scan_box=696,1108,885,1230 size=700x452
2026-12-02 09:23:38 UTC  CROP  P09 P09_c02.jpg scan_box=895,1095,1240,1223 size=700x260
2026-12-02 09:23:39 UTC  CROP  P10 P10_c01.jpg scan_box=621,1271,893,1384 size=700x291
2026-12-02 09:23:39 UTC  CROP  P10 P10_c02.jpg scan_box=1282,1245,1671,1410 size=700x297
2026-12-02 09:23:39 UTC  CROP  P11 P11_c01.jpg scan_box=901,1451,1384,1549 size=700x142
2026-12-02 09:23:39 UTC  CROP  P12 P12_c01.jpg scan_box=529,1544,647,1635 size=700x540
2026-12-02 09:23:39 UTC  CROP  P16 P16_c01.jpg scan_box=930,1835,1441,1921 size=700x118
2026-12-02 09:23:39 UTC  CROP  P17 P17_c01.jpg scan_box=773,1925,1008,2136 size=700x629
2026-12-02 09:23:40 UTC  CROP  P17 P17_c02.jpg scan_box=1125,1912,1300,2003 size=700x364
2026-12-02 09:23:40 UTC  CROP  P18 P18_c01.jpg scan_box=1430,115,1576,186 size=700x340 on=G01
2026-12-02 09:23:40 UTC  CROP  X01 X01_c01.jpg scan_box=377,157,544,245 size=700x369 on=G01
2026-12-02 09:25:31 UTC  READINGS  places=13 letters=26 seen_sha256=f000e94bc220f0ae2d0026a0562dab350f91628be263db9905157005d54fd2a5
2026-12-02 09:33:37 UTC  APPLY  places=13 changed=12 page_sha256=66504dd896a86bd7d07bfce58ea85c4f548712ef3756da8f56d26e44c16b0937 answers_sha256=1a5ef23cc4996104e8f5e7914d49b03a041fb0613edc0226a5ff57f03496230b unknown_commands=0
2026-12-02 09:33:37 UTC  DONE  all conditions hold
2026-12-02 09:40:28 UTC  DONE  all conditions hold
```
