# How the run worked: Q161x6_05_161-6_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_05_161-6_028

Page: cote 161-6, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:38 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=20
2026-12-02 09:18:35 UTC  CROP  P01 P01_c01.jpg scan_box=616,172,734,238 size=700x392
2026-12-02 09:18:36 UTC  CROP  P02 P02_c01.jpg scan_box=951,294,1143,363 size=700x252
2026-12-02 09:18:36 UTC  CROP  P02 P02_c02.jpg scan_box=449,236,603,314 size=700x355
2026-12-02 09:18:36 UTC  CROP  P04 P04_c01.jpg scan_box=1355,522,1425,573 size=700x510
2026-12-02 09:18:36 UTC  CROP  P05 P05_c01.jpg scan_box=518,592,592,645 size=700x501
2026-12-02 09:18:36 UTC  CROP  P06 P06_c01.jpg scan_box=645,557,1106,671 size=700x173
2026-12-02 09:18:36 UTC  CROP  P07 P07_c01.jpg scan_box=510,660,670,723 size=700x276
2026-12-02 09:18:37 UTC  CROP  P08 P08_c01.jpg scan_box=546,707,860,802 size=700x212
2026-12-02 09:18:37 UTC  CROP  P08 P08_c02.jpg scan_box=863,714,1334,795 size=700x120
2026-12-02 09:18:37 UTC  CROP  P09 P09_c01.jpg scan_box=570,767,824,822 size=700x152
2026-12-02 09:18:37 UTC  CROP  P10 P10_c01.jpg scan_box=1009,1109,1482,1264 size=700x229
2026-12-02 09:18:37 UTC  CROP  P10 P10_c02.jpg scan_box=784,1461,1328,1648 size=700x241
2026-12-02 09:18:37 UTC  CROP  P11 P11_c01.jpg scan_box=111,1638,305,1897 size=524x700
2026-12-02 09:18:37 UTC  CROP  P12 P12_c01.jpg scan_box=500,1685,578,1751 size=700x592
2026-12-02 09:18:38 UTC  CROP  P13 P13_c01.jpg scan_box=812,1750,948,1808 size=700x299
2026-12-02 09:18:38 UTC  CROP  P14 P14_c01.jpg scan_box=654,1811,1034,1887 size=700x140
2026-12-02 09:18:38 UTC  CROP  P14 P14_c02.jpg scan_box=1152,1803,1655,1900 size=700x135
2026-12-02 09:18:38 UTC  CROP  P15 P15_c01.jpg scan_box=1462,1896,1696,1949 size=700x159
2026-12-02 09:18:38 UTC  CROP  P16 P16_c01.jpg scan_box=1250,1934,1474,2015 size=700x253
2026-12-02 09:18:38 UTC  CROP  P18 P18_c01.jpg scan_box=567,2079,669,2152 size=700x501
2026-12-02 09:18:38 UTC  CROP  P20 P20_c01.jpg scan_box=1000,2096,1144,2144 size=700x233
2026-12-02 09:18:39 UTC  CROP  P21 P21_c01.jpg scan_box=27,630,305,821 size=700x481 on=G02
2026-12-02 09:18:39 UTC  CROP  P22 P22_c01.jpg scan_box=23,2119,184,2217 size=700x426 on=page.jpg
2026-12-02 09:20:10 UTC  READINGS  places=19 letters=38 seen_sha256=1d2fc1b3747bcd16e1c523e349bcc20af1030c2955a8ca38981ed3aa46762bcb
2026-12-02 09:21:23 UTC  CROP  P10 P10_c03.jpg scan_box=557,1260,754,1332 size=700x256
2026-12-02 09:21:23 UTC  CROP  P17 P17_c01.jpg scan_box=382,2085,482,2143 size=700x406 on=G05
2026-12-02 09:23:06 UTC  APPLY  places=19 changed=4 page_sha256=9cb89639c6f7b083f7173cf38d36d8dbeabfb41c9d3a65376bca1941e9f1174f answers_sha256=f6404a74f8280d05f9b17fbb6ef4db260c08bbf738664ea087a7d8cd028d02f0 unknown_commands=0
2026-12-02 09:23:06 UTC  DONE  all conditions hold
2026-12-02 09:46:03 UTC  APPLY  places=19 changed=4 page_sha256=9cb89639c6f7b083f7173cf38d36d8dbeabfb41c9d3a65376bca1941e9f1174f answers_sha256=f6404a74f8280d05f9b17fbb6ef4db260c08bbf738664ea087a7d8cd028d02f0 unknown_commands=0
2026-12-02 09:46:03 UTC  DONE  all conditions hold
2026-12-02 09:53:05 UTC  DONE  all conditions hold
```
