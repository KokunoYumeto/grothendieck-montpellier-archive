# How the run worked: P79_23_79_237

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_23_79_237

Page: cote 79, scan 237. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:35 UTC.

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
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:50 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=10
2026-12-02 08:19:37 UTC  CROP  P01 P01_c01.jpg scan_box=660,47,751,132 size=700x654
2026-12-02 08:19:38 UTC  CROP  P01 P01_c02.jpg scan_box=884,111,1203,264 size=700x336
2026-12-02 08:19:38 UTC  CROP  P02 P02_c01.jpg scan_box=1003,585,1221,731 size=700x469
2026-12-02 08:19:38 UTC  CROP  P02 P02_c02.jpg scan_box=1177,699,1439,877 size=700x476
2026-12-02 08:19:38 UTC  CROP  P03 P03_c01.jpg scan_box=538,982,1132,1098 size=700x137
2026-12-02 08:19:38 UTC  CROP  P04 P04_c01.jpg scan_box=718,1189,884,1320 size=700x552
2026-12-02 08:19:39 UTC  CROP  P04 P04_c02.jpg scan_box=915,1173,1254,1291 size=700x244
2026-12-02 08:19:39 UTC  CROP  P05 P05_c01.jpg scan_box=923,1370,1429,1494 size=700x172
2026-12-02 08:19:39 UTC  CROP  P05 P05_c02.jpg scan_box=1490,1388,1649,1525 size=700x603
2026-12-02 08:19:39 UTC  CROP  P06 P06_c01.jpg scan_box=596,1489,682,1568 size=700x643
2026-12-02 08:20:00 UTC  CROP  P08 P08_c01.jpg scan_box=1075,1507,1229,1599 size=700x418
2026-12-02 08:20:00 UTC  CROP  P09 P09_c01.jpg scan_box=378,1753,762,1851 size=700x179
2026-12-02 08:20:01 UTC  CROP  P10 P10_c01.jpg scan_box=847,1644,1005,1787 size=700x634
2026-12-02 08:20:01 UTC  CROP  P10 P10_c02.jpg scan_box=1234,1785,1629,1861 size=700x135
2026-12-02 08:20:01 UTC  CROP  P10 P10_c03.jpg scan_box=1199,1845,1366,1951 size=700x444
2026-12-02 08:20:01 UTC  CROP  P10 P10_c04.jpg scan_box=1361,1850,1668,1936 size=700x196
2026-12-02 08:20:01 UTC  CROP  P10 P10_c05.jpg scan_box=885,1937,1661,2109 size=700x155
2026-12-02 08:20:02 UTC  CROP  P10 P10_c06.jpg scan_box=1230,2086,1672,2172 size=700x136
2026-12-02 08:20:02 UTC  CROP  P11 P11_c01.jpg scan_box=13,714,755,883 size=700x159 on=G02
2026-12-02 08:20:02 UTC  CROP  P12 P12_c01.jpg scan_box=629,1839,920,2086 size=700x594
2026-12-02 08:21:11 UTC  READINGS  places=12 letters=24 seen_sha256=69b65c6580213ea7b84d84b07aeb7536aab87b8c27e978a24586b8e3b0fc9f0b
2026-12-02 08:25:17 UTC  APPLY  places=12 changed=6 page_sha256=1c390b10c4f02834230c4f05b0751e1065bea338eb717d03745b9c1c56dc244f answers_sha256=06893a7d7d5291e26e19006c11a64da40c04d81aa1973c18c6a9bbebbc1f5b75 unknown_commands=1
2026-12-02 08:25:17 UTC  DONE  all conditions hold
2026-12-02 08:28:05 UTC  APPLY  places=12 changed=6 page_sha256=4b05772f897512acea90087c061633b105eda7da2526b520aaed457ea34db46a answers_sha256=a09d8504acff0c33a062ca4a75b5035f19368dd5cf782f9d52a982979e23e230 unknown_commands=0
2026-12-02 08:28:05 UTC  DONE  all conditions hold
2026-12-02 08:30:42 UTC  DONE  all conditions hold
2026-12-02 08:35:35 UTC  DONE  all conditions hold
```
