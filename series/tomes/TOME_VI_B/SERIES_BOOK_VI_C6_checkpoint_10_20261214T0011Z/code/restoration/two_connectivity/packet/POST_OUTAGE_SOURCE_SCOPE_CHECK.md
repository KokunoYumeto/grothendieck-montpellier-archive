# Post-outage source and statement scope check

The reconstructed section has been compared with the exact surviving v2 packet, SHA256 `7dccb09b30dce876bdbd7dafb33c7308d9e127a5a99239fd4b7c1b1234be67de`. After the section-title line, the files are byte-identical. Both numbered statements and every proof paragraph therefore retain the admitted scope. The inventory statements are extracted directly from that source and checked for exact equality.

The restored Tome B primary LaTeX files for Lurie have been hashed and compared with the historical distinct-review receipt:

| Primary file under `source_b/library/Lurie2009HTT` | Bytes | SHA256 | Comparison |
| --- | ---: | --- | --- |
| `chap1sec2-language.tex` | 83,657 | `d22865e1144de2102c16a6d1ee12c20218c4f48032026e511ccbcab0fb45569c` | Exact match |
| `chap2sec2-equivalence.tex` | 96,133 | `60704e95fdbfe27163a3490a79de1804c13dae994dd541bdacd020c66f9fdcd6` | Exact match |

The first restored file was reopened at the subsection The Homotopy Category, including Proposition 1.2.3.1 (source label `leftadj`), its full proof, the fibrancy qualification for passing from simplicial categories, and the generators-and-relations presentation. The adjunction used by the v2 proof is exactly the ordinary nerve/homotopy-category adjunction, with the enrichment forgotten. Applying it degreewise to products with simplices identifies maps and natural transformations into ordinary nerves.

The second restored file was reopened at Theorem 2.2.5.1 (source label `biggier`), the preceding construction context, Lemma `rugg` with its proof, and the complete displayed proof of the model comparison. It supplies the simplicial-category presentation invoked in the connectivity lemma. The earlier foundational inputs in that proof remain imported. The supplied lemma proof still contains the previously recorded wording 'trivial fibration' where the argument needs 'trivial cofibration'; no unchecked claim about a published-edition typo is made.

The temporary primary PDFs for Abellán, Clarke--Scherer--Zeilberger, Galatius--Randal-Williams and Steinebrunner were lost during the outage. Their exact historical reading boundaries, hashes and reviewer receipts survive. This restoration does not describe those documents as newly downloaded or reread. The retained full root admission explicitly includes its own direct checks of those sources. No new source theorem is introduced by the reconstruction.

No stronger conclusion is inserted: two-connectivity of the free total and three-connectivity of the comparison are preserved; injectivity in degree three and weak contractibility remain open. The current forward reference from Corollary 4.20 records the zero cokernel that follows from the already admitted proposition. No original existence status changes.
