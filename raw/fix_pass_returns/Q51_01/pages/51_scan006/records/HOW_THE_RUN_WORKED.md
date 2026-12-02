# How the run worked: Q51_01_51_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_01_51_006

Page: cote 51, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 11:56:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:17 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-02 11:39:15 UTC  CROP  P02 P02_c01.jpg scan_box=270,224,460,300 size=700x280
2026-12-02 11:39:15 UTC  CROP  P04 P04_c01.jpg scan_box=283,284,570,403 size=700x290
2026-12-02 11:39:15 UTC  CROP  P07 P07_c01.jpg scan_box=1242,419,1339,508 size=700x642
2026-12-02 11:39:15 UTC  CROP  P08 P08_c01.jpg scan_box=1000,546,1234,625 size=700x236
2026-12-02 11:39:16 UTC  CROP  P11 P11_c01.jpg scan_box=751,850,893,932 size=700x404
2026-12-02 11:39:16 UTC  CROP  P12 P12_c01.jpg scan_box=337,933,643,1022 size=700x204
2026-12-02 11:39:16 UTC  CROP  P13 P13_c01.jpg scan_box=300,1032,699,1129 size=700x170
2026-12-02 11:39:16 UTC  CROP  P14 P14_c01.jpg scan_box=1067,1028,1349,1105 size=700x191
2026-12-02 11:39:17 UTC  CROP  P15 P15_c01.jpg scan_box=990,1086,1165,1182 size=700x384
2026-12-02 11:39:17 UTC  CROP  P16 P16_c01.jpg scan_box=1332,1213,1418,1283 size=700x570
2026-12-02 11:39:17 UTC  CROP  P19 P19_c01.jpg scan_box=646,1527,779,1603 size=700x400
2026-12-02 11:40:31 UTC  READINGS  places=11 letters=22 seen_sha256=cdd7b23bd79f05358df51197f6b2c3d07206c522f3687782d8b88bc08e2a7357
2026-12-02 11:41:37 UTC  CROP  P12 P12_c02.jpg scan_box=422,930,577,998 size=700x307
2026-12-02 11:41:37 UTC  CROP  P13 P13_c02.jpg scan_box=304,1042,373,1127 size=568x700
2026-12-02 11:42:42 UTC  APPLY  places=11 changed=7 page_sha256=1e8928363ac392c5f258addeb8b82e8226afe9a669961781e4388dc04aa763ac answers_sha256=e7c66e107763bd6723fea78f160c1c9af5bb8c0d7b029482a9725fec7affc0ba unknown_commands=0
2026-12-02 11:42:42 UTC  DONE  all conditions hold
2026-12-02 11:56:22 UTC  DONE  all conditions hold
```
