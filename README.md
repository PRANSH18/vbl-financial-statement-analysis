# Varun Beverages: Financial Statement Analysis and Forecast

**VBL grew revenue about 25% a year from CY2021 to CY2025, yet its return on equity fell from 34.7% to 16.8% in two years. Is the business getting weaker, and what is it really earning?**

## The answer

The project answers three questions in order.

1. **Can the numbers be trusted?** Yes, with one adjustment. Governance and audit are clean, but ₹228 crore of CY2025's ₹352 crore other income was a one-off foreign exchange gain.
2. **How is it performing, and why?** About two-thirds of the ROE fall came from the leverage effect disappearing after a ₹7,512 crore share issue repaid most of the debt. About one-third came from return on net operating assets falling from 21.6% to 15.8%, as new plants and an acquisition arrived before the sales to fill them. Margins did not fall.
3. **What are the real earnings, and where are they going?** Underlying profit grew about 10% in CY2025, not the 16% reported. A driver-based forecast takes profit to about ₹5,250 crore by CY2030, about 11.6% a year.

| ₹ crore | CY2021 | CY2023 | CY2025 |
|---|---|---|---|
| Revenue | 8,958 | 16,321 | 22,226 |
| EBITDA margin | 18.5% | 22.1% | 22.7% |
| ROE | 18.4% | 34.7% | 16.8% |
| RNOA | 12.0% | 21.6% | 15.8% |
| Net debt | 3,050 | 4,950 | 335 |
| Cash left after capex | 397 | -873 | 770 |

## What is in this repository

| File | What it is |
|---|---|
| [Project report (PDF)](VBL_FSA_Project_Report.pdf) | Three-page summary of the question, each activity, the findings and what I would do differently |
| [Governance and reporting quality audit (PDF)](VBL_Governance_and_Reporting_Quality_Audit.pdf) | Qualitative audit of reporting, governance, the auditor, forensic red flags and risk disclosure |
| [Workbook (Excel)](VBL_FSA_Workbook.xlsx) | CY2021 to CY2025 statements, ratios, DuPont, RNOA reformulation, cash flow quality, organic versus acquired growth, non-recurring items and a five-year forecast to CY2030, plus a valuation extension |
| [verify_figures.py](verify_figures.py) | Script written for the original course submission that recomputes its figures and flags any mismatch |

## Approach

- Rechecked every figure against the five annual reports.
- Reformulated the balance sheet into operating and financing items, so returns reflect the business rather than its capital structure.
- Separated organic from acquired growth and stripped one-off items before forecasting.
- After the course, added a DCF, reverse DCF and peer multiples, treated as what the price assumes rather than a firm call.

---

PGDM coursework (Financial Statement Analysis), Great Lakes Institute of Management, Chennai, 2026. All figures in ₹ crore, consolidated.
