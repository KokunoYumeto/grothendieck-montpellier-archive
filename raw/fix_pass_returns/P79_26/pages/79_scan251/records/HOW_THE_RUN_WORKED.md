# How the run worked: P79_26_79_251

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_26_79_251

Page: cote 79, scan 251. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:24 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=24
2026-12-02 08:30:19 UTC  CROP  P02 P02_c01.jpg scan_box=1202,86,1276,165 size=656x700
2026-12-02 08:30:19 UTC  CROP  P04 P04_c01.jpg scan_box=992,182,1072,262 size=700x700
2026-12-02 08:30:19 UTC  CROP  P05 P05_c01.jpg scan_box=532,347,726,445 size=700x354
2026-12-02 08:30:19 UTC  CROP  P05 P05_c02.jpg scan_box=1362,251,1650,407 size=700x379
2026-12-02 08:30:19 UTC  CROP  P05 P05_c03.jpg scan_box=1246,399,1660,480 size=700x137
2026-12-02 08:30:20 UTC  CROP  P06 P06_c01.jpg scan_box=300,524,401,578 size=700x374
2026-12-02 08:30:20 UTC  CROP  P07 P07_c01.jpg scan_box=567,577,707,686 size=700x545
2026-12-02 08:30:20 UTC  CROP  P07 P07_c02.jpg scan_box=571,682,719,793 size=700x525
2026-12-02 08:30:20 UTC  CROP  P08 P08_c01.jpg scan_box=279,815,411,892 size=700x408
2026-12-02 08:30:20 UTC  CROP  P09 P09_c01.jpg scan_box=545,872,932,972 size=700x181
2026-12-02 08:30:20 UTC  CROP  P09 P09_c02.jpg scan_box=993,826,1414,942 size=700x193
2026-12-02 08:30:20 UTC  CROP  P10 P10_c01.jpg scan_box=578,1082,887,1195 size=700x256
2026-12-02 08:30:21 UTC  CROP  P10 P10_c02.jpg scan_box=578,1206,909,1311 size=700x222
2026-12-02 08:30:21 UTC  CROP  P11 P11_c01.jpg scan_box=603,1363,1086,1475 size=700x162
2026-12-02 08:30:21 UTC  CROP  P12 P12_c01.jpg scan_box=1579,1415,1666,1495 size=700x644
2026-12-02 08:30:21 UTC  CROP  P13 P13_c01.jpg scan_box=506,1615,635,1695 size=700x434
2026-12-02 08:30:21 UTC  CROP  P19 P19_c01.jpg scan_box=295,1975,645,2075 size=700x200
2026-12-02 08:30:21 UTC  CROP  P22 P22_c01.jpg scan_box=610,2121,749,2208 size=700x438
2026-12-02 08:30:21 UTC  CROP  P23 P23_c01.jpg scan_box=910,2073,1470,2177 size=700x130
2026-12-02 08:30:22 UTC  CROP  P24 P24_c01.jpg scan_box=605,2257,906,2349 size=700x214
2026-12-02 08:30:22 UTC  CROP  P24 P24_c02.jpg scan_box=1026,2235,1327,2333 size=700x228
2026-12-02 08:31:27 UTC  READINGS  places=17 letters=33 seen_sha256=66afdf3cdc16db1a104a628ab89a9b96e0655823411f9b5db74a14e248a57c56
2026-12-02 08:33:04 UTC  CROP  P10 P10_c03.jpg scan_box=423,1033,602,1127 size=700x368
2026-12-02 08:34:40 UTC  APPLY  places=17 changed=7 page_sha256=23a99a097c2f5bad25c2ac40c62f94875f34fe2e86d16cc91eef3ef874827454 answers_sha256=d80dd4b2b97266914865b04217ced6d3ca5758633ccd4d01d9dba7ec17a3cf08 unknown_commands=0
2026-12-02 08:34:40 UTC  DONE  all conditions hold
```
