# Digital Battery Passport readiness

How well can an organisation identify a battery, describe its data and control who can use it? This Python model scores those three capabilities separately so that a weak area stays visible in the result.

[Scoring rules](maturity_scoring.py) · [Example passport](dbp_reference_schema.json) · [Tests](tests/test_maturity.py) · [Automated checks](https://github.com/auwalmusa/dbp-maturity-framework/actions/workflows/verify.yml)

## Run the example

Use Python 3.12 and Git. The example needs only the standard library.

```shell
git clone https://github.com/auwalmusa/dbp-maturity-framework.git
cd dbp-maturity-framework
python maturity_scoring.py
python -m unittest discover -s tests -v
```

The example scores **2.0 out of 4**. Each dimension takes the highest enabled level, or zero if none is enabled. The overall score is the mean of the three levels, rounded to two decimal places.

| Dimension | Highest capability enabled in the example | Score |
| --- | --- | ---: |
| Technical | Standard identifiers | 2 |
| Semantic | Industry standard schemas | 2 |
| Governance | Bilateral data agreements | 2 |

## Try a different profile

Run this from the project directory to explore a case where technical infrastructure is ahead of data governance.

```python
from maturity_scoring import calculate_maturity_score

score, levels = calculate_maturity_score({
    "use_edc_connectors": True,
    "industry_standard_schemas": True,
    "internal_iam": True,
})
print(score, levels)
```

This profile also scores **2.0**, with levels **3, 2 and 1**. A reviewer looking only at the mean would miss the governance gap.

## What the score covers

The inputs are self-reported capabilities. The script does not inspect an organisation’s infrastructure or determine legal compliance. The [JSON-LD example](dbp_reference_schema.json) illustrates fields such as battery identity, state of health and cycle count. It is a separate sample record and does not feed the score.

## Verification and releases

The tests cover level selection, missing flags, precedence, rounding and the example record. Record the commit and the input flags when comparing assessments. Before tagging a release, run the suite and document changes to the scoring rules or sample fields.

## Research context

This repository supports the draft *Mind the Specification Gap: A Data Architecture Maturity Framework for Digital Battery Passport Implementation Under EU Regulation 2023/1542* by Auwal Musa, [Batteric Ltd](https://batteric.com).

To propose changes to the scoring criteria or terminology, open an issue with an example input and the expected result. Contact [auwal@batteric.com](mailto:auwal@batteric.com).
