# How the run worked: Q161x6_02_161-6_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_02_161-6_009

Page: cote 161-6, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: P42 (none (G07 x1.00)).

## The log

```
2026-12-02 12:18:04 UTC  PLACES  places=19 pictures=9 his=0 placed_by_map=54
2026-12-02 12:19:31 UTC  CROP  P01 P01_c01.jpg scan_box=465,177,540,232 size=700x513
2026-12-02 12:19:31 UTC  CROP  P12 P12_c01.jpg scan_box=683,458,800,512 size=700x323
2026-12-02 12:19:31 UTC  CROP  P15 P15_c01.jpg scan_box=226,659,308,705 size=700x393
2026-12-02 12:19:31 UTC  CROP  P25 P25_c01.jpg scan_box=1269,864,1371,917 size=700x364
2026-12-02 12:19:32 UTC  CROP  P27 P27_c01.jpg scan_box=455,1061,535,1118 size=700x499
2026-12-02 12:19:32 UTC  CROP  P28 P28_c01.jpg scan_box=1541,1139,1694,1195 size=700x256
2026-12-02 12:19:32 UTC  CROP  P29 P29_c01.jpg scan_box=362,1209,478,1256 size=700x284
2026-12-02 12:19:32 UTC  CROP  P30 P30_c01.jpg scan_box=564,1212,724,1258 size=700x201
2026-12-02 12:19:33 UTC  CROP  P32 P32_c01.jpg scan_box=689,1341,798,1398 size=700x366
2026-12-02 12:19:33 UTC  CROP  P34 P34_c01.jpg scan_box=845,1563,996,1597 size=700x158
2026-12-02 12:19:33 UTC  CROP  P38 P38_c01.jpg scan_box=1125,1760,1196,1806 size=700x454
2026-12-02 12:19:33 UTC  CROP  P39 P39_c01.jpg scan_box=1377,1760,1501,1820 size=700x339
2026-12-02 12:19:34 UTC  CROP  P41 P41_c01.jpg scan_box=1258,1820,1334,1890 size=700x645
2026-12-02 12:19:34 UTC  CROP  P44 P44_c01.jpg scan_box=1334,1870,1694,1939 size=700x134
2026-12-02 12:19:34 UTC  CROP  P45 P45_c01.jpg scan_box=540,1964,682,2009 size=700x222
2026-12-02 12:19:34 UTC  CROP  P46 P46_c01.jpg scan_box=751,2042,824,2094 size=700x499
2026-12-02 12:19:34 UTC  CROP  P55 P55_c01.jpg scan_box=15,249,346,474 size=700x476 on=G02
2026-12-02 12:19:35 UTC  CROP  P55 P55_c02.jpg scan_box=224,18,648,191 size=700x286 on=G01
2026-12-02 12:19:35 UTC  CROP  P56 P56_c01.jpg scan_box=653,12,1273,171 size=700x180 on=G01
2026-12-02 12:19:35 UTC  CROP  P56 P56_c02.jpg scan_box=1176,14,1724,205 size=700x244 on=G01
2026-12-02 12:20:33 UTC  CROP  P56 P56_c03.jpg scan_box=1078,152,1725,204 size=700x56 on=G01
2026-12-02 12:21:30 UTC  READINGS  places=19 letters=37 seen_sha256=41f75007d694eae7a0968340abf86f24fdb77e7aa08ad05be14cf94b4b0404d0
2026-12-02 12:23:27 UTC  CROP  P37 P37_c01.jpg scan_box=669,1748,735,1799 size=700x541 on=G06
2026-12-02 12:25:28 UTC  APPLY  places=19 changed=6 page_sha256=f2f230e299cf0bcace5661245c27446e78f8bfc7cf6239f9c3e6b4ca54821b28 answers_sha256=b40b8332ae2a37e69dee0aaa34df63c6fc6ad30de5de5c53f9d73532f7ea062a unknown_commands=0
2026-12-02 12:25:29 UTC  DONE  all conditions hold
2026-12-02 12:54:46 UTC  APPLY  places=19 changed=7 page_sha256=39902360983f1ca123814f173c75ebce9b3a93ee24b71b7009f30ed454cdcdb5 answers_sha256=40943fdb418fd82710d8f5e47854cba58531c1c41c541f8b986ba86fbd0f1bfd unknown_commands=0
2026-12-02 12:54:46 UTC  DONE  all conditions hold
2026-12-02 12:56:17 UTC  DONE  all conditions hold
```
