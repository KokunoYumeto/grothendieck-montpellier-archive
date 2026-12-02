# How the run worked: P70_07_70_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_07_70_095

Page: cote 70, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 08:17:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:31 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=20
2026-12-02 08:08:25 UTC  CROP  P01 P01_c01.jpg scan_box=323,34,413,108 size=700x576
2026-12-02 08:08:25 UTC  CROP  P02 P02_c01.jpg scan_box=412,122,462,179 size=614x700
2026-12-02 08:08:25 UTC  CROP  P12 P12_c01.jpg scan_box=1261,467,1447,538 size=700x267
2026-12-02 08:08:25 UTC  CROP  P13 P13_c01.jpg scan_box=1376,560,1673,623 size=700x148
2026-12-02 08:08:25 UTC  CROP  P15 P15_c01.jpg scan_box=821,666,1035,739 size=700x239
2026-12-02 08:08:25 UTC  CROP  P17 P17_c01.jpg scan_box=697,983,1323,1048 size=700x73
2026-12-02 08:08:26 UTC  CROP  P19 P19_c01.jpg scan_box=815,1253,1082,1317 size=700x168
2026-12-02 08:08:26 UTC  CROP  P21 P21_c01.jpg scan_box=299,111,356,164 size=700x651 on=G01
2026-12-02 08:08:26 UTC  CROP  P16 P16_c01.jpg scan_box=1389,646,1673,771 size=700x308
2026-12-02 08:08:26 UTC  CROP  P06 P06_c01.jpg scan_box=1143,204,1367,278 size=700x231
2026-12-02 08:09:14 UTC  READINGS  places=8 letters=15 seen_sha256=a74e86452d36fe4cd2920a0f91faf8ea4983cbb410801394f53d28224c1cedb0
2026-12-02 08:11:37 UTC  APPLY  places=8 changed=5 page_sha256=d46b284f1ed3e7cb3c4b2291885915a0bd25f79dbf1d0cad519a212e1ae253e0 answers_sha256=4d0d26ecf3ef232aa35cd3548f8bca41d00674baee41efe6a55e1232fb129c8c unknown_commands=0
2026-12-02 08:11:37 UTC  DONE  all conditions hold
2026-12-02 08:15:13 UTC  APPLY  places=8 changed=5 page_sha256=d46b284f1ed3e7cb3c4b2291885915a0bd25f79dbf1d0cad519a212e1ae253e0 answers_sha256=f55febbbca9a0ba44d9c453fdceb436d71a2f0b371d28b458d82b178f8538781 unknown_commands=0
2026-12-02 08:15:13 UTC  DONE  all conditions hold
2026-12-02 08:17:35 UTC  DONE  all conditions hold
```
