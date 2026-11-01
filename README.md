# Varun Beverages: Financial Statement Analysis and Forecast

**How good are Varun Beverages' earnings, how well governed is the company, and what do the numbers say about returns to 2030?**

## The answer

The operating engine is strong and the balance sheet is now a fortress. EBITDA margin has climbed from 18.5% into the low twenties, operating cash flow converts a high share of EBITDA, and the company is net cash and rated AAA. The weak point is asset turnover, which has fallen to 0.91x because capacity was built ahead of demand. That holds return on net operating assets in the mid-teens until utilisation catches up.

## Recommendations

1. **Put the pre-funded capacity to work.** Lifting utilisation is the clearest lever on returns, pushing operating asset turnover back towards earlier levels.
2. **Adopt a light leverage policy.** A target near 1.0x net debt to EBITDA, well inside the AAA envelope, would recover several points of ROE.
3. **Tighten international credit management** as the African business scales, so working capital funds growth rather than the channel.
4. **Keep disclosing organic versus acquired growth,** since the investment case rests on organic growth once acquisitions lap.

## What is in this repository

| File | What it is |
|---|---|
| [Governance and reporting quality audit (PDF)](VBL_Governance_and_Reporting_Quality_Audit.pdf) | A seven-phase qualitative audit: reporting ecosystem, management tone versus operating reality, governance and agency risk, the statutory auditor, a forensic red-flag scan and risk disclosure quality |
| [Financial model and forecast (Excel)](VBL_Financial_Model_and_Forecast.xlsx) | CY2021 to CY2025 statements, common-size analysis, ratios, DuPont, RNOA reformulation, non-recurring items screen and a five-year forecast to CY2030 with sensitivity |
| [verify_figures.py](verify_figures.py) | Script that recomputes every quantitative claim in the report and flags any mismatch |

## Approach

- Reformulated the balance sheet into operating and financing items, so returns reflect the business rather than its capital structure.
- Screened for non-recurring and non-operating items and restated profit on an underlying basis before forecasting.
- Built the forecast from written, observed drivers, with a debt schedule, integrity checks and a two-way sensitivity table.
- Recomputed every figure in code before submission.

---

PGDM coursework (Financial Statement Analysis), Great Lakes Institute of Management, Chennai. All figures in ₹ crore, consolidated.
