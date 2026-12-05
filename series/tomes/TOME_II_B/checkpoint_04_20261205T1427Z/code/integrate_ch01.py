"""Integrate inspected Chapter 1 proof fragments by explicit unique anchors."""
from pathlib import Path
import argparse, hashlib, json

ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('fragment',choices=['site','abstract'])
    args=parser.parse_args()
    chapter=ROOT/'chapters/01_correspondences.tex'
    original=chapter.read_text()
    if args.fragment=='site':
        source=ROOT/'records/CH01_SITE_BRIDGE_PROPOSED.tex'
        fragment='\n'.join(line for line in source.read_text().splitlines()
                           if not line.startswith('%')).strip()
        marker=r'\begin{example}[The Euler functional on $K_0$]'
        site,euler=fragment.split(marker,1)
        euler=marker+euler
        if r'\label{prop:site-acyclicity-full}' in original:
            print('site fragment already integrated; no changes')
            return
        anchor=r'\section{Abelian varieties: rational classes and integral lattices}'
        assert original.count(anchor)==1
        updated=original.replace(anchor,site.strip()+'\n\n'+anchor)
        anchor=r'\section{Finite sets and the external-product hypothesis}'
        assert updated.count(anchor)==1
        updated=updated.replace(anchor,euler.strip()+'\n\n'+anchor)
    elif args.fragment=='abstract':
        source=ROOT/'records/derivations/abstract_kernel_proposed.tex'
        fragment='\n'.join(line for line in source.read_text().splitlines()
                           if not line.startswith('%')).strip()
        if r'\label{prop:abstract-kernel-category}' in original:
            print('abstract fragment already integrated; no changes')
            return
        fragment=fragment.replace(r'\subsection{The abstract push--pull category}',
                                  r'\section{The abstract push--pull category}',1)
        fragment=fragment.replace(r'\label{prop:abstract-stable-kernel-families}',
            r'\label{prop:abstract-stable-kernel-families}'+'\n'+
            r'\label{prop:stable-family-characterization}',1)
        start=original.index(r'\label{prop:stable-family-characterization}')
        end=original.index(r'\hispassage{coordinate-criterion}',start)
        replacement=('Proposition~\\ref{prop:abstract-stable-kernel-families} gives the\n'
          'converse description by kernel subcategories. The stability target\n'
          'must be $C_m$ itself: containment in the ambient $H^*(X^m)$\n'
          'would impose no restriction. The equality concerns classes of\n'
          'kernels, rather than only their realized operators.\n\n')
        updated=original[:start]+replacement+original[end:]
        anchor=r'\section{What trace duality determines}'
        assert updated.count(anchor)==1
        updated=updated.replace(anchor,fragment+'\n\n'+anchor)
    chapter.write_text(updated)
    receipt={'fragment':args.fragment,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
             'before_chapter_sha256':hashlib.sha256(original.encode()).hexdigest(),
             'after_chapter_sha256':hashlib.sha256(updated.encode()).hexdigest(),
             'review':('Root read the entire proposed text and source-bridge audit before integration; primary manuscript statements and Stacks02UO reopened.' if args.fragment=='site' else 'Root read the full saved derivation and full proposed fragment before integration. Earlier special-system proof exposure is explicitly retained in the derivation receipt.')}
    (ROOT/('records/CH01_'+args.fragment.upper()+'_INTEGRATION.json')).write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':
    main()
