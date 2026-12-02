# How the run worked: Q10s_01_10_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_01_10_017

Page: cote 10, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 6 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:33 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=29
2026-12-02 16:00:15 UTC  CROP  P02 P02_c01.jpg scan_box=594,229,682,318 size=692x700
2026-12-02 16:00:15 UTC  CROP  P04 P04_c01.jpg scan_box=906,455,1028,531 size=700x436
2026-12-02 16:00:16 UTC  CROP  P05 P05_c01.jpg scan_box=459,663,730,766 size=700x266
2026-12-02 16:00:16 UTC  CROP  P06 P06_c01.jpg scan_box=858,635,1012,703 size=700x309
2026-12-02 16:00:16 UTC  CROP  P08 P08_c01.jpg scan_box=698,753,848,836 size=700x387
2026-12-02 16:00:16 UTC  CROP  P09 P09_c01.jpg scan_box=973,698,1453,797 size=700x144
2026-12-02 16:00:16 UTC  CROP  P11 P11_c01.jpg scan_box=293,927,695,1044 size=700x204
2026-12-02 16:00:16 UTC  CROP  P13 P13_c01.jpg scan_box=323,1141,391,1223 size=580x700
2026-12-02 16:00:17 UTC  CROP  P14 P14_c01.jpg scan_box=461,1113,662,1188 size=700x261
2026-12-02 16:00:17 UTC  CROP  P15 P15_c01.jpg scan_box=778,1066,1161,1168 size=700x186
2026-12-02 16:00:17 UTC  CROP  P16 P16_c01.jpg scan_box=309,1190,592,1309 size=700x294
2026-12-02 16:00:17 UTC  CROP  P16 P16_c02.jpg scan_box=557,1179,988,1287 size=700x175
2026-12-02 16:00:17 UTC  CROP  P18 P18_c01.jpg scan_box=716,1258,811,1348 size=700x663 on=G03
2026-12-02 16:00:17 UTC  CROP  P18 P18_c02.jpg scan_box=1246,1261,1453,1351 size=700x304 on=G03
2026-12-02 16:00:17 UTC  CROP  P20 P20_c01.jpg scan_box=911,1365,1311,1472 size=700x187 on=G03
2026-12-02 16:00:18 UTC  CROP  P21 P21_c01.jpg scan_box=323,1454,744,1626 size=700x286
2026-12-02 16:00:18 UTC  CROP  P25 P25_c01.jpg scan_box=1349,1672,1499,1748 size=700x355
2026-12-02 16:00:18 UTC  CROP  P26 P26_c01.jpg scan_box=1198,1767,1330,1837 size=700x371
2026-12-02 16:00:18 UTC  CROP  P30 P30_c01.jpg scan_box=132,1964,300,2149 size=636x700 on=G05
2026-12-02 16:00:18 UTC  CROP  P31 P31_c01.jpg scan_box=0,995,346,1383 size=624x700 on=page.jpg
2026-12-02 16:01:24 UTC  CROP  P18 P18_c03.jpg scan_box=848,964,1239,1067 size=700x184 on=G02
2026-12-02 16:01:58 UTC  READINGS  places=17 letters=18 seen_sha256=3f4a5ace6553e7e2901246f8c0c3cd4987d5a98dd4fc0c96dab7b861d52d8003
2026-12-02 16:04:42 UTC  APPLY  places=17 changed=12 page_sha256=97af060d0041d2932152611b2895fbcf3bf8906b3d163e2cb4e3c390ee2795ec answers_sha256=cba6ec565195c8a5fe0b6f2c094a0597179a0e0fc53c86d9832053ca54634f44 unknown_commands=2
2026-12-02 16:04:42 UTC  DONE  all conditions hold
2026-12-02 16:22:53 UTC  APPLY  places=17 changed=12 page_sha256=6310ac8511df4dd149a66843fc3a090039771808f3199fd413978e8f31e2296a answers_sha256=87b8040b14885b982a28bdb4ddce6043db07ea9b9e23415597e80ba97d8ddf13 unknown_commands=0
2026-12-02 16:22:53 UTC  DONE  all conditions hold
2026-12-02 16:27:30 UTC  DONE  all conditions hold
```
