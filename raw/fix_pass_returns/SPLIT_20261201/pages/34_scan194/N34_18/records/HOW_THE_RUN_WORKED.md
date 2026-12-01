# How the run worked: N34_18_34_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_18_34_194

Page: cote 34, scan 194. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:52:58 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-01 17:53:23 UTC  CROP  P04 P04_c01.jpg scan_box=277,300,502,401 size=700x314
2026-12-01 17:53:23 UTC  CROP  P06 P06_c01.jpg scan_box=1037,410,1126,480 size=700x551
2026-12-01 17:53:23 UTC  CROP  P07 P07_c01.jpg scan_box=432,864,589,934 size=700x312
2026-12-01 17:53:23 UTC  CROP  P08 P08_c01.jpg scan_box=785,853,861,906 size=700x488
2026-12-01 17:53:24 UTC  CROP  P11 P11_c01.jpg scan_box=1347,1075,1660,1168 size=700x208
2026-12-01 17:53:24 UTC  CROP  P16 P16_c01.jpg scan_box=652,1318,790,1379 size=700x309
2026-12-01 17:53:53 UTC  CROP  P11 P11_c02.jpg scan_box=1474,1053,1633,1131 size=700x343
2026-12-01 17:54:05 UTC  READINGS  places=6 letters=11 seen_sha256=77cb5e8558314b44105e38cdafbea0f2e4841f3b90de74ecb661066a02752d56
2026-12-01 17:55:04 UTC  CROP  P04 P04_c02.jpg scan_box=324,339,478,407 size=700x309
2026-12-01 17:55:48 UTC  APPLY  places=6 changed=4 page_sha256=9eeb2f96f7ffa04629aa16340d4115d3213db198c25eaa16de7ab33c509854af answers_sha256=de9b976b2007c603833534482db9473cbf399e39c981e72ba083db7d09680bed unknown_commands=0
2026-12-01 17:55:48 UTC  DONE  all conditions hold
2026-12-01 18:02:40 UTC  DONE  all conditions hold
```
