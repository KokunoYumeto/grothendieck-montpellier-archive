# How the run worked: Q62_12_62_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_12_62_022

Page: cote 62, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:17 UTC  PLACES  places=1 pictures=5 his=0 placed_by_map=10
2026-12-02 12:46:26 UTC  CROP  P11 P11_c01.jpg scan_box=1263,599,1542,978 size=515x700 on=page.jpg
2026-12-02 12:46:26 UTC  CROP  P03 P03_c01.jpg scan_box=228,1364,1042,1506 size=700x122 on=page.jpg
2026-12-02 12:46:54 UTC  READINGS  places=1 letters=2 seen_sha256=f0f5eebf9977673c37b717b13293c765a62d6b17a2262e4e107da46974ac0d49
2026-12-02 12:47:46 UTC  CROP  P11 P11_c02.jpg scan_box=1263,764,1488,959 size=700x607 on=page.jpg
2026-12-02 12:48:32 UTC  APPLY  places=1 changed=1 page_sha256=dcda17ff77948e2ff57ca85b8a3ac7fd426713588e22037195e3e99c3b6412f6 answers_sha256=f00bdf528ab9542bdd4b6c2858a4ff4db9ccf4b16e9319f39868758397078bc0 unknown_commands=0
2026-12-02 12:48:32 UTC  DONE  all conditions hold
2026-12-02 13:03:44 UTC  DONE  all conditions hold
```
