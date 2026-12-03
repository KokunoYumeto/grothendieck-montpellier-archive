# How the run worked: Q157x2_18_157-2_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_18_157-2_091

Page: cote 157-2, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:42:37 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=11
2026-12-03 20:42:52 UTC  CROP  P01 P01_c01.jpg scan_box=827,42,1512,187 size=700x148
2026-12-03 20:42:52 UTC  CROP  P02 P02_c01.jpg scan_box=679,861,1280,987 size=700x147
2026-12-03 20:42:52 UTC  CROP  P06 P06_c01.jpg scan_box=692,1604,1368,1729 size=700x129
2026-12-03 20:42:52 UTC  CROP  P08 P08_c01.jpg scan_box=950,1870,1629,1976 size=700x109
2026-12-03 20:42:53 UTC  CROP  P08 P08_c02.jpg scan_box=452,1999,720,2111 size=700x293
2026-12-03 20:42:53 UTC  CROP  P10 P10_c01.jpg scan_box=443,2095,693,2198 size=700x288
2026-12-03 20:42:53 UTC  CROP  P11 P11_c01.jpg scan_box=805,2077,971,2182 size=700x443
2026-12-03 20:42:53 UTC  CROP  P02 P02_c02.jpg scan_box=227,283,921,822 size=700x544 on=page.jpg
2026-12-03 20:42:53 UTC  CROP  P02 P02_c03.jpg scan_box=917,283,1615,822 size=700x541 on=page.jpg
2026-12-03 20:43:05 UTC  READINGS  places=6 letters=6 seen_sha256=ab92bae07bf3a11ff8c2e3bc9228175e0a80acee4821205b42e0f8d7e649bf4c
2026-12-03 20:43:53 UTC  APPLY  places=6 changed=5 page_sha256=89a8dcbc8eb791b5b64a58e3f59a04d753bca0ced7a6717629f460da2618fe6a answers_sha256=a05d02a6f4fa4f5d0b48b255e38df030f561a3812326218e28fb822ee58283f7 unknown_commands=0
2026-12-03 20:43:53 UTC  DONE  all conditions hold
2026-12-03 20:45:26 UTC  APPLY  places=6 changed=5 page_sha256=58040a048bd5159b593b47339026fa0bee6584f2f863f8c420f550a3ffac27d7 answers_sha256=026b67311b6bc9e90fc89a9ec31483c60bf5a85820cfbe2ff8dc243d05010e9a unknown_commands=0
2026-12-03 20:45:26 UTC  DONE  all conditions hold
2026-12-03 20:45:38 UTC  DONE  all conditions hold
```
