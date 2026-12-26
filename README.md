# Ancient algorithms, implemented

[![CI](https://github.com/prasadus92/ancient-algorithms/actions/workflows/ci.yml/badge.svg)](https://github.com/prasadus92/ancient-algorithms/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Python implementations of algorithms from dated historical sources. Where the source or its oldest commentary has worked examples, the tests run them. The write-ups, with the source text, translation and derivation, are at [prasad.tech/ancient-algorithms](https://prasad.tech/ancient-algorithms/).

| Module | Algorithm | Source |
|---|---|---|
| `kuttaka.py` | The kuttaka ("pulverizer") for `a*x + c = b*y` and the remainder problem, with the extended Euclidean algorithm and modular inverse for comparison | Aryabhata, *Aryabhatiya*, Ganitapada 32 and 33 (c. 499 CE), read with Bhaskara I's commentary (629 CE) |
| `madhava.py` | The series for pi with Madhava's 3 end corrections, the sqrt(12) series, and Machin's formula for comparison | 16th-century Kerala texts that credit Madhava of Sangamagrama (c. 1340 to 1425) |
| `chakravala.py` | The chakravala (cyclic) method for Pell's equation `x^2 - N*y^2 = 1`, with Brahmagupta's composition (bhavana) and the choice of multiplier; continued fractions for comparison | Bhaskara II, *Bijaganita* (1150), Colebrooke's 1817 translation |
| `katapayadi.py` | The katapayadi letter-to-digit code: encoding and decoding, with digits read right to left | Sankaravarman, *Sadratnamala* (1819), chapter 3, verse 3, edited by K. V. Sarma (2001) |
| `pingala.py` | Listing every heavy and light syllable pattern (prastara), the uddista and nasta procedures that map a pattern to its row number and back, the counts, and the meru triangle | Pingala, *Chandahshastra* 8.20 to 8.34 (date debated), read with Halayudha's commentary (c. 10th century) |
| `panini.py` | Vowel sandhi from the *Ashtadhyayi* as an ordered rewrite system: pratyahara expansion from the Shiva Sutras, exceptions that block their general rules, and 1.4.2 for what remains | Panini, *Ashtadhyayi* 6.1 (date debated), GRETIL e-texts |
| `babylonian_sqrt.py` | Base-60 arithmetic, the square root of 2 on YBC 7289, and the averaging iteration | YBC 7289, Old Babylonian (c. 1900 to 1600 BCE); Heron of Alexandria, *Metrica* (1st century CE) |
| `plimpton322.py` | Plimpton 322 rebuilt from reciprocal pairs of regular numbers, with the tablet's 7 scribal errors found by comparison; Euclid's formula for Pythagorean triples for comparison | Plimpton 322, Old Babylonian, Larsa (c. 1822 to 1762 BCE, Robson's dating) |
| `sunzi.py` | The remainder problem and its recipe with the multipliers 70, 21 and 15, generalized to any pairwise coprime divisors | *Sunzi Suanjing* (c. 3rd to 5th century CE), the remainder problem in the third juan |
| `dayan.py` | Qin Jiushao's dayan method: reducing the divisors to definite numbers, and the qiuyi procedure for each multiplier | Qin Jiushao, *Shushu jiuzhang* (preface 1247), chapter 1 |
| `place_value.py` | Shared helpers for writing whole numbers in any base, most significant digit first, used by the Maya, algorism and Plimpton 322 modules | General |
| `precision.py` | Decimal accuracy of an approximation (the largest k with the error below 10^-k), shared by the Madhava and Heron modules | General |
| `maya.py` | Maya numerals in base 20, the Long Count, the 260-day and 365-day counts, the Calendar Round, and conversion to Julian Day Numbers and calendar dates under the GMT correlation | Monument inscriptions and the Dresden Codex, read through Morley (1915); correlation constants from Martin and Skidmore (2012) |
| `completing_square.py` | Al-Khwarizmi's 6 types of equation and his geometric completion of the square, against the quadratic formula | Al-Khwarizmi, *al-Kitab al-mukhtasar fi hisab al-jabr wa'l-muqabala* (c. 820 CE), Rosen's 1831 translation |
| `algorism.py` | Arithmetic with Indian numerals as the Latin "Dixit Algorizmi" teaches it: adding, taking away, doubling, halving, multiplying and dividing | Al-Khwarizmi's arithmetic (c. 825 CE), known from a 12th-century Latin reworking, Boncompagni's 1857 edition |
| `euclid.py` | Euclid's algorithm by repeated subtraction as *Elements* VII.1 and VII.2 state it, and in division form, with step counts and Lamé's bound | Euclid, *Elements* Book VII (c. 300 BCE), Heath's 1908 translation |
| `sieve.py` | The sieve as Nicomachus describes it, the standard sieve, a segmented sieve and a wheel, against trial division | Nicomachus of Gerasa, *Introduction to Arithmetic* I.13 (c. 100 CE), D'Ooge's 1926 translation |
| `heron.py` | Heron's square-root rule and his worked example for the square root of 720, with the error exponent doubling each step | Heron of Alexandria, *Metrica* I.8 (c. 1st century CE), Schöne's edition |

## Run it

Python 3.11 or newer. With [uv](https://docs.astral.sh/uv/):

```bash
uv sync --locked --group dev
uv run pytest
uv run python benchmarks/kuttaka_vs_euclid.py
uv run python benchmarks/madhava_convergence.py
uv run python benchmarks/qiuyi_vs_euclid.py
uv run python benchmarks/euclid_steps.py
uv run python benchmarks/sieve_compare.py
uv run python benchmarks/chakravala_vs_continued_fraction.py
```

With pip: `pip install -e . pytest hypothesis matplotlib`, then `pytest`.

```python
>>> from ancient_algorithms.kuttaka import two_remainders, mod_inverse_kuttaka
>>> two_remainders(5, 12, 7, 31)   # leaves 5 with 12 and 7 with 31
317
>>> mod_inverse_kuttaka(17, 3120)  # the RSA textbook private exponent
2753
```

## Charts

`charts/render.py` draws the convergence and step-count charts used in the write-ups from the package's own results, as SVG and PNG in light and dark, each in a wide layout and a narrow one for phones. The rendered files are in `charts/out/`. The `dev` group installs matplotlib for it.

```bash
uv run python charts/render.py
```

## What the tests check

- **The sources' own examples.** From Bhaskara I's commentary on Ganitapada 32 and 33: his 4 examples of the remainder problem (16, 317, 85 and 301), his 2 examples without remainders (9 and 17), and 1 of his astronomical examples (number 22, 199,066 days). Also the example Clark (1930) works from Parameshvara's commentary (1001). The columns for 3 of these are checked step by step against the commentary.
- **Properties on random inputs**, with Hypothesis. The kuttaka's answer satisfies its equation and is the smallest one, stopping the divisions early gives the same answer, and the results match the incremental Chinese remainder construction and Python's `pow(a, -1, m)`.
- **Sunzi and Qin Jiushao.** Sunzi's answer 23 for all 105 remainder triples, and every number in Qin's rice, dike and couriers problems. The divination problem matches up to the adjustment step the code leaves out.
- **Pingala and Panini.** Halayudha's worked examples for the pattern procedures, and sandhi examples from the Laghusiddhantakaumudi run through the rewrite rules, including the exception 6.1.89 over 6.1.94 (*upa* + *eti* gives *upaiti*).
- **Calendars and al-Khwarizmi.** Documented Long Count and Calendar Round dates, al-Khwarizmi's worked equations, and algorism operations that match Python integers.
- **Plimpton 322.** Rebuilding the 15 rows from reciprocal pairs reproduces the tablet's numbers and finds all 7 errors Robson (2001) lists.
- **Euclid, the sieve and Heron.** Euclid's VII.1 and VII.2 by subtraction against `math.gcd`, Lamé's bound on division steps, the sieves against trial division, and Heron's 26 5/6 for the square root of 720.
- **Chakravala and katapayadi.** Bhaskara II's examples N = 61 and N = 67 rerun exactly as Colebrooke prints them, and the katapayadi decoder reads Sarma's attested examples.
- **Convergence rates.** Each of Madhava's corrections cuts the error by the expected power of n (n^-3, n^-5, n^-7).
- **The tablet.** 30 times 1;24,51,10 is 42;25,35, 1;24,51,10 is the square root of 2 truncated to 3 base-60 places, and 0;42,25,35 is 1/sqrt(2) truncated the same way.

## How readings are chosen

Old texts are terse, and translators disagree. Each module's docstring says which reading or attribution it follows. Where a source does not say how a value was computed, as on YBC 7289, the code says so and does not claim a method.

## Contributing

Corrections to translations and readings are welcome, with the edition and page that support them. [AGENTS.md](AGENTS.md) has the setup, checks and rules for adding an algorithm.

## Citing

The repo has a `CITATION.cff`, which GitHub shows as "Cite this repository". A Zenodo DOI will be added with the first tagged release.

## License

The code is under the [MIT License](LICENSE). The prose in this repo (this README, the docstrings' explanations and translations) is under [CC BY 4.0](LICENSE-PROSE.md). You can reuse both, with credit.

Copyright Prasad Subrahmanya ([prasad.tech](https://prasad.tech)).
