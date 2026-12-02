# How the run worked: P79_15_79_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_15_79_196

Page: cote 79, scan 196. Written by tools/done.py from out/progress.log, 2026-12-02 08:27:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:08:03 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=36
2026-12-02 08:10:08 UTC  CROP  P02 P02_c01.jpg scan_box=530,196,640,278 size=700x522
2026-12-02 08:10:08 UTC  CROP  P03 P03_c01.jpg scan_box=605,158,751,249 size=700x436
2026-12-02 08:10:08 UTC  CROP  P04 P04_c01.jpg scan_box=1077,147,1436,222 size=700x146
2026-12-02 08:10:08 UTC  CROP  P05 P05_c01.jpg scan_box=509,274,685,367 size=700x370
2026-12-02 08:10:08 UTC  CROP  P06 P06_c01.jpg scan_box=290,361,696,471 size=700x190
2026-12-02 08:10:08 UTC  CROP  P08 P08_c01.jpg scan_box=292,461,1091,571 size=700x96
2026-12-02 08:10:08 UTC  CROP  P11 P11_c01.jpg scan_box=289,713,584,812 size=700x235
2026-12-02 08:10:09 UTC  CROP  P12 P12_c01.jpg scan_box=1422,650,1628,745 size=700x323
2026-12-02 08:10:09 UTC  CROP  P14 P14_c01.jpg scan_box=1567,907,1656,995 size=700x692
2026-12-02 08:10:09 UTC  CROP  P16 P16_c01.jpg scan_box=1288,984,1449,1115 size=700x570
2026-12-02 08:10:09 UTC  CROP  P19 P19_c01.jpg scan_box=1344,600,1675,812 size=700x448 on=page.jpg
2026-12-02 08:10:09 UTC  CROP  P22 P22_c01.jpg scan_box=1186,1387,1357,1471 size=700x344
2026-12-02 08:10:09 UTC  CROP  P24 P24_c01.jpg scan_box=461,1468,807,1549 size=700x164
2026-12-02 08:10:10 UTC  CROP  P25 P25_c01.jpg scan_box=1052,1702,1305,1779 size=700x213 on=G04
2026-12-02 08:10:10 UTC  CROP  P27 P27_c01.jpg scan_box=337,1884,741,1977 size=700x161
2026-12-02 08:10:10 UTC  CROP  P28 P28_c01.jpg scan_box=1058,1821,1137,1902 size=683x700
2026-12-02 08:10:10 UTC  CROP  P32 P32_c01.jpg scan_box=357,2225,624,2327 size=700x267
2026-12-02 08:10:10 UTC  CROP  P35 P35_c01.jpg scan_box=1149,2228,1231,2304 size=700x649
2026-12-02 08:10:10 UTC  CROP  P37 P37_c01.jpg scan_box=135,911,305,1149 size=500x700
2026-12-02 08:10:11 UTC  CROP  P38 P38_c01.jpg scan_box=73,1425,331,1695 size=669x700
2026-12-02 08:10:11 UTC  CROP  P38 P38_c02.jpg scan_box=84,1913,344,2261 size=523x700
2026-12-02 08:16:59 UTC  CROP  P19 P19_c02.jpg scan_box=1484,1106,1675,1214 size=700x396 on=page.jpg
2026-12-02 08:16:59 UTC  CROP  P19 P19_c03.jpg scan_box=302,1213,629,1353 size=700x300 on=page.jpg
2026-12-02 08:16:59 UTC  CROP  P24 P24_c02.jpg scan_box=329,1542,564,1685 size=700x426
2026-12-02 08:16:59 UTC  CROP  P25 P25_c02.jpg scan_box=868,1537,957,1605 size=700x535 on=G03
2026-12-02 08:17:00 UTC  CROP  P04 P04_c02.jpg scan_box=1291,142,1401,193 size=700x325
2026-12-02 08:17:00 UTC  CROP  P23 P23_c01.jpg scan_box=1337,1394,1575,1477 size=700x244
2026-12-02 08:17:00 UTC  CROP  P34 P34_c01.jpg scan_box=976,2257,1159,2329 size=700x275
2026-12-02 08:24:29 UTC  READINGS  places=26 letters=52 seen_sha256=82c4286367cf6c7f62e6e283f81e6826be21be6144cfa8a3256ec677117c486a
2026-12-02 08:27:44 UTC  APPLY  places=26 changed=8 page_sha256=544acaad5361865d9db2c4cfc8c67182ae0576dbfd6df173f54fd325bb8147eb answers_sha256=f87addfdbe3819d75c969980eaad953b8d36c5e0c34b38991a62c59fe9aec1f8 unknown_commands=0
2026-12-02 08:27:44 UTC  DONE  all conditions hold
```
