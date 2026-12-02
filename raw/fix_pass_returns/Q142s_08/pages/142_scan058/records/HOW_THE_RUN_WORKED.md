# How the run worked: Q142s_08_142_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_08_142_058

Page: cote 142, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:07 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=24
2026-12-02 15:54:04 UTC  CROP  X01 X01_c01.jpg scan_box=607,30,1011,162 size=700x229 on=G01
2026-12-02 15:54:04 UTC  CROP  P03 P03_c01.jpg scan_box=823,127,1285,239 size=700x170
2026-12-02 15:54:04 UTC  CROP  P09 P09_c01.jpg scan_box=528,754,998,878 size=700x185
2026-12-02 15:54:05 UTC  CROP  P15 P15_c01.jpg scan_box=774,1340,1299,1463 size=700x164
2026-12-02 15:54:05 UTC  CROP  P16 P16_c01.jpg scan_box=1018,1432,1362,1501 size=700x140
2026-12-02 15:54:05 UTC  CROP  P26 P26_c01.jpg scan_box=1000,1692,1562,1826 size=700x167
2026-12-02 15:54:05 UTC  CROP  P27 P27_c01.jpg scan_box=760,1709,884,1888 size=485x700
2026-12-02 15:54:05 UTC  CROP  P28 P28_c01.jpg scan_box=904,1856,1397,1960 size=700x148
2026-12-02 15:54:05 UTC  CROP  P29 P29_c01.jpg scan_box=654,1947,1211,2137 size=700x239
2026-12-02 15:54:06 UTC  CROP  P35 P35_c01.jpg scan_box=23,682,663,1085 size=700x441
2026-12-02 15:54:06 UTC  CROP  P36 P36_c01.jpg scan_box=23,1558,335,2056 size=439x700 on=page.jpg
2026-12-02 15:54:06 UTC  CROP  X02 X02_c01.jpg scan_box=1328,1592,1555,1672 size=700x247 on=G05
2026-12-02 15:54:53 UTC  CROP  P35 P35_c02.jpg scan_box=23,1048,597,1633 size=687x700
2026-12-02 15:54:53 UTC  CROP  P31 P31_c01.jpg scan_box=990,2227,1114,2281 size=700x305
2026-12-02 15:55:38 UTC  READINGS  places=12 letters=14 seen_sha256=7012ee51a20a7fc273481217ba7c61f6925d886891d608323d29722059d28ea9
2026-12-02 15:57:46 UTC  APPLY  places=12 changed=7 page_sha256=3f6e973437510e6ca59b1fb6de1d59c444625dc880439c45e3bb626720aea31e answers_sha256=b5bca804034eb0ad85d3372d6d8751c0b2f5141817b65fa56cc8123d8ab1f67c unknown_commands=0
2026-12-02 15:57:46 UTC  DONE  all conditions hold
```
