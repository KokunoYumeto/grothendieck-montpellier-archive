## The two-object category with a prescribed square

On 157-3/327–337 the question is whether the product of two weakly terminal objects forces weak contractibility. The specific test on 331, 333, 335 and 337 uses the same object twice and gives its endomorphisms by a group of order two. The text explicitly treats the auxiliary cohomological formula on 331 as provisional. Its asserted consequence on 333, French line 34, is false for this test. The counterexample to weak contractibility survives, with an obstruction in degree three.

Let the objects be 1 and 2. A map from m to n is an n-tuple of terms, each term a coordinate in {1,…,m} and a sign in G = Z/2. Compose by substitution, adding signs modulo two. The identity selects successive coordinates with zero signs. Thus Hom(m,1) has 2m members and the pair of projections gives Hom(m,2) = Hom(m,1)² naturally in m. The object 1 is weakly terminal and 2 is its categorical square. Its fundamental groupoid is contractible by the coordinatewise cancellation argument on 327–329. It remains to test higher homology.

Over F₂ use normalized chains on the nerve. A degree n basis element is a composable n-tuple of nonidentity arrows. Its first and last faces forget an arrow and each interior face replaces two consecutive arrows by their composite. Drop faces whose composite is an identity and add the rest modulo two. There are two 0-simplices and respectively 1, 4, 4 and 15 nonidentity arrows between the ordered object pairs (1,1), (1,2), (2,1), (2,2). The following finite reduction gives all the data needed in degrees two and three.

| Degree j | Dimension of Cⱼ | Rank of ∂ⱼ |
|---|---:|---:|
| 0 | 2 | 0 |
| 1 | 24 | 1 |
| 2 | 386 | 23 |
| 3 | 6,200 | 363 |
| 4 | 99,586 | 5,836 |

For a reproducible elimination, index the (j−1)-tuples in lexicographic order. Represent each boundary by the integer obtained by toggling the bit indexed by each nondegenerate face. Retain a dictionary of nonzero columns indexed by highest nonzero bit. For each boundary, repeatedly add the retained column at its highest bit by exclusive-or. If no column is stored at that bit, retain the remainder there. The rank is the number of occupied pivot positions, because retained columns are independent and every processed boundary is in their span. This uses the full normalized nerve and involves no contraction assumptions on the category in scan 331.

It follows that dim H₂(X;F₂)=386−23−363=0, hence H²(X;F₂)=0 over the field, while Hom(G,F₂) has two elements. In contrast dim H₃(X;F₂)=6,200−363−5,836=1. In particular the nerve is simply connected and noncontractible. These mod-two computations do not alone identify its integral second homotopy group. The four-object category of 343–346 is a different example. It has homotopy type S² and realizes a terminal presheaf as a pushout of representables. Its cone tips admit no arrows between each other.

**Verification on 4 December 2026.** One GPT-6 Astra Pro instance enumerated signed coordinate terms and composed by substitution. A second instance independently encoded the arrows as equivariant functions of free two-element group sets, composed underlying functions and normalized the alternating faces over F₂. Both obtained the entire table. The two review programs are check_terminal_product.py and check_terminal_pair.py respectively. This is an archival correction and a certificate for the indicated finite example, with no assertion of priority.
