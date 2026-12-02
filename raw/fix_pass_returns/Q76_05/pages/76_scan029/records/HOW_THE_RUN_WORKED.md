# How the run worked: Q76_05_76_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_05_76_029

Page: cote 76, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-02 12:40:16 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=35
2026-12-02 12:42:04 UTC  CROP  P04 P04_c01.jpg scan_box=530,130,965,254 size=700x200
2026-12-02 12:42:05 UTC  CROP  P07 P07_c01.jpg scan_box=1154,205,1459,308 size=700x236
2026-12-02 12:42:05 UTC  CROP  P08 P08_c01.jpg scan_box=627,368,1017,500 size=700x237
2026-12-02 12:42:05 UTC  CROP  P08 P08_c02.jpg scan_box=1019,337,1553,491 size=700x202
2026-12-02 12:42:05 UTC  CROP  P08 P08_c03.jpg scan_box=678,477,1011,636 size=700x334
2026-12-02 12:42:05 UTC  CROP  P11 P11_c01.jpg scan_box=580,916,849,984 size=700x177
2026-12-02 12:42:06 UTC  CROP  P12 P12_c01.jpg scan_box=475,1007,691,1111 size=700x337
2026-12-02 12:42:06 UTC  CROP  P14 P14_c01.jpg scan_box=1087,911,1533,1033 size=700x191
2026-12-02 12:42:06 UTC  CROP  P15 P15_c01.jpg scan_box=1501,940,1661,1018 size=700x341
2026-12-02 12:42:06 UTC  CROP  P16 P16_c01.jpg scan_box=410,1113,989,1219 size=700x128
2026-12-02 12:42:06 UTC  CROP  P17 P17_c01.jpg scan_box=904,1042,1197,1141 size=700x237
2026-12-02 12:42:07 UTC  CROP  P18 P18_c01.jpg scan_box=781,1228,1168,1383 size=700x280
2026-12-02 12:42:07 UTC  CROP  P18 P18_c02.jpg scan_box=1142,1084,1677,1388 size=700x398
2026-12-02 12:42:07 UTC  CROP  P19 P19_c01.jpg scan_box=1138,1402,1230,1477 size=700x571
2026-12-02 12:42:07 UTC  CROP  P21 P21_c01.jpg scan_box=36,1661,448,1846 size=700x314 on=page.jpg
2026-12-02 12:42:07 UTC  CROP  P22 P22_c01.jpg scan_box=448,1638,829,1733 size=700x175
2026-12-02 12:42:07 UTC  CROP  P25 P25_c01.jpg scan_box=453,1714,715,1810 size=700x256
2026-12-02 12:42:08 UTC  CROP  P27 P27_c01.jpg scan_box=920,1697,1101,1776 size=700x306
2026-12-02 12:42:08 UTC  CROP  P32 P32_c01.jpg scan_box=1409,1883,1670,1984 size=700x271
2026-12-02 12:42:08 UTC  CROP  P33 P33_c01.jpg scan_box=717,1962,1312,2073 size=700x131
2026-12-02 12:42:08 UTC  CROP  P36 P36_c01.jpg scan_box=451,2179,1071,2328 size=700x168
2026-12-02 12:42:08 UTC  CROP  P36 P36_c02.jpg scan_box=1106,2138,1641,2254 size=700x152
2026-12-02 12:44:39 UTC  READINGS  places=18 letters=36 seen_sha256=d46796f197f871b1c20565074ee9917b929abfe0046817d06ee5fa7c0e326533
2026-12-02 12:47:07 UTC  CROP  P21 P21_c02.jpg scan_box=165,1741,292,1834 size=700x513 on=M01
2026-12-02 12:47:08 UTC  CROP  X01 X01_c01.jpg scan_box=1095,1871,1404,1989 size=700x267 on=G06
2026-12-02 12:50:08 UTC  APPLY  places=18 changed=7 page_sha256=4b4e6c0cc38e66093991599091547904a8306ba472230230a75fbf364cdc7f46 answers_sha256=a070661b3f02c75e4ce10bc7737c92534ae02a81edecde9383509c9f1713ec12 unknown_commands=0
2026-12-02 12:50:08 UTC  DONE  all conditions hold
2026-12-02 12:54:32 UTC  CROP  X02 X02_c01.jpg scan_box=164,1665,404,1726 size=700x178 on=page.jpg
2026-12-02 12:56:04 UTC  APPLY  places=18 changed=9 page_sha256=6277b6e22a88800ee99a88954ceedb4d07bcae1cde7772e901e10414d655ea49 answers_sha256=a070661b3f02c75e4ce10bc7737c92534ae02a81edecde9383509c9f1713ec12 unknown_commands=0
2026-12-02 12:56:04 UTC  DONE  all conditions hold
2026-12-02 12:57:33 UTC  DONE  all conditions hold
```
