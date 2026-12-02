# How the run worked: Q93_05_93_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_05_93_162

Page: cote 93, scan 162. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:24 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-02 11:50:49 UTC  CROP  P01 P01_c01.jpg scan_box=178,53,277,177 size=559x700
2026-12-02 11:50:49 UTC  CROP  P02 P02_c01.jpg scan_box=1096,217,1348,279 size=700x172
2026-12-02 11:50:49 UTC  CROP  P03 P03_c01.jpg scan_box=603,586,1075,687 size=700x150
2026-12-02 11:50:50 UTC  CROP  P03 P03_c02.jpg scan_box=1145,540,1675,696 size=700x206 on=page.jpg
2026-12-02 11:50:50 UTC  CROP  P05 P05_c01.jpg scan_box=528,823,998,939 size=700x173
2026-12-02 11:50:50 UTC  CROP  P06 P06_c01.jpg scan_box=561,968,875,1073 size=700x234
2026-12-02 11:50:50 UTC  CROP  P07 P07_c01.jpg scan_box=306,1220,620,1285 size=700x145
2026-12-02 11:50:50 UTC  CROP  P09 P09_c01.jpg scan_box=270,1340,373,1394 size=700x367
2026-12-02 11:50:50 UTC  CROP  P10 P10_c01.jpg scan_box=255,1247,955,1341 size=700x94
2026-12-02 11:50:51 UTC  CROP  P10 P10_c02.jpg scan_box=940,1170,1605,1273 size=700x108
2026-12-02 11:50:51 UTC  CROP  P13 P13_c01.jpg scan_box=1365,1524,1472,1583 size=700x386
2026-12-02 11:50:51 UTC  CROP  P14 P14_c01.jpg scan_box=968,1689,1329,1808 size=700x231
2026-12-02 11:50:51 UTC  CROP  P16 P16_c01.jpg scan_box=1255,1821,1567,1930 size=700x245
2026-12-02 11:50:51 UTC  CROP  P17 P17_c01.jpg scan_box=514,2024,681,2101 size=700x323
2026-12-02 11:50:51 UTC  CROP  P20 P20_c01.jpg scan_box=341,377,815,501 size=700x183 on=G02
2026-12-02 11:50:52 UTC  CROP  P21 P21_c01.jpg scan_box=21,2068,104,2123 size=700x464 on=G05
2026-12-02 11:52:09 UTC  READINGS  places=14 letters=28 seen_sha256=d76340dff7693930d00f430a4cf835cdbbf5ead2b61e6157391e4c5d2f54c1f1
2026-12-02 11:53:21 UTC  CROP  P20 P20_c02.jpg scan_box=1426,1157,1618,1237 size=700x292 on=G03
2026-12-02 11:53:21 UTC  CROP  P21 P21_c02.jpg scan_box=1045,1806,1572,1930 size=700x165 on=G05
2026-12-02 11:55:12 UTC  APPLY  places=14 changed=4 page_sha256=b120aa6b71cf15cb328b5f021cf6dfb48cfee34a0bbb151f0ea281fa790856df answers_sha256=b72e79fe7a088682b10821869ce8098d6c9c8ff80b34cc7225f7554c2c91d014 unknown_commands=0
2026-12-02 11:55:12 UTC  DONE  all conditions hold
2026-12-02 12:20:56 UTC  DONE  all conditions hold
```
