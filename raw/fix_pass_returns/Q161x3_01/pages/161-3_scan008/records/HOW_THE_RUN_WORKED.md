# How the run worked: Q161x3_01_161-3_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_01_161-3_008

Page: cote 161-3, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:50 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=27
2026-12-02 09:36:34 UTC  CROP  P04 P04_c01.jpg scan_box=217,602,602,703 size=700x184 on=G03
2026-12-02 09:36:34 UTC  CROP  P05 P05_c01.jpg scan_box=107,702,747,774 size=700x79 on=G03
2026-12-02 09:36:34 UTC  CROP  P09 P09_c01.jpg scan_box=228,1009,733,1147 size=700x191 on=G03
2026-12-02 09:36:34 UTC  CROP  P10 P10_c01.jpg scan_box=910,102,1177,230 size=700x336 on=G01
2026-12-02 09:36:34 UTC  CROP  P11 P11_c01.jpg scan_box=1232,45,1349,115 size=700x419 on=G01
2026-12-02 09:36:35 UTC  CROP  P12 P12_c01.jpg scan_box=1468,46,1520,109 size=578x700 on=G01
2026-12-02 09:36:35 UTC  CROP  P13 P13_c01.jpg scan_box=1051,256,1410,444 size=700x367 on=G01
2026-12-02 09:36:35 UTC  CROP  P13 P13_c02.jpg scan_box=1378,272,1603,379 size=700x333 on=G01
2026-12-02 09:36:35 UTC  CROP  P14 P14_c01.jpg scan_box=1111,529,1541,615 size=700x140
2026-12-02 09:36:35 UTC  CROP  P15 P15_c01.jpg scan_box=999,652,1708,767 size=700x114
2026-12-02 09:36:36 UTC  CROP  P15 P15_c02.jpg scan_box=1104,755,1698,950 size=700x230
2026-12-02 09:36:36 UTC  CROP  P15 P15_c03.jpg scan_box=1110,945,1708,1072 size=700x149
2026-12-02 09:36:36 UTC  CROP  P17 P17_c01.jpg scan_box=424,1320,631,1432 size=700x379
2026-12-02 09:36:36 UTC  CROP  P18 P18_c01.jpg scan_box=1064,1330,1180,1403 size=700x441
2026-12-02 09:36:36 UTC  CROP  P19 P19_c01.jpg scan_box=510,1426,969,1543 size=700x178
2026-12-02 09:36:37 UTC  CROP  P23 P23_c01.jpg scan_box=758,1707,1052,1800 size=700x221
2026-12-02 09:36:37 UTC  CROP  P24 P24_c01.jpg scan_box=1218,1717,1466,1823 size=700x299
2026-12-02 09:36:37 UTC  CROP  P27 P27_c01.jpg scan_box=167,1921,742,2056 size=700x164
2026-12-02 09:36:37 UTC  CROP  P27 P27_c02.jpg scan_box=748,1943,1188,2182 size=700x380
2026-12-02 09:36:37 UTC  CROP  P28 P28_c01.jpg scan_box=1160,100,1656,183 size=700x117 on=G01
2026-12-02 09:38:26 UTC  READINGS  places=16 letters=32 seen_sha256=8619f09a5cdfdba211f36021cf209c33d0436381b6ca8a723e74c56138289a80
2026-12-02 09:39:29 UTC  CROP  P15 P15_c04.jpg scan_box=1474,846,1614,951 size=700x525
2026-12-02 09:39:29 UTC  CROP  P19 P19_c02.jpg scan_box=884,1455,969,1556 size=589x700
2026-12-02 09:39:29 UTC  CROP  X01 X01_c01.jpg scan_box=586,702,803,779 size=700x248 on=G03
2026-12-02 09:41:23 UTC  APPLY  places=16 changed=7 page_sha256=b55b0844ff94bf95e26202495aa6abd7a4c34a959a3f0fb7a87997df89d50817 answers_sha256=1137a1613eaa3f8ba0d2146b6cf9817038a5185fb01899c67f8e7ce6e349f071 unknown_commands=0
2026-12-02 09:41:23 UTC  DONE  all conditions hold
2026-12-02 09:46:16 UTC  DONE  all conditions hold
```
