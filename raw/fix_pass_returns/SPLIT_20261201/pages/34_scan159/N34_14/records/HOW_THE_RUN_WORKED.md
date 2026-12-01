# How the run worked: N34_14_34_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_14_34_159

Page: cote 34, scan 159. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:25 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=6
2026-12-01 17:49:50 UTC  CROP  P02 P02_c01.jpg scan_box=615,127,767,189 size=700x286
2026-12-01 17:49:50 UTC  CROP  P03 P03_c01.jpg scan_box=638,302,882,375 size=700x209
2026-12-01 17:49:50 UTC  CROP  P03 P03_c02.jpg scan_box=979,293,1392,369 size=700x129
2026-12-01 17:49:51 UTC  CROP  P10 P10_c01.jpg scan_box=346,901,607,997 size=700x257
2026-12-01 17:49:51 UTC  CROP  P10 P10_c02.jpg scan_box=648,841,979,932 size=700x192
2026-12-01 17:49:51 UTC  CROP  P10 P10_c03.jpg scan_box=709,924,1229,1002 size=700x105
2026-12-01 17:49:52 UTC  CROP  P11 P11_c01.jpg scan_box=557,1105,870,1200 size=700x212
2026-12-01 17:49:52 UTC  CROP  P11 P11_c02.jpg scan_box=1007,1070,1342,1178 size=700x226
2026-12-01 17:49:52 UTC  CROP  P12 P12_c01.jpg scan_box=552,1198,808,1277 size=700x216
2026-12-01 17:49:53 UTC  CROP  P12 P12_c02.jpg scan_box=874,1161,1199,1243 size=700x177
2026-12-01 17:50:10 UTC  CROP  P10 P10_c04.jpg scan_box=700,902,859,949 size=700x207
2026-12-01 17:50:11 UTC  CROP  P16 P16_c01.jpg scan_box=927,1819,1577,1941 size=700x131 on=page.jpg
2026-12-01 17:50:26 UTC  READINGS  places=6 letters=12 seen_sha256=a3b18a9680aacf0207f70ec97418bffef19eb1cd7a073468cabb9d7967de7a8f
2026-12-01 17:51:21 UTC  APPLY  places=6 changed=3 page_sha256=e33eb5ea01742dd7f6598cdb8d2761da75f1be6f7fc7a4dafb43d24967b87067 answers_sha256=c3058f58036ca2e10c14dc840adeff8f2200fda98c9bb0707e774a38a04f8cbc unknown_commands=0
2026-12-01 17:51:22 UTC  DONE  all conditions hold
2026-12-01 18:06:56 UTC  DONE  all conditions hold
2026-12-01 18:08:25 UTC  DONE  all conditions hold
```
