# How the run worked: Q19_04_19_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_04_19_021

Page: cote 19, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:03 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=23
2026-12-02 08:31:40 UTC  CROP  P01 P01_c01.jpg scan_box=210,34,763,136 size=700x129
2026-12-02 08:31:41 UTC  CROP  P02 P02_c01.jpg scan_box=1062,143,1419,360 size=700x425
2026-12-02 08:31:41 UTC  CROP  P03 P03_c01.jpg scan_box=631,820,965,898 size=700x163
2026-12-02 08:31:41 UTC  CROP  P04 P04_c01.jpg scan_box=1335,937,1730,1026 size=700x158
2026-12-02 08:31:41 UTC  CROP  P05 P05_c01.jpg scan_box=503,1035,616,1090 size=700x341
2026-12-02 08:31:41 UTC  CROP  P06 P06_c01.jpg scan_box=868,1029,989,1098 size=700x399
2026-12-02 08:31:41 UTC  CROP  P07 P07_c01.jpg scan_box=698,1119,955,1209 size=700x245
2026-12-02 08:31:42 UTC  CROP  P08 P08_c01.jpg scan_box=816,1119,1212,1208 size=700x157
2026-12-02 08:31:42 UTC  CROP  P09 P09_c01.jpg scan_box=1406,1127,1730,1208 size=700x175
2026-12-02 08:31:42 UTC  CROP  P10 P10_c01.jpg scan_box=1013,1208,1241,1296 size=700x270
2026-12-02 08:31:42 UTC  CROP  P11 P11_c01.jpg scan_box=376,1583,608,1668 size=700x256
2026-12-02 08:31:42 UTC  CROP  P12 P12_c01.jpg scan_box=1060,1574,1446,1664 size=700x163
2026-12-02 08:31:42 UTC  CROP  P13 P13_c01.jpg scan_box=1436,1572,1721,1675 size=700x253
2026-12-02 08:31:42 UTC  CROP  P14 P14_c01.jpg scan_box=1101,1673,1376,1748 size=700x191
2026-12-02 08:31:43 UTC  CROP  P16 P16_c01.jpg scan_box=1173,1780,1263,1856 size=700x591
2026-12-02 08:31:43 UTC  CROP  P19 P19_c01.jpg scan_box=332,1953,456,2032 size=700x446 on=G05
2026-12-02 08:31:43 UTC  CROP  P20 P20_c01.jpg scan_box=1066,1963,1329,2033 size=700x186
2026-12-02 08:31:43 UTC  CROP  P21 P21_c01.jpg scan_box=239,2038,553,2110 size=700x161
2026-12-02 08:31:43 UTC  CROP  P21 P21_c02.jpg scan_box=942,2031,1361,2115 size=700x140
2026-12-02 08:31:43 UTC  CROP  P22 P22_c01.jpg scan_box=696,2100,1102,2191 size=700x157 on=G05
2026-12-02 08:31:43 UTC  CROP  P23 P23_c01.jpg scan_box=1662,2137,1738,2212 size=700x691
2026-12-02 08:31:43 UTC  CROP  P24 P24_c01.jpg scan_box=30,2143,105,2205 size=700x579 on=G05
2026-12-02 08:32:35 UTC  READINGS  places=21 letters=42 seen_sha256=c2434080ce4853cb337b7b78fbe19b690ce164ea06d0d0bf2f1915c63d90cd73
2026-12-02 08:33:11 UTC  CROP  P21 P21_c03.jpg scan_box=1451,2049,1617,2115 size=700x278
2026-12-02 08:33:11 UTC  CROP  P24 P24_c02.jpg scan_box=843,2094,1116,2184 size=700x231 on=G05
2026-12-02 08:34:25 UTC  APPLY  places=21 changed=4 page_sha256=4b6d16dfd202020c5ee74b7e06b7770237e467ab4a412afc2d9f63b28c7fd17b answers_sha256=311b084e2a4dcf2443d0270202873e07a8481d57b969c08c25edef0dd8701bb2 unknown_commands=0
2026-12-02 08:34:25 UTC  DONE  all conditions hold
2026-12-02 09:16:49 UTC  DONE  all conditions hold
```
