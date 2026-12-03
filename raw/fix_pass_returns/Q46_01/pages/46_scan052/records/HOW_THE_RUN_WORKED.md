# How the run worked: Q46_01_46_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_01_46_052

Page: cote 46, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 11:55:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:50:20 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=11
2026-12-03 11:51:41 UTC  CROP  P01 P01_c01.jpg scan_box=246,87,661,196 size=700x184
2026-12-03 11:51:41 UTC  CROP  P01 P01_c02.jpg scan_box=1024,46,1279,196 size=700x412
2026-12-03 11:51:41 UTC  CROP  P01 P01_c03.jpg scan_box=1636,49,1789,170 size=700x554
2026-12-03 11:51:41 UTC  CROP  P02 P02_c01.jpg scan_box=387,475,636,550 size=700x211
2026-12-03 11:51:41 UTC  CROP  P03 P03_c01.jpg scan_box=805,453,1128,539 size=700x186
2026-12-03 11:51:41 UTC  CROP  P04 P04_c01.jpg scan_box=637,546,835,621 size=700x265
2026-12-03 11:51:41 UTC  CROP  P05 P05_c01.jpg scan_box=1338,536,1763,620 size=700x138
2026-12-03 11:51:42 UTC  CROP  P06 P06_c01.jpg scan_box=672,627,951,704 size=700x193
2026-12-03 11:51:42 UTC  CROP  P07 P07_c01.jpg scan_box=1175,604,1539,696 size=700x177
2026-12-03 11:51:42 UTC  CROP  P08 P08_c01.jpg scan_box=1831,592,2179,683 size=700x183
2026-12-03 11:51:42 UTC  CROP  P09 P09_c01.jpg scan_box=1823,664,2035,732 size=700x225
2026-12-03 11:51:42 UTC  CROP  P10 P10_c01.jpg scan_box=1445,766,1763,876 size=700x242
2026-12-03 11:51:42 UTC  CROP  P11 P11_c01.jpg scan_box=1636,880,2168,1180 size=700x395
2026-12-03 11:51:42 UTC  CROP  P12 P12_c01.jpg scan_box=55,44,351,217 size=700x409 on=G01
2026-12-03 11:51:43 UTC  CROP  P14 P14_c01.jpg scan_box=294,1141,624,1314 size=700x367 on=G04
2026-12-03 11:51:43 UTC  CROP  P15 P15_c01.jpg scan_box=723,1160,1307,1488 size=700x393 on=G04
2026-12-03 11:51:43 UTC  CROP  P16 P16_c01.jpg scan_box=1435,1179,2189,1382 size=700x188 on=G04
2026-12-03 11:53:11 UTC  READINGS  places=15 letters=22 seen_sha256=6b223dd99e49bc1154f198771d5b48b85020256aa2170755b3ea2399ef7eaa11
2026-12-03 11:53:43 UTC  CROP  P14 P14_c02.jpg scan_box=93,1040,154,1125 size=502x700 on=G04
2026-12-03 11:55:52 UTC  APPLY  places=15 changed=12 page_sha256=04f2c229e1513880bc354991e7f56d1542e75c2c7923cec8939d1e0902b5dc58 answers_sha256=ba523007df2645b37f9cb8cd64bff077832448b045d683d3ce45ea673f5bc4dc unknown_commands=0
2026-12-03 11:55:52 UTC  DONE  all conditions hold
```
