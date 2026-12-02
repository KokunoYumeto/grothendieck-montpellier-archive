# How the run worked: P83_01_83_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_01_83_008

Page: cote 83, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:05:43 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-02 08:06:27 UTC  CROP  P01 P01_c01.jpg scan_box=193,74,468,167 size=700x237
2026-12-02 08:06:27 UTC  CROP  P01 P01_c02.jpg scan_box=202,175,891,280 size=700x107
2026-12-02 08:06:27 UTC  CROP  P03 P03_c01.jpg scan_box=1298,561,1666,737 size=700x335
2026-12-02 08:06:27 UTC  CROP  P06 P06_c01.jpg scan_box=1331,876,1587,968 size=700x252
2026-12-02 08:06:27 UTC  CROP  P09 P09_c01.jpg scan_box=1285,1053,1562,1173 size=700x303
2026-12-02 08:06:27 UTC  CROP  P11 P11_c01.jpg scan_box=1182,1242,1507,1347 size=700x226
2026-12-02 08:06:27 UTC  CROP  P12 P12_c01.jpg scan_box=877,1379,1170,1474 size=700x227
2026-12-02 08:06:28 UTC  CROP  P13 P13_c01.jpg scan_box=311,1464,1024,1609 size=700x142
2026-12-02 08:06:28 UTC  CROP  P13 P13_c02.jpg scan_box=1333,1438,1651,1527 size=700x196
2026-12-02 08:06:28 UTC  CROP  P15 P15_c01.jpg scan_box=313,1573,833,1665 size=700x124
2026-12-02 08:06:28 UTC  CROP  P16 P16_c01.jpg scan_box=302,1640,873,1720 size=700x98
2026-12-02 08:06:28 UTC  CROP  P21 P21_c01.jpg scan_box=1230,2187,1648,2296 size=700x183 on=G04
2026-12-02 08:06:28 UTC  CROP  P21 P21_c02.jpg scan_box=1111,2280,1660,2352 size=700x92 on=G04
2026-12-02 08:07:09 UTC  CROP  P01 P01_c03.jpg scan_box=688,193,939,274 size=700x226
2026-12-02 08:08:24 UTC  READINGS  places=10 letters=20 seen_sha256=2a1cd0d4dc4af07ff7566c38d1d9f3a608583ae05a8cd9291491af36abd22efe
2026-12-02 08:16:19 UTC  APPLY  places=10 changed=7 page_sha256=000bcbec3636ecbdaa9e5de6e1952f14beb1b9f526da0c5e4e15838a379dee21 answers_sha256=32649b3212adc9c8c1aca87c181953525a9242cb737f045858e776b58f51cc14 unknown_commands=0
2026-12-02 08:16:19 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:22:37 UTC  APPLY  places=10 changed=7 page_sha256=000bcbec3636ecbdaa9e5de6e1952f14beb1b9f526da0c5e4e15838a379dee21 answers_sha256=32649b3212adc9c8c1aca87c181953525a9242cb737f045858e776b58f51cc14 unknown_commands=0
2026-12-02 08:22:37 UTC  DONE  all conditions hold
2026-12-02 08:35:00 UTC  CROP  X01 X01_c01.jpg scan_box=151,1512,667,1621 size=700x148 on=page.jpg
2026-12-02 08:35:40 UTC  APPLY  places=10 changed=7 page_sha256=000bcbec3636ecbdaa9e5de6e1952f14beb1b9f526da0c5e4e15838a379dee21 answers_sha256=6ebde2934637a0fe34c953cdaaea391532386859702b154679d1c74df20d516c unknown_commands=0
2026-12-02 08:35:40 UTC  DONE  all conditions hold
2026-12-02 08:37:47 UTC  DONE  all conditions hold
```
