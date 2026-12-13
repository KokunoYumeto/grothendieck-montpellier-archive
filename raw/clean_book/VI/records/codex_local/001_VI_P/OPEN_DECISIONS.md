# Editorial decisions

The queue had 169 packets and no populated return. This return takes the first numbered packet, 001_VI_P, and covers VI-000923 through VI-000962.

## Seven places with surviving uncertainty

| Decision | Scan and French line | Retained reading and grounds |
| --- | --- | --- |
| VI-000936 | 032, line 10 | The baseline typewritten letter in “Mod” is a clear lowercase o. Only the bottom cup of the earlier impression survives. A displaced lowercase o is favoured, with capital O also possible. |
| VI-000938 | 033, line 45 | The presheaf hat is clear beside \(T\). Farther right, a typed cancellation covers another mark. An earlier hat is possible, but its two arms cannot be traced. The covered mark is recorded as indecipherable. |
| VI-000941 | 043, line 37 | The original type has the same head and foot in the numeral \(1\) and in the lowercase l of “lot”. The earlier definition of \(\mathrm{Fl}(M)\) favours the letter. Both readings remain under the pen correction. |
| VI-000943 | 048, line 33 | The separate hat above \(A\) and the typed cancelling cross are legible. The dark centre gives no distinct outline to the cancelled character, which could itself be another cross. |
| VI-000952 | 061, line 30 | The final capital \(I\) is clear. Two pale uprights remain under it. A displaced impression of \(I\) and a letter such as \(U\) fit what is exposed. The top and base needed to distinguish them are covered. |
| VI-000955 | 061, line 31 | The final argument is \(u\). A rising middle stroke favours an older \(a\) over \(e\), but the upper bowl is covered. The later evaluation settles the argument used in the proof. |
| VI-000958 | 063, line 20 | The reference ends “Section … 40)”. The loop before 40 resembles the section sign at the right edge of the preceding line. Its heavy oblique stroke may be retracing or cancellation. The return favours the visible section sign and retains both states. The one closing parenthesis completes “lemma (cf. below …”. |

Each of these decisions has its own JPEG and a description of the distinguishing strokes in `DECISIONS.tsv`. The second crop for VI-000958 shows the other end of the line.

## Diplomatic conventions used here

- The item list uses the older macro names `\hand` and `\over`. The page files use `\handwritten` and `\overtyped`. Each edit starts from its own language's source line. On a line with several items, each change row starts from the result of the preceding row. The French and English ledgers use the same decision ID.
- On scan 003 the two uprights connect rules projecting in opposite directions. The same stepped sign occurs between the full stop and “There”. An editable LaTeX picture preserves the marginal mark. The nearby Roman-numeral and capital-pi interpretations do not account for the two displaced rules.
- On scan 009 the handwritten “eq” occupies one typed cell. The bowl and descender below it belong to a single q. On scan 016 both digits of the handwritten 21 belong to the replacement of the earlier 8. The two-layer transcription groups the letters or digits belonging to each correction.
- On scan 018 the two labels were retyped in their new order, leaving overlapping parentheses and round letters. The common endings stay in place. On scan 063 the earlier “a)” occupies the same two cells as the start of “the”. The change ledger records a superposition at those cells.
- On scan 028 the low curling tail follows the closing quotation marks at the scan edge. The punctuation is attached to the quote. The stars used elsewhere on the sheet have crossing strokes that can be traced separately.
- On scan 055 the last two lines of the slanting marginal note were read after rotation. The reduced word between “same” and “sentences” retains its abbreviation point.
- On scan 061 the foot projecting from each loop under \(c\) and \(\delta^L\) belongs to an earlier typed \(1\). The later pen loop supplies \(0\) at both places. The endpoint identities, their evaluation below and the preceding enumeration are compared separately in `READING_FLAGS.tsv`.
- On scan 062 the internal bars of the two typed asterisks agree with the label of the transformation higher on the sheet. The interlinear composite and the reference in parentheses are both represented.
- The possible preorder notation on scan 019, the second factor on scan 033 and the reversal of endpoint roles on scan 061 are recorded in `READING_FLAGS.tsv`. Its proposed mathematical readings are kept separate from the author's visible text.

## Verification record

Replaying the 40 entries in each change ledger against its original language files reproduces all 42 delivered page files byte for byte. The edits affect 33 manuscript lines. Reconstructing the 41 JPEGs from the scan coordinates and enlargements in `DECISIONS.tsv` reproduces every crop. `CHECK_EVENTS.tsv` identifies the scan and line for each of the 40 checks.

The following SHA-256 values bind the readings to their inputs and outputs. A set digest hashes UTF-8 records sorted by relative path, each containing the forward-slash path, one tab, the lowercase file SHA-256 and one line feed.

| Scope | SHA-256 |
| --- | --- |
| Assigned rows, `ITEMS.tsv` | `6e6084d74a6dd7cf158a76acb8fd9fa970f78a4fe22b1a06784d4ecc2992969a` |
| 65 inputs, relative to the collection root (prompt, items, 21 scans, 42 source pages) | `481312c7c7b1f0a6c46b65ed9c3449dbecc3f3d923c9be014bc9b59618f7578f` |
| 90 return files, relative to `out/`, excluding this verification record’s file | `05e2bf2a9445dbfd796818cc78ce099c67dac1011c3410048717c2a877ff5443` |

The local session record identifies `gpt-6.2-astra`, reasoning effort `max`, at `2026-12-11T00:35:07.483Z`.
