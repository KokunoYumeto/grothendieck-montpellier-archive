# How the run worked: Q134x2_23_134-2_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_23_134-2_096

Page: cote 134-2, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 19:32:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:28:06 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=36
2026-12-02 19:29:41 UTC  CROP  P07 P07_c01.jpg scan_box=555,772,740,822 size=700x189
2026-12-02 19:29:41 UTC  CROP  P13 P13_c01.jpg scan_box=714,1047,840,1089 size=700x233
2026-12-02 19:29:41 UTC  CROP  P16 P16_c01.jpg scan_box=156,1195,346,1255 size=700x221
2026-12-02 19:29:41 UTC  CROP  P19 P19_c01.jpg scan_box=675,1305,987,1379 size=700x166
2026-12-02 19:29:42 UTC  CROP  P19 P19_c02.jpg scan_box=536,1372,764,1467 size=700x292
2026-12-02 19:29:42 UTC  CROP  P30 P30_c01.jpg scan_box=1060,1778,1240,1828 size=700x194
2026-12-02 19:29:43 UTC  CROP  P31 P31_c01.jpg scan_box=1233,1779,1335,1828 size=700x336
2026-12-02 19:29:43 UTC  CROP  P32 P32_c01.jpg scan_box=210,1830,273,1883 size=700x589
2026-12-02 19:29:43 UTC  CROP  P35 P35_c01.jpg scan_box=1228,2098,1392,2154 size=700x239
2026-12-02 19:30:24 UTC  READINGS  places=9 letters=9 seen_sha256=e0f281cb3d281452112d1c2d6ba0f4a83620658befe41a8d25c60a36bdd4cb96
2026-12-02 19:32:06 UTC  APPLY  places=9 changed=6 page_sha256=66932fa2700b7ac61b77826931da337896de6fb9ebeb25639f67649c4d8f0f3e answers_sha256=36f37c6649394dd82c00176a7e11303818711955b1c52591f6f72485674d7aab unknown_commands=0
2026-12-02 19:32:07 UTC  DONE  all conditions hold
```
