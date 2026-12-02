# How the run worked: Q138_08_138_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_08_138_047

Page: cote 138, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:01 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=20
2026-12-02 13:14:48 UTC  CROP  P01 P01_c01.jpg scan_box=158,92,502,199 size=700x218
2026-12-02 13:14:48 UTC  CROP  P01 P01_c02.jpg scan_box=536,101,771,189 size=700x262
2026-12-02 13:14:48 UTC  CROP  P01 P01_c03.jpg scan_box=157,244,533,493 size=700x464
2026-12-02 13:14:48 UTC  CROP  P02 P02_c01.jpg scan_box=28,169,146,433 size=313x700
2026-12-02 13:14:48 UTC  CROP  P02 P02_c02.jpg scan_box=567,167,792,411 size=645x700
2026-12-02 13:14:49 UTC  CROP  P03 P03_c01.jpg scan_box=868,180,1126,275 size=700x258
2026-12-02 13:14:49 UTC  CROP  P04 P04_c01.jpg scan_box=1168,249,1576,328 size=700x136
2026-12-02 13:14:49 UTC  CROP  P05 P05_c01.jpg scan_box=920,307,1006,367 size=700x488
2026-12-02 13:14:49 UTC  CROP  P06 P06_c01.jpg scan_box=1000,305,1274,379 size=700x189
2026-12-02 13:14:49 UTC  CROP  P07 P07_c01.jpg scan_box=568,399,1007,524 size=700x199
2026-12-02 13:14:50 UTC  CROP  P08 P08_c01.jpg scan_box=1121,365,1379,440 size=700x203
2026-12-02 13:14:50 UTC  CROP  P09 P09_c01.jpg scan_box=1118,419,1661,491 size=700x93
2026-12-02 13:14:50 UTC  CROP  P10 P10_c01.jpg scan_box=1303,465,1590,532 size=700x163
2026-12-02 13:14:50 UTC  CROP  P11 P11_c01.jpg scan_box=1113,493,1295,540 size=700x181
2026-12-02 13:14:50 UTC  CROP  P12 P12_c01.jpg scan_box=1381,524,1634,594 size=700x194
2026-12-02 13:14:50 UTC  CROP  P13 P13_c01.jpg scan_box=71,513,448,652 size=700x258
2026-12-02 13:14:51 UTC  CROP  P14 P14_c01.jpg scan_box=676,713,789,905 size=412x700
2026-12-02 13:14:51 UTC  CROP  P15 P15_c01.jpg scan_box=876,714,996,908 size=433x700
2026-12-02 13:14:51 UTC  CROP  P16 P16_c01.jpg scan_box=1007,710,1168,874 size=687x700 on=G02
2026-12-02 13:14:51 UTC  CROP  P17 P17_c01.jpg scan_box=1266,712,1422,804 size=700x413 on=G02
2026-12-02 13:14:51 UTC  CROP  P18 P18_c01.jpg scan_box=1259,780,1438,892 size=700x438
2026-12-02 13:14:52 UTC  CROP  P19 P19_c01.jpg scan_box=1049,871,1324,1057 size=700x473 on=G02
2026-12-02 13:14:52 UTC  CROP  P20 P20_c01.jpg scan_box=1219,855,1405,949 size=700x354 on=G02
2026-12-02 13:14:52 UTC  CROP  P21 P21_c01.jpg scan_box=87,871,478,1198 size=700x585 on=page.jpg
2026-12-02 13:14:52 UTC  CROP  P22 P22_c01.jpg scan_box=517,1106,1011,1624 size=668x700 on=page.jpg
2026-12-02 13:17:33 UTC  READINGS  places=22 letters=43 seen_sha256=576f4b5efc999d308b32aef1bd377239e065a796f32dc9a70c81f97d9a074dad
2026-12-02 13:20:31 UTC  CROP  P02 P02_c03.jpg scan_box=601,108,771,189 size=700x334
2026-12-02 13:20:31 UTC  CROP  X03 X03_c01.jpg scan_box=1126,186,1454,265 size=700x169 on=G01
2026-12-02 13:20:32 UTC  CROP  X01 X01_c01.jpg scan_box=1046,867,1156,1051 size=418x700 on=G02
2026-12-02 13:20:32 UTC  CROP  X02 X02_c01.jpg scan_box=870,248,1153,312 size=700x158 on=G01
2026-12-02 13:24:40 UTC  APPLY  places=22 changed=17 page_sha256=48aefb37f0d4209b0cb142337e4a09ad2eeb52be98d38501d05034abb8520ca9 answers_sha256=e6e76ccfcb3f227f96060955986562d9ae11f852940987e76af181845ba0a44a unknown_commands=0
2026-12-02 13:24:40 UTC  DONE  all conditions hold
2026-12-02 13:27:31 UTC  DONE  all conditions hold
```
