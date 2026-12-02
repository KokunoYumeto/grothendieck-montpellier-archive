# How the run worked: Q19_08_19_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_08_19_046

Page: cote 19, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:50 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=19
2026-12-02 12:38:31 UTC  CROP  P01 P01_c01.jpg scan_box=914,511,993,571 size=700x532
2026-12-02 12:38:31 UTC  CROP  P06 P06_c01.jpg scan_box=1068,1538,1499,1622 size=700x136
2026-12-02 12:38:32 UTC  CROP  P06 P06_c02.jpg scan_box=1251,1486,1728,1562 size=700x112
2026-12-02 12:38:32 UTC  CROP  P07 P07_c01.jpg scan_box=410,1590,591,1694 size=700x402
2026-12-02 12:38:32 UTC  CROP  P07 P07_c02.jpg scan_box=249,51,811,194 size=700x178 on=page.jpg
2026-12-02 12:38:32 UTC  CROP  P08 P08_c01.jpg scan_box=1508,1743,1728,1843 size=700x318
2026-12-02 12:38:33 UTC  CROP  P09 P09_c01.jpg scan_box=776,1858,1102,1944 size=700x185
2026-12-02 12:38:33 UTC  CROP  P10 P10_c01.jpg scan_box=254,1943,494,2047 size=700x303
2026-12-02 12:38:33 UTC  CROP  P11 P11_c01.jpg scan_box=607,1968,834,2036 size=700x210
2026-12-02 12:38:33 UTC  CROP  P12 P12_c01.jpg scan_box=1158,1964,1543,2049 size=700x155
2026-12-02 12:38:34 UTC  CROP  P14 P14_c01.jpg scan_box=1139,2118,1522,2192 size=700x135
2026-12-02 12:38:34 UTC  CROP  P15 P15_c01.jpg scan_box=1531,2065,1723,2194 size=700x470
2026-12-02 12:38:34 UTC  CROP  P16 P16_c01.jpg scan_box=417,2175,836,2234 size=700x99
2026-12-02 12:38:35 UTC  CROP  P17 P17_c01.jpg scan_box=805,2169,1093,2234 size=700x158
2026-12-02 12:38:35 UTC  CROP  P18 P18_c01.jpg scan_box=1083,2158,1364,2223 size=700x162
2026-12-02 12:38:35 UTC  CROP  P19 P19_c01.jpg scan_box=1315,2164,1730,2227 size=700x106
2026-12-02 12:38:35 UTC  CROP  P20 P20_c01.jpg scan_box=106,2002,432,2233 size=700x496 on=G04
2026-12-02 12:38:36 UTC  CROP  P20 P20_c02.jpg scan_box=375,1862,717,2121 size=700x530 on=G03
2026-12-02 12:38:36 UTC  CROP  P21 P21_c01.jpg scan_box=3,2037,226,2195 size=700x496 on=page.jpg
2026-12-02 12:40:26 UTC  CROP  P14 P14_c02.jpg scan_box=644,862,1155,989 size=700x174 on=page.jpg
2026-12-02 12:42:17 UTC  CROP  P20 P20_c03.jpg scan_box=0,2029,332,2235 size=700x434 on=page.jpg
2026-12-02 12:42:45 UTC  READINGS  places=16 letters=31 seen_sha256=8fe9e6252b4e2862220af61974c7f1feea9c955ce303c242b030baaf28302e29
2026-12-02 12:45:09 UTC  CROP  P20 P20_c04.jpg scan_box=183,1906,663,2229 size=700x471 on=G04
2026-12-02 12:48:45 UTC  APPLY  places=16 changed=7 page_sha256=28bebce93eae47ba00009bdd625e79eff03f3a67ed58703d073607cd12a2b772 answers_sha256=039e40b5a2a642f3c1407d57ddc655f13d0b94b9171ea5d9ef87d4fd3b0f5c68 unknown_commands=0
2026-12-02 12:48:45 UTC  DONE  all conditions hold
2026-12-02 12:51:36 UTC  DONE  all conditions hold
```
