# How the run worked: Q148s_04_148_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_04_148_049

Page: cote 148, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:38 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=16
2026-12-02 15:47:17 UTC  CROP  P01 P01_c01.jpg scan_box=746,83,977,156 size=700x221
2026-12-02 15:47:18 UTC  CROP  P03 P03_c01.jpg scan_box=467,460,603,553 size=700x479
2026-12-02 15:47:18 UTC  CROP  P05 P05_c01.jpg scan_box=1107,900,1498,1019 size=700x213
2026-12-02 15:47:18 UTC  CROP  P05 P05_c02.jpg scan_box=550,916,878,1080 size=700x350
2026-12-02 15:47:18 UTC  CROP  P10 P10_c01.jpg scan_box=674,1296,1214,1410 size=700x148
2026-12-02 15:47:18 UTC  CROP  P16 P16_c01.jpg scan_box=446,2091,1058,2188 size=700x111
2026-12-02 15:47:18 UTC  CROP  P17 P17_c01.jpg scan_box=27,670,593,1039 size=700x456 on=G02
2026-12-02 15:47:18 UTC  CROP  P17 P17_c02.jpg scan_box=0,936,457,1620 size=468x700 on=G03
2026-12-02 15:47:19 UTC  CROP  P12 P12_c01.jpg scan_box=698,1789,884,1878 size=700x335
2026-12-02 15:48:24 UTC  READINGS  places=6 letters=6 seen_sha256=40e4708b006eb8ffb6010f5601a28b022e4926786a239c485d7f6151e67392e4
2026-12-02 15:49:10 UTC  CROP  P18 P18_c01.jpg scan_box=11,1547,256,2074 size=325x700 on=page.jpg
2026-12-02 15:50:14 UTC  APPLY  places=6 changed=2 page_sha256=c639248acf94e49d125c2717cf3f5eb0a495a8f22ebe260e35f419cce8f0f492 answers_sha256=9e39055745adb86be4efa6d67d320e3e85b4eecb97609d92cf07c4e32720d1de unknown_commands=1
2026-12-02 15:50:14 UTC  DONE  all conditions hold
```
