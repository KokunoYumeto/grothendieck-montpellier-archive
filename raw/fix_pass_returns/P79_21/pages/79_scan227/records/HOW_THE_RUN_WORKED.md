# How the run worked: P79_21_79_227

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_21_79_227

Page: cote 79, scan 227. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:18:25 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=22
2026-12-02 08:19:53 UTC  CROP  P01 P01_c01.jpg scan_box=521,50,673,139 size=700x410
2026-12-02 08:19:53 UTC  CROP  P01 P01_c02.jpg scan_box=714,69,1050,158 size=700x185
2026-12-02 08:19:53 UTC  CROP  P02 P02_c01.jpg scan_box=921,198,1070,289 size=700x428
2026-12-02 08:19:54 UTC  CROP  P03 P03_c01.jpg scan_box=628,281,968,401 size=700x247
2026-12-02 08:19:54 UTC  CROP  P04 P04_c01.jpg scan_box=615,588,951,698 size=700x229
2026-12-02 08:19:54 UTC  CROP  P04 P04_c02.jpg scan_box=1131,579,1602,687 size=700x161
2026-12-02 08:19:54 UTC  CROP  P05 P05_c01.jpg scan_box=386,778,645,888 size=700x297
2026-12-02 08:19:54 UTC  CROP  P06 P06_c01.jpg scan_box=1131,765,1221,860 size=663x700
2026-12-02 08:19:54 UTC  CROP  P08 P08_c01.jpg scan_box=1425,830,1639,900 size=700x229
2026-12-02 08:19:55 UTC  CROP  P10 P10_c01.jpg scan_box=288,968,467,1046 size=700x305
2026-12-02 08:19:55 UTC  CROP  P11 P11_c01.jpg scan_box=669,988,797,1073 size=700x465
2026-12-02 08:19:55 UTC  CROP  P12 P12_c01.jpg scan_box=1134,1055,1478,1136 size=700x165
2026-12-02 08:19:55 UTC  CROP  P13 P13_c01.jpg scan_box=491,1236,725,1315 size=700x236
2026-12-02 08:19:55 UTC  CROP  P14 P14_c01.jpg scan_box=1141,1191,1320,1266 size=700x293
2026-12-02 08:19:55 UTC  CROP  P15 P15_c01.jpg scan_box=1365,1162,1566,1259 size=700x338
2026-12-02 08:19:56 UTC  CROP  P16 P16_c01.jpg scan_box=934,1254,1203,1331 size=700x200
2026-12-02 08:19:56 UTC  CROP  P18 P18_c01.jpg scan_box=608,1515,960,1604 size=700x177
2026-12-02 08:19:56 UTC  CROP  P19 P19_c01.jpg scan_box=533,1652,829,1739 size=700x206
2026-12-02 08:19:56 UTC  CROP  P19 P19_c02.jpg scan_box=741,1706,1309,1824 size=700x145
2026-12-02 08:19:56 UTC  CROP  P19 P19_c03.jpg scan_box=767,1952,1138,2066 size=700x215 on=G06
2026-12-02 08:19:56 UTC  CROP  P19 P19_c04.jpg scan_box=644,2036,1089,2143 size=700x168 on=G06
2026-12-02 08:19:57 UTC  CROP  P20 P20_c01.jpg scan_box=1234,2103,1361,2184 size=700x446 on=G06
2026-12-02 08:19:57 UTC  CROP  P21 P21_c01.jpg scan_box=515,2218,593,2286 size=700x610
2026-12-02 08:19:57 UTC  CROP  P22 P22_c01.jpg scan_box=1400,2219,1613,2335 size=700x381
2026-12-02 08:21:16 UTC  READINGS  places=19 letters=38 seen_sha256=9f1d23b40a6186a6a2b193798a0c83c23896b9c86da4074ccac631f04566c1a7
2026-12-02 08:25:46 UTC  APPLY  places=19 changed=8 page_sha256=dda310f328fe1507da19b9dc4091fc471c24528724eaac3a4df54f77dc6dbe05 answers_sha256=b8a3c500d220f7111528f0f699b8176338b49721734ab7550888ed68f9d8ef63 unknown_commands=3
2026-12-02 08:25:46 UTC  DONE  all conditions hold
2026-12-02 08:26:24 UTC  APPLY  places=19 changed=8 page_sha256=893db872e0c23bcdab8792ab112cc0fb86a58c3f08b3518362c04f6f1d97b120 answers_sha256=9a453cdf0c86501cb9291d65b0eb46802baada731f67abd273b6e19f3b136c6a unknown_commands=2
2026-12-02 08:26:24 UTC  DONE  all conditions hold
2026-12-02 08:34:03 UTC  DONE  all conditions hold
```
