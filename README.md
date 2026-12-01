# Adjacent units of maximal order in odd residue rings

## Problem Statement

For odd $m>1$, OEIS A397683 counts residues $x$ such that $x$ and $x+1$ are units modulo $m$ of equal multiplicative order. The zero classification has an earlier formal proof. [OEIS A397683](https://oeis.org/A397683) · [Prior Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/38095)

## Main Result

Except for powers of 3 and powers of 7, every odd modulus greater than one has adjacent units both of order exactly $\lambda(m)$, the Carmichael function. At the exceptions no adjacent units have equal order. The proof also gives a product lower bound on the number of maximal-order pairs.

## How to Verify

Run `python3 verify.py` with Python 3.10 or later. It reports direct enumeration through modulus 255 and verifies 4,988 constructed pairs through odd modulus 10001. Run `python3 verify.py --modulus 21` for the pair 10 and 11 of order 6. The [English PDF](proof.pdf), [LaTeX source](proof.tex) and [Chinese proof](中文证明.md) contain the proof. Rebuild the PDF with `tectonic proof.tex`.

## Proof Overview

Consecutive primitive roots modulo a good prime lift to a pair of maximal order modulo its powers. At powers of 3 and 7, choose base pairs whose two orders differ by a factor of 2. The least common multiple across the prime-power factors supplies this factor on both sides, using a good prime component or opposite orientations at 3 and 7. The Chinese remainder theorem then constructs the pair.

## AI Assistance Disclosure

Zhang Weizhi (Capital Medical University) directed the project. OpenAI Codex developed the proof, wrote and ran the verifier, and drafted the notes. Small moduli can be checked by direct order enumeration. Independent human review has not been recorded.

The code is under the [MIT license](LICENSE). The notes and PDF are under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
