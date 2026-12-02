# How the run worked: Q55_03_55_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_03_55_017

Page: cote 55, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:48 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-02 11:52:11 UTC  CROP  P01 P01_c01.jpg scan_box=280,239,621,324 size=700x174
2026-12-02 11:52:11 UTC  CROP  P04 P04_c01.jpg scan_box=530,944,1273,1046 size=700x96
2026-12-02 11:52:11 UTC  CROP  P06 P06_c01.jpg scan_box=688,1177,910,1249 size=700x227
2026-12-02 11:52:11 UTC  CROP  P07 P07_c01.jpg scan_box=1216,1165,1294,1241 size=700x682
2026-12-02 11:52:11 UTC  CROP  P10 P10_c01.jpg scan_box=878,1504,1254,1587 size=700x155
2026-12-02 11:52:12 UTC  CROP  P12 P12_c01.jpg scan_box=1420,1504,1502,1593 size=645x700
2026-12-02 11:52:12 UTC  CROP  P13 P13_c01.jpg scan_box=924,1812,1078,1916 size=700x473
2026-12-02 11:52:12 UTC  CROP  P14 P14_c01.jpg scan_box=1180,1876,1630,2000 size=700x193
2026-12-02 11:52:12 UTC  CROP  P15 P15_c01.jpg scan_box=1202,2126,1278,2167 size=700x378
2026-12-02 11:52:12 UTC  CROP  P16 P16_c01.jpg scan_box=1290,2120,1596,2172 size=700x119
2026-12-02 11:53:53 UTC  CROP  P15 P15_c02.jpg scan_box=1193,2101,1278,2164 size=700x519
2026-12-02 11:55:20 UTC  READINGS  places=9 letters=16 seen_sha256=31191ea8b89312c0755537288e43a49b1433fef4e49bdd91a8df16892ae33fee
2026-12-02 11:59:52 UTC  CROP  X01 X01_c01.jpg scan_box=665,1056,1021,1149 size=700x183 on=G02
2026-12-02 12:01:43 UTC  APPLY  places=9 changed=6 page_sha256=3f7155f94fcb9a07bc9a105bfd9a3b6cb08f4745cae5d06ddfe05668698886fd answers_sha256=bc40d82743f5a8948ac67ddffa8f3f97522a21c7577b04ccfbedb3c18560968f unknown_commands=0
2026-12-02 12:01:43 UTC  DONE  all conditions hold
2026-12-02 12:04:12 UTC  DONE  all conditions hold
```
