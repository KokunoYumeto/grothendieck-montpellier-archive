# How the run worked: Q14_05_14_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_05_14_068

Page: cote 14, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:03 UTC.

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
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:48 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=16
2026-12-02 12:34:15 UTC  CROP  P01 P01_c01.jpg scan_box=638,91,977,171 size=700x165
2026-12-02 12:34:15 UTC  CROP  P02 P02_c01.jpg scan_box=209,177,499,256 size=700x191
2026-12-02 12:34:16 UTC  CROP  P05 P05_c01.jpg scan_box=1007,408,1221,488 size=700x262
2026-12-02 12:34:16 UTC  CROP  P05 P05_c02.jpg scan_box=1341,395,1598,489 size=700x256
2026-12-02 12:34:16 UTC  CROP  P05 P05_c03.jpg scan_box=664,514,958,624 size=700x262
2026-12-02 12:34:16 UTC  CROP  P06 P06_c01.jpg scan_box=187,1017,513,1102 size=700x183
2026-12-02 12:34:16 UTC  CROP  P07 P07_c01.jpg scan_box=184,1168,530,1263 size=700x192
2026-12-02 12:34:16 UTC  CROP  P09 P09_c01.jpg scan_box=191,1274,557,1373 size=700x189
2026-12-02 12:34:17 UTC  CROP  P10 P10_c01.jpg scan_box=839,1323,1048,1422 size=700x332
2026-12-02 12:34:17 UTC  CROP  P11 P11_c01.jpg scan_box=666,1473,784,1588 size=700x682
2026-12-02 12:34:17 UTC  CROP  P11 P11_c02.jpg scan_box=952,1480,1308,1589 size=700x214
2026-12-02 12:34:17 UTC  CROP  P13 P13_c01.jpg scan_box=629,1839,1041,1930 size=700x155
2026-12-02 12:34:17 UTC  CROP  P14 P14_c01.jpg scan_box=218,1943,499,2034 size=700x227
2026-12-02 12:34:18 UTC  CROP  P14 P14_c02.jpg scan_box=869,1930,1003,2033 size=700x538
2026-12-02 12:36:01 UTC  READINGS  places=12 letters=24 seen_sha256=cfc41ab9956484ea562cee15ee820478d2e23628a436697b736517cb106178d1
2026-12-02 12:38:22 UTC  APPLY  places=12 changed=7 page_sha256=4a0072e2f0900a0047de7034326d75962229d1edef4aa1305408f93080d5ee0d answers_sha256=9f800bc74c2b022c1636777ac232502cce3c9b735888ae83bcba4fec3a457ca4 unknown_commands=1
2026-12-02 12:38:22 UTC  DONE  all conditions hold
2026-12-02 12:39:07 UTC  APPLY  places=12 changed=7 page_sha256=decfe403868fa08e8d6cead2a52171baeeef758305d8c5f833c2a261eff02194 answers_sha256=18217122431eef96a600c4f4b95f3ce31787dc6a13e7864e49380519d63b6bcf unknown_commands=0
2026-12-02 12:39:07 UTC  DONE  all conditions hold
2026-12-02 12:56:03 UTC  DONE  all conditions hold
```
