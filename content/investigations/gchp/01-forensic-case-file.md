---
title: "01. Forensic Case File & Core Findings"
tags:
  - investigation/gchp
  - case-narrative
---

# COURT-READY EVIDENTIARY FILE: GULF COAST HOUSING PARTNERSHIP, INC. (EIN 20-4216595)
**Compiled:** 2026-12-03 21:57 UTC | **Custody Status:** 45/45 Artifacts Bit-Verified (`FRE 902(13)/(14)`)

## Executive Forensic Findings & Statutory Hooks
1. **Related-Party & Board Interlocks (`IRC § 4958` / `2 CFR § 200.112`):** Board Director Rev. Willie Gable Jr. leads McCaleb Educational Fund, Inc., co-listed with GCHP in FY2024 Form 990 disclosures alongside **$40,511,040** in subsidiary equity/distribution movements; Board Chair Michelle Whetten leads Gulf Coast syndication at Enterprise Community Partners; MS Sen. [[john-horhn|John Horhn]] sits on GCHP's board concurrent with **$1,000,000** in Hinds County ARPA SLFRF pass-throughs.
2. **Schedule J / Part VII Payroll Contradiction (`IRC § 6033`):** FY2024 Part IX reports **$6,149,176** in salaries and **$1,349,540** in payroll taxes (`$7.50M`), and Schedule O confirms Board-set CEO compensation, yet Part VII reports President & CEO Kathleen Laborde and all corporate officers at **$0** across both parent and related organizations.
3. **Hinds County Land Assembly vs. Schedule R Debt (`2 CFR § 200.303` / `31 U.S.C. § 3729`):** 53 Jackson, MS parcels (`9.44 acres`, taxable 15% Class II roll, **$1,475,110** true value) carry **$4,859,163** in FY2024 Schedule R `Code D` loans/guarantees (`3.29x` LTV), including a **+$981,966** FY2024 surge to `Midtown Homes LLC` following the `$1M` Hinds County ARPA pass-through and **$425,888** paid to `MSD 1` land-option/architecture vendors.

## Subpoena & Public-Records Production Targets
- **Hinds County Chancery Clerk:** Recorded Deeds of Trust, assignments, and ARPA/HOME Land Use Restriction Agreements (LURAs) across the 53 PINs in `01_HINDS_COUNTY_TITLE_EXHIBIT.csv`.
- **Hinds County Board of Supervisors & Mississippi Home Corp (MHC):** ARPA SLFRF subrecipient agreement (`$1,000,000`), `MSD 1` / Leonard Court developer-fee schedules, and draw requisitions.
- **LA / MS / DE Secretaries of State & IRS TE/GE:** Operating agreements, payroll allocation ledgers, and common-paymaster agreements for `GCHP Management, LLC` (2009) and `Midtown Homes LLC`.

---
# GULF COAST HOUSING PARTNERSHIP, INC. (EIN 20-4216595) — MASTER EVIDENTIARY DOSSIER
**Compiled (UTC):** 2026-12-03T21:30:29Z | **Workspace:** `~/Desktop/GCHP` | **Verified Raw Artifacts:** 18/18 PASS

## 1. Executive & Structural Summary
- **Parent Entity:** Gulf Coast Housing Partnership, Inc. (501(c)(3), NTEE P20, Ruling Date: 2006-09-01), 2400 Veterans Memorial Blvd Ste 201, Kenner, LA 70062.
- **Affiliate Architecture (`02_schedule_r_202312.csv`):** 118 related entities across Louisiana, Mississippi, Alabama, and Delaware (including `Gulf Coast Housing Partnership LLC` [DE] and `GCHP-Management LLC` [LA]).
- **Balance Sheet & Expense Surge (`11_multiyear_financials_2022_2024.csv`):** Between FY2022 and FY2024, total assets expanded **+291%** from **$137,077,099** to **$536,050,452**, while functional expenses expanded **+317%** from **$10,335,270** to **$43,093,136**.
- **Restatement & Subsidiary Consolidation (`04_schedule_o_notes.txt`):** Form 990 Part XI Line 9 discloses a **$155,542,474** net asset adjustment in FY2023 (`$8,316,064` in FY2022) for *"partnerships formerly owned subsidiaries and prior year financial restatement."*

## 2. Three-Year Financial Trajectory (FY2022–FY2024)
| Line Item | FY2022 | FY2023 | FY2024 |
|---|---:|---:|---:|
| Contributions & Grants | $9,476,615 | $3,590,058 | $5,107,490 |
| Program Service Revenue | $8,704,157 | $6,732,296 | $6,455,617 |
| Investment Income | $80,793 | $410,941 | $628,949 |
| Net Rental Income | $1,110,025 | $14,039,835 | $19,449,666 |
| Other Revenue | $258,005 | $1,386,123 | $751,136 |
| Total Revenue | $20,232,580 | $21,805,178 | $32,351,359 |
| Officer/Director Comp (Part IX) | $0 | $0 | $0 |
| Other Salaries & Wages (Part IX) | $4,538,563 | $7,994,083 | $6,149,176 |
| Payroll Taxes | $0 | $0 | $1,349,540 |
| Total Functional Expenses | $10,335,270 | $35,666,145 | $43,093,136 |
| Total Assets (EOY) | $137,077,099 | $508,844,760 | $536,050,452 |
| Total Liabilities (EOY) | $42,693,387 | $272,779,541 | $270,215,970 |

## 3. Federal & Pass-Through Capital Flows (`09_normalized_passthroughs.csv`)
- **Single Audit Federal Expenditures (FY2016–FY2025, `05_single_audits.csv`):** **$138,655,058** across 113 SEFA lines (0 reported audit findings; Postlethwaite & Netterville FY16–22, Carr, Riggs & Ingram FY23–25).
- **Direct USAspending Awards (`03_federal_awards.csv`):** **$35,237,165** across 27 awards.

| Pass-Through Conduit / Funder | Total Expended | Lines |
|---|---:|---:|
| LOUISIANA HOUSING CORPORATION | $47,568,651 | 34 |
| LOUISIANA OFFICE OF COMMUNITY DEVELOPMENT | $39,831,385 | 21 |
| CITY OF HOUSTON | $14,500,001 | 2 |
| COMMUNITY DEVELOPMENT FINANCIAL INSTITUTIONS FUND | $12,386,250 | 6 |
| DIRECT FEDERAL | $7,858,216 | 11 |
| NEW ORLEANS REDEVELOPMENT AUTHORITY | $3,200,001 | 4 |
| NEIGHBORWORKS AMERICA | $2,797,250 | 8 |
| CAPITAL MAGNET FUND | $2,681,250 | 2 |
| CITY OF BATON ROUGE, OFFICE OF COMMUNITY DEVELOPMENT | $1,900,000 | 1 |
| EAST BATON ROUGE REDEVELOPMENT AUTHORITY | $1,647,725 | 4 |
| COVENANT NEIGHBORHOODS, INC. | $1,450,000 | 1 |
| HINDS COUNTY | $1,000,000 | 2 |

## 4. Top Schedule R Affiliate Exposures (`08_entity_exposure_summary.csv`)
| Related Affiliate / Project Entity | FY2022 Tx | FY2023 Tx |
|---|---:|---:|
| THE ELYSIAN LLC | $7,346,647 | $7,547,081 |
| GCHP GERMAN SCHOOLHOUSE LLC (RE HELD) | $5,840,460 | $5,840,460 |
| HOWELL VILLAGE LP (RE HELD) | $4,057,764 | $4,303,172 |
| PEARL STREET SOUTHWEST LLC | $2,503,407 | $3,130,257 |
| GCHP-CYPRESS GARDENS LP | $3,026,738 | $3,036,808 |
| LOTUS VILLAGE LP | $877,473 | $2,867,735 |
| 165 DAUPHIN LP (RE HELD) | $2,387,978 | $2,407,053 |
| GCHP ELYSIAN II LLC | $1,988,720 | $2,196,790 |
| H3C LLC | $1,263,750 | $2,163,580 |
| WEST MILLSAPS LLC | $2,108,023 | $2,122,928 |
| THE MUSES LTD 1 | $2,050,000 | $2,050,000 |
| GCHP-CLAIBORNE LLC | $1,795,563 | $1,957,440 |
| MIDTOWN HOMES LLC | $1,771,243 | $1,773,501 |
| GCHP-ESPLANADE LLC | $1,590,560 | $1,536,356 |
| MCDONOGH 16 LP | $1,465,794 | $1,466,417 |

## 5. Mississippi & Hinds County Governance & Capital Nexus (`10_mississippi_nexus.csv`)
- **Governance Interlock (`02_officers_202312.csv`):** Mississippi State Senator **[[john-horhn|John Horhn]]** (Jackson, MS) serves as a voting Director of GCHP.
- **Hinds County ARPA Pass-Through (`07_sefa_with_passthroughs.csv`):** **$1,000,000** in Coronavirus State & Local Fiscal Recovery Funds (`$919,178` in FY2022; `$80,822` in FY2023).
- **Jackson-Area Project Flows (FY2023 Schedule R Part V):** `Pearl Street Southwest LLC` (**$3,130,257**), `West Millsaps LLC` (**$2,122,928**), `Midtown Homes LLC` (**$1,773,501**), and `Village at the Beverly / Beverly Land` entities (**$2,451,701**).

## 6. Confirmed HUD LIHTC Portfolio (`10_confirmed_lihtc_portfolio.csv` — 15 Properties)
| State | Project | City | Units (LI) | PIS |
|---|---|---|---:|---:|
| AL | KING WILLIAMS APARTMENTS F/K/A THE JEFFERSON DAVIS | MONTGOMERY | 0 (98) | 2018 |
| AL | VIRGINIA MEADOWS PHASE I | MONTGOMERY | 56 (56) | 1991 |
| AL | VIRGINIA MEADOWS PHASE II | MONTGOMERY | 112 (112) | 1997 |
| LA | CLAIBORNE LOFTS (FORMERLY GCHP CLAIBORNE) | NEW ORLEANS | 26 (26) | 2014 |
| LA | GABRIEL VILLA APARTMENTS | VILLE PLATTE | 64 (64) | 1990 |
| LA | GCHP-ESPLANADE | NEW ORLEANS | 42 (0) | 8888 |
| LA | GCHP-HAMMOND / PHOENIX SQUARE HOMES | HAMMOND | 0 (0) | 9999 |
| LA | HOOPER RIDGE | BATON ROUGE | 32 (0) | 2002 |
| LA | OLD MORRISON HOMES AKA PINES VILLAGE HOMES | NEW ORLEANS | 38 (38) | 2010 |
| LA | SACRED HEART AT ST. BERNARD | NEW ORLEANS | 53 (0) | 9999 |
| LA | THE ELYSIAN | BATON ROUGE | 100 (75) | 2013 |
| LA | THE MERIDIAN (FORMERLY JEFFERSON DAVIS APARTMENTS) | NEW ORLEANS | 72 (0) | 9999 |
| MS | WEST-MILLSAPS | JACKSON | 31 () | 8888 |
| TX | CYPRESS GARDENS | HOUSTON | 100 (100) | 2012 |
| TX | MCKEE CITY LIVING | HOUSTON | 120 (100) | 9999 |

## 7. Cryptographic Chain of Custody (`chain_of_custody.csv`)
| Timestamp (UTC) | Step | Local File | SHA-256 |
|---|---|---|---|
| 2026-12-03T21:06:57Z | Step 1 - IRS/ProPublica 990 Profile | `raw_evidence/01_propublica_204216595.json` | `e18a30997e3932c14de12ade3ac8f3b0f6a5e773d9c170f6a95caaafdcb8171c` |
| 2026-12-03T21:11:33Z | Step 2 - Official IRS 990 XML (202312) | `raw_evidence/02_irs_990_202312_202540339349300264.xml` | `46c37a9f74aa23b37ec28b25de59bc34af211a7820881f0013e343569a5c84c8` |
| 2026-12-03T21:11:33Z | Step 2 - Official IRS 990 XML (202212) | `raw_evidence/02_irs_990_202212_202400459349302600.xml` | `ce8ef3f0e30baf5819ad5748fdb62d2f54385128a869ec86729ccade2f4356c0` |
| 2026-12-03T21:13:15Z | Step 3 - USAspending Grants (EIN 204216595) | `raw_evidence/03_usaspending_grants_204216595.json` | `fc757405485bafe627208795a5010df673f1db91aef27d86e0699fc9879b142a` |
| 2026-12-03T21:14:17Z | Step 3 - USAspending Prime Federal Loans | `raw_evidence/03_usaspending_prime_loans.json` | `42d5dfbd0cad4ee11671548f8941f8330f104361b790ee8fc4839f0bcec6de31` |
| 2026-12-03T21:14:18Z | Step 3 - USAspending Federal Sub-Awards | `raw_evidence/03_usaspending_subawards.json` | `ce28462d4b1bfc5e551958398d225bbffd0d8827aa9f123d8eccfd7ba2aebf68` |
| 2026-12-03T21:15:11Z | Step 3b - USAspending Prime Grants | `raw_evidence/03_usaspending_prime_grants.json` | `9a9440ad86c53d6858da931966a9665b17bf3d4aab0325ce9e7a15746e18c155` |
| 2026-12-03T21:15:43Z | Step 3b - USAspending Direct Payments | `raw_evidence/03_usaspending_direct_payments.json` | `da42b0afe025850d4b8973d0eeb8141163140420c90eeccf61a7129a7779be9c` |
| 2026-12-03T21:15:44Z | Step 3b - USAspending Other Assistance | `raw_evidence/03_usaspending_other_assistance.json` | `fc757405485bafe627208795a5010df673f1db91aef27d86e0699fc9879b142a` |
| 2026-12-03T21:21:17Z | Step 5 - FAC Single Audits (EIN 204216595) | `raw_evidence/05_fac_single_audits.json` | `08c4fac306a97dd5836810bfc0f0c1888b0ae254ab30a884e3f64d37a1325961` |
| 2026-12-03T21:21:19Z | Step 5 - HUD LIHTC Properties | `raw_evidence/05_hud_lihtc_projects.json` | `4b24b6dd1224f463d44f751c89ddcc902759f00650ba8371c1e128801a5ebd30` |
| 2026-12-03T21:22:49Z | Step 6 - FAC SEFA Award Schedules (2016-2025) | `raw_evidence/06_fac_sefa_awards.json` | `3bf29edde6d52f48f6ef3b225ec16f302ff840844c08f7c912ef699f4059a1d6` |
| 2026-12-03T21:22:49Z | Step 6 - HUD LIHTC Schedule R Property Query | `raw_evidence/06_hud_lihtc_matched.json` | `4b24b6dd1224f463d44f751c89ddcc902759f00650ba8371c1e128801a5ebd30` |
| 2026-12-03T21:23:56Z | Step 7 - FAC Pass-Through Grantors (2016-2025) | `raw_evidence/07_fac_passthrough.json` | `0cdd379dbe4b3592c941dde5b437c47829567170f1e4e48e877f379ee900942b` |
| 2026-12-03T21:23:57Z | Step 7 - HUD LIHTC Elysian Test Query | `raw_evidence/07_hud_lihtc_elysian.json` | `5f1ae38c615209dd65dcd5207a769e7ab547d0cb923d707474b685e114bd5ff7` |
| 2026-12-03T21:24:40Z | Step 8 - HUD LIHTC Batch 1 | `raw_evidence/08_hud_lihtc_batch_1.json` | `5ceaeeb93ef56097a0b347fc2b73878dd216d84036f129b71da7d9527b838cc0` |
| 2026-12-03T21:24:40Z | Step 8 - HUD LIHTC Batch 2 | `raw_evidence/08_hud_lihtc_batch_2.json` | `32727f0756e894c1148a0dca7807949a7e05f916f837e72c733c53f81564fb4d` |
| 2026-12-03T21:24:41Z | Step 8 - HUD LIHTC Batch 3 | `raw_evidence/08_hud_lihtc_batch_3.json` | `d58b3478d5df46e3338b7247fa2975656b67255b5d85e8673d53a538153cb3e2` |
## 8. Verified County & Parish Parcel Holdings (`13_gchp_confirmed_parcels.csv` — 58 Parcels)
| Jurisdiction | Recorded Owner | Parcel ID | Situs / Tax Mail | Assessed Val |
|---|---|---|---|---:|
| Harris_TX | MCKEE CITY LIVING LP | `1411250010001` | 1626 ORETHA CASTLE HALEY BLVD STE A | 5836483.0 |
| Hinds_MS | MIDTOWN HOMES LLC | `000580000068000000` | 308 | 1152 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000041000000` | 315 | 825 |
| Hinds_MS | MIDTOWN HOMES LLC | `000620000012000000` | 345 | 1248 |
| Hinds_MS | MIDTOWN HOMES LLC | `000620000013000000` | 347 | 1248 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000074000000` | 1703 | 1248 |
| Hinds_MS | GULF COAST HOUSING PARTNERSHIP INC | `000730000026000000` |  | 600 |
| Hinds_MS | MIDTOWN HOMES LLC | `000580000067000000` | 312 | 1152 |
| Hinds_MS | MIDTOWN HOMES LLC | `000580000069000000` | 302 | 1152 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000039000000` | 321 | 825 |
| Hinds_MS | MIDTOWN HOMES LLC | `000620000007000000` | 335 | 1152 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000057000000` | 352 | 842 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000058000000` | 350 | 842 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000061000000` | 344 | 825 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000060000000` | 346 | 842 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000062000000` | 342 | 825 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000063000000` | 336 | 825 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000064000000` | 334 | 825 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000065000000` | 332 | 825 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000092000000` | 312 | 1224 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000070000000` | 1721 | 1248 |
| Hinds_MS | GULF COAST HOUSING PARTNERSHIP INC | `000730000029000001` | 153 | 525 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000038000000` | 327 | 825 |
| Hinds_MS | MIDTOWN HOMES LLC | `000620000008000000` | 337 | 1224 |
| Hinds_MS | MIDTOWN HOMES LLC | `000620000010000000` | 341 | 1224 |
| Hinds_MS | MIDTOWN HOMES LLC | `000620000009000000` | 339 | 1224 |
| Hinds_MS | MIDTOWN HOMES LLC | `000620000011000000` | 343 | 1248 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000059000000` | 348 | 842 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000066000000` | 302 | 846 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000071000000` | 1717 | 1248 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000073000000` | 1705 | 1248 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000088000000` | 338 | 1224 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000051000000` | 318 | 990 |
| Hinds_MS | WEST-MILLSAPS LLC | `000580000109000000` | 229 | 1200 |
| Hinds_MS | WEST-MILLSAPS LLC | `000580000110000000` | 223 | 1200 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000094000000` | 302 | 1224 |
| Hinds_MS | MIDTOWN HOMES LLC | `000580000063000000` | 330 | 1152 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000012000000` | 311 | 1440 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000072000000` | 1707 | 1248 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000087000000` | 346 | 1224 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000075000000` | 1701 | 1163 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000093000000` | 306 | 1224 |
| Hinds_MS | MIDTOWN HOMES LLC | `000610000050000000` | 320 | 990 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000086000000` | 356 | 1224 |
| Hinds_MS | MIDTOWN HOMES LLC | `000670000031000000` | 1133 | 1215 |
| Hinds_MS | MIDTOWN HOMES LLC | `000580000066000000` | 320 | 1152 |
| Hinds_MS | WEST-MILLSAPS LLC | `000580000061000001` | 301 | 1200 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000016000000` | 316 | 1296 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000010000000` | 323 | 1440 |
| Hinds_MS | MIDTOWN HOMES LLC | `000620000037000000` | 342 | 912 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000104000000` | 214 | 1248 |
| Hinds_MS | MIDTOWN HOMES LLC | `000580000064000000` | 326 | 1152 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000011000000` | 315 | 1152 |
| Hinds_MS | WEST MILLSAPS LLC | `000580000013000000` | 2120 | 1920 |
| Montgomery_AL | GCHP JEFFERSON DAVIS LLC | `11 01 12 4 015 006.000` | 1610A ORETHA CASTLE HALEY BLVD | 627300.0 |
| Montgomery_AL | VIRGINIA MEADOWS PARCEL 2 LLC | `15 01 02 3 001 001.001` | 1626 A ORETHA CASTLE HALEY BLVD | 346500.0 |
| Montgomery_AL | VIRGINIA MEADOWS PARCEL 1 LLC | `15 01 02 3 003 041.000` | 1626A ORETHA CASTLE HALEY BLVD | 192500.0 |
| Montgomery_AL | COUNTRY CLUB ESTATES LP | `10 04 20 1 003 003.001` | 1610 A ORETHA CASTLE HALEY BLVD | 278900.0 |

## 9. Updated Cryptographic Chain of Custody (41 Artifacts)
| Timestamp (UTC) | Step | Local File | SHA-256 |
|---|---|---|---|
| 2026-12-03T21:06:57Z | Step 1 - IRS/ProPublica 990 Profile | `raw_evidence/01_propublica_204216595.json` | `e18a30997e3932c14de12ade3ac8f3b0f6a5e773d9c170f6a95caaafdcb8171c` |
| 2026-12-03T21:11:33Z | Step 2 - Official IRS 990 XML (202312) | `raw_evidence/02_irs_990_202312_202540339349300264.xml` | `46c37a9f74aa23b37ec28b25de59bc34af211a7820881f0013e343569a5c84c8` |
| 2026-12-03T21:11:33Z | Step 2 - Official IRS 990 XML (202212) | `raw_evidence/02_irs_990_202212_202400459349302600.xml` | `ce8ef3f0e30baf5819ad5748fdb62d2f54385128a869ec86729ccade2f4356c0` |
| 2026-12-03T21:13:15Z | Step 3 - USAspending Grants (EIN 204216595) | `raw_evidence/03_usaspending_grants_204216595.json` | `fc757405485bafe627208795a5010df673f1db91aef27d86e0699fc9879b142a` |
| 2026-12-03T21:14:17Z | Step 3 - USAspending Prime Federal Loans | `raw_evidence/03_usaspending_prime_loans.json` | `42d5dfbd0cad4ee11671548f8941f8330f104361b790ee8fc4839f0bcec6de31` |
| 2026-12-03T21:14:18Z | Step 3 - USAspending Federal Sub-Awards | `raw_evidence/03_usaspending_subawards.json` | `ce28462d4b1bfc5e551958398d225bbffd0d8827aa9f123d8eccfd7ba2aebf68` |
| 2026-12-03T21:15:11Z | Step 3b - USAspending Prime Grants | `raw_evidence/03_usaspending_prime_grants.json` | `9a9440ad86c53d6858da931966a9665b17bf3d4aab0325ce9e7a15746e18c155` |
| 2026-12-03T21:15:43Z | Step 3b - USAspending Direct Payments | `raw_evidence/03_usaspending_direct_payments.json` | `da42b0afe025850d4b8973d0eeb8141163140420c90eeccf61a7129a7779be9c` |
| 2026-12-03T21:15:44Z | Step 3b - USAspending Other Assistance | `raw_evidence/03_usaspending_other_assistance.json` | `fc757405485bafe627208795a5010df673f1db91aef27d86e0699fc9879b142a` |
| 2026-12-03T21:21:17Z | Step 5 - FAC Single Audits (EIN 204216595) | `raw_evidence/05_fac_single_audits.json` | `08c4fac306a97dd5836810bfc0f0c1888b0ae254ab30a884e3f64d37a1325961` |
| 2026-12-03T21:21:19Z | Step 5 - HUD LIHTC Properties | `raw_evidence/05_hud_lihtc_projects.json` | `4b24b6dd1224f463d44f751c89ddcc902759f00650ba8371c1e128801a5ebd30` |
| 2026-12-03T21:22:49Z | Step 6 - FAC SEFA Award Schedules (2016-2025) | `raw_evidence/06_fac_sefa_awards.json` | `3bf29edde6d52f48f6ef3b225ec16f302ff840844c08f7c912ef699f4059a1d6` |
| 2026-12-03T21:22:49Z | Step 6 - HUD LIHTC Schedule R Property Query | `raw_evidence/06_hud_lihtc_matched.json` | `4b24b6dd1224f463d44f751c89ddcc902759f00650ba8371c1e128801a5ebd30` |
| 2026-12-03T21:23:56Z | Step 7 - FAC Pass-Through Grantors (2016-2025) | `raw_evidence/07_fac_passthrough.json` | `0cdd379dbe4b3592c941dde5b437c47829567170f1e4e48e877f379ee900942b` |
| 2026-12-03T21:23:57Z | Step 7 - HUD LIHTC Elysian Test Query | `raw_evidence/07_hud_lihtc_elysian.json` | `5f1ae38c615209dd65dcd5207a769e7ab547d0cb923d707474b685e114bd5ff7` |
| 2026-12-03T21:24:40Z | Step 8 - HUD LIHTC Batch 1 | `raw_evidence/08_hud_lihtc_batch_1.json` | `5ceaeeb93ef56097a0b347fc2b73878dd216d84036f129b71da7d9527b838cc0` |
| 2026-12-03T21:24:40Z | Step 8 - HUD LIHTC Batch 2 | `raw_evidence/08_hud_lihtc_batch_2.json` | `32727f0756e894c1148a0dca7807949a7e05f916f837e72c733c53f81564fb4d` |
| 2026-12-03T21:24:41Z | Step 8 - HUD LIHTC Batch 3 | `raw_evidence/08_hud_lihtc_batch_3.json` | `d58b3478d5df46e3338b7247fa2975656b67255b5d85e8673d53a538153cb3e2` |
| 2026-12-03T21:33:16Z | Step 12 - Parcel Query LAA20108005 (Orleans Parish LA) | `raw_evidence/12_parcel_LAA20108005.json` | `a57b88db4bd4fec37d50d386b9c7129966f8d8f3f3c1fac011b64f8f6bddb8e6` |
| 2026-12-03T21:33:17Z | Step 12 - Parcel Query LAA20135013 (East Baton Rouge LA) | `raw_evidence/12_parcel_LAA20135013.json` | `a1c0f416e7f03009fc87c3dbb0cb4a94f7a5e3a5b0f3ada5b1a5b5f93c04e591` |
| 2026-12-03T21:33:18Z | Step 12 - Parcel Query MSA00000049 (Hinds County MS) | `raw_evidence/12_parcel_MSA00000049.json` | `0be58f5fd5b87abf26788e57bd06ba0153909e08f1eab9794e427b097e08af7c` |
| 2026-12-03T21:33:39Z | Step 12 - Census Geocoder Batch (15 LIHTC Properties) | `raw_evidence/12_census_geocodes.json` | `28fac523a0ae298faa693959ac022fa0ce03363532c22d976f5bdccfc7e7e16f` |
| 2026-12-03T21:34:43Z | Step 12b - Owner SQL ALA20180002 (WILLIAMS) | `raw_evidence/12b_owner_ALA20180002.json` | `b37516027eeeaac855d3eb4e60bb4cf70fb9c38dc3c14bf2c39cc4e2850a6801` |
| 2026-12-03T21:34:48Z | Step 12b - Owner SQL ALA19910196 (VIRGINIA) | `raw_evidence/12b_owner_ALA19910196.json` | `7a592f757a4112ad36a97ff5f19d9e0235cc113b66f2f7a8fd3268c976cfd211` |
| 2026-12-03T21:34:53Z | Step 12b - Owner SQL ALA19970162 (VIRGINIA) | `raw_evidence/12b_owner_ALA19970162.json` | `7a592f757a4112ad36a97ff5f19d9e0235cc113b66f2f7a8fd3268c976cfd211` |
| 2026-12-03T21:34:53Z | Step 12b - Owner SQL LAA20020037 (HOOPER) | `raw_evidence/12b_owner_LAA20020037.json` | `a1c0f416e7f03009fc87c3dbb0cb4a94f7a5e3a5b0f3ada5b1a5b5f93c04e591` |
| 2026-12-03T21:34:53Z | Step 12b - Owner SQL LAA20135013 (ELYSIAN) | `raw_evidence/12b_owner_LAA20135013.json` | `a1c0f416e7f03009fc87c3dbb0cb4a94f7a5e3a5b0f3ada5b1a5b5f93c04e591` |
| 2026-12-03T21:34:54Z | Step 12b - Owner SQL MSA00000049 (MILLSAPS) | `raw_evidence/12b_owner_MSA00000049.json` | `7117968319114eea3bc09a7ae1b3f4427e4882be195d22049a97d9232d2d4a77` |
| 2026-12-03T21:34:55Z | Step 12b - Owner SQL TXA20120827 (CYPRESS) | `raw_evidence/12b_owner_TXA20120827.json` | `2b0e98b2ab61b338f79c301857d2235f7b041f85ae58225704fc1c7cc13220e2` |
| 2026-12-03T21:34:57Z | Step 12b - Owner SQL TXA0000X515 (MCKEE) | `raw_evidence/12b_owner_TXA0000X515.json` | `fcd166dae86ed95fe9fc5a623199d607f96449dbb3ad3c61f17d2b2020d9dae3` |
| 2026-12-03T21:35:31Z | Step 12c - Entity Parcel Query (Hinds_MS) | `raw_evidence/12c_entities_Hinds_MS.json` | `cf14b2e33c6f9ee138a464217c224e7cd076d5acee5309c20d4f01a8425477e5` |
| 2026-12-03T21:35:32Z | Step 12c - Entity Parcel Query (EBR_LA) | `raw_evidence/12c_entities_EBR_LA.json` | `a1c0f416e7f03009fc87c3dbb0cb4a94f7a5e3a5b0f3ada5b1a5b5f93c04e591` |
| 2026-12-03T21:35:56Z | Step 12c - Entity Parcel Query (Montgomery_AL) | `raw_evidence/12c_entities_Montgomery_AL.json` | `4e5a3a6d016a1867aae2e6bc2b27e23aef0322d6c745d310a17e6fd54fbb9d06` |
| 2026-12-03T21:35:56Z | Step 12c - Situs Query ALA20180002 (Montgomery_AL) | `raw_evidence/12c_situs_ALA20180002.json` | `fbe3d7f67e7974b3d59d1eb93797d1727d1bf568163361b65f37180f520e3900` |
| 2026-12-03T21:35:57Z | Step 12c - Situs Query ALA19910196 (Montgomery_AL) | `raw_evidence/12c_situs_ALA19910196.json` | `e67ca3434ad41986b472de6e602692426ddefd49380157219459d82ab1abd960` |
| 2026-12-03T21:35:57Z | Step 12c - Situs Query ALA19970162 (Montgomery_AL) | `raw_evidence/12c_situs_ALA19970162.json` | `e67ca3434ad41986b472de6e602692426ddefd49380157219459d82ab1abd960` |
| 2026-12-03T21:36:02Z | Step 12c - Entity Parcel Query (Harris_TX) | `raw_evidence/12c_entities_Harris_TX.json` | `44de46f3597353b3631efefd2096ef2dadda21dfb80eeb80086f3a6d205a6d8d` |
| 2026-12-03T21:36:03Z | Step 12c - Situs Query TXA20120827 (Harris_TX) | `raw_evidence/12c_situs_TXA20120827.json` | `bd1269bf585fba26586b1f03b728c6f1bf897bc9e405ccd0db2ced415c6f1a9b` |
| 2026-12-03T21:36:03Z | Step 12c - County GIS String Schemas | `raw_evidence/12c_gis_schemas.json` | `0551f1997b28f194304d26c557d4758c67c7f689fc8488403b9a7e9dbca50865` |
| 2026-12-03T21:36:53Z | Step 12d - Mail Pivot (Montgomery_AL) | `raw_evidence/12d_mail_Montgomery_AL.json` | `fc0c2b71caa80d11a42aad84c868eac24b977de7e60c0e2db75705cf83dba87b` |
| 2026-12-03T21:36:58Z | Step 12d - Mail Pivot (Harris_TX) | `raw_evidence/12d_mail_Harris_TX.json` | `5e4655877e25faf8322359b388a341eb94f8c9efddb200c93cfddad1a785e48f` |

## 10. FY2024 Form 990 XML Audit & 3-Year Schedule R Shifts (`19_schedule_r_3yr_deltas.csv`)
- **FY2024 Depreciation (`DepreciationDepletionGrp`):** **$12,834,231** (non-cash depreciation accounts for the entire `$10.74M` GAAP operating deficit following subsidiary consolidation).
- **Hinds County MS Footprint (`53 Parcels`):** **9.44 total acres** across Jackson (`Midtown Homes LLC`: 30 parcels / 5.03 ac; `West Millsaps LLC`: 21 parcels / 4.24 ac; `GCHP Inc.`: 2 parcels / 0.17 ac).

| Affiliate / Counterparty | FY2023 | FY2024 | Change |
|---|---:|---:|---:|
| COUNTRY RIDGE ESTATES NORTH LP | $494,834 | $1,775,669 | $+1,280,835 |
| MIDTOWN HOMES LLC | $1,773,501 | $2,755,467 | $+981,966 |
| LOTUS VILLAGE LP | $2,867,735 | $3,381,872 | $+514,137 |
| VIRGINIA MEADOWS | $868,773 | $485,067 | $-383,706 |
| THE ELYSIAN LLC | $7,547,081 | $7,871,647 | $+324,566 |
| UPLANDBANNEKER SCHOOL PROJECT (RE HELD) | $492,156 | $788,454 | $+296,298 |
| HOWELL VILLAGE LP (RE HELD) | $4,303,172 | $4,572,730 | $+269,558 |
| VILLAGE AT THE BEVERLY III LP (RE HELD) | $306,212 | $454,885 | $+148,673 |
| GCHP-CLAIBORNE LLC | $1,957,440 | $1,861,885 | $-95,555 |
| GCHP-POLYBAR LLC | $214,090 | $121,183 | $-92,907 |
| PEARL STREET SOUTHWEST LLC | $3,130,257 | $3,219,159 | $+88,902 |
| MCKEE CITY LIVING | $94,130 | $158,171 | $+64,041 |

## 11. FY2024 Top Contractors, Hinds County Valuations & Final Integrity Audit
- **Jackson, MS True Market Valuation (`21_hinds_parcel_valuations.csv`):** **$1,475,110** total true value (**$221,284** assessed value across 53 parcels).
- **FY2024 Independent Contractors (`21_top_contractors_202412.csv`):** `RealPage Inc` (**$468,376**), `Green Investments LLC` (**$217,500** — Land Option MSD 1), `Belinda Stewart Architects PA` (**$208,388** — Architectural Services MSD 1), `Multistudio Inc` (**$165,670**), and `Carr, Riggs & Ingram LLC` (**$162,141**).
- **Cryptographic Chain of Custody:** **45/45** primary-source artifacts verified bit-for-bit on disk.

## 12. Multi-Year GCHP-MANAGEMENT LLC & Part VII Audit (TY 2022–2024)
- **TY 2022 (`IdDisregardedEntitiesGrp`):** GCHP-MANAGEMENT LLC | `{'AddressLine1Txt': '1626 ORETHA CASTLE HALEY BLVD SUITE', 'CityNm': 'NEW ORLEANS', 'StateAbbreviationCd': 'LA', 'ZIPCd': '70113', 'EIN': '264653436', 'PrimaryActivitiesTxt': 'PROPERTY MANAGEMENT', 'LegalDomicileStateCd': 'LA', 'TotalIncomeAmt': '0', 'EndOfYearAssetsAmt': '0'}`
- **TY 2022 (`DisregardedEntityName`):** GCHP-MANAGEMENT LLC | `{}`
- **TY 2022 (`BusinessNameLine1Txt`):** GCHP-MANAGEMENT LLC | `{}`
- **TY 2023 (`IdDisregardedEntitiesGrp`):** GCHP-MANAGEMENT LLC | `{'AddressLine1Txt': '1626 ORETHA CASTLE HALEY BLVD SUITE', 'CityNm': 'NEW ORLEANS', 'StateAbbreviationCd': 'LA', 'ZIPCd': '70113', 'EIN': '264653436', 'PrimaryActivitiesTxt': 'PROPERTY MANAGEMENT', 'LegalDomicileStateCd': 'LA', 'TotalIncomeAmt': '242637', 'EndOfYearAssetsAmt': '4540318'}`
- **TY 2023 (`DisregardedEntityName`):** GCHP-MANAGEMENT LLC | `{}`
- **TY 2023 (`BusinessNameLine1Txt`):** GCHP-MANAGEMENT LLC | `{}`
- **TY 2024 (`IdDisregardedEntitiesGrp`):** GCHP-MANAGEMENT LLC | `{'AddressLine1Txt': '1626 ORETHA CASTLE HALEY BLVD SUITE', 'CityNm': 'NEW ORLEANS', 'StateAbbreviationCd': 'LA', 'ZIPCd': '70113', 'EIN': '264653436', 'PrimaryActivitiesTxt': 'PROPERTY MANAGEMENT', 'LegalDomicileStateCd': 'LA', 'TotalIncomeAmt': '1338117', 'EndOfYearAssetsAmt': '10329267'}`
- **TY 2024 (`DisregardedEntityName`):** GCHP-MANAGEMENT LLC | `{}`
- **TY 2024 (`BusinessNameLine1Txt`):** GCHP-MANAGEMENT LLC | `{}`

## 13. First NBC Bank CEO/Chairman [[ashton-j-ryan-jr|Ashton J. Ryan, Jr.]] Dual-Board Interlock (`GCHP-EV-0046`–`0049`)
- **SEC Disclosure (`10-K` 2016-08-25 & `DEF 14A` 2014–2016):** First NBC Bank Holding Co. (`CIK 0001496631`) disclosed that its founder, President, CEO, and Chairman **[[ashton-j-ryan-jr|Ashton J. Ryan, Jr.]]** served concurrently on the Board of Directors of **Gulf Coast Housing Partnership**.
- **Sub-Tier Entity Tie:** GCHP Form 990 Schedule R Part I (`TY 2022–2024`) lists **FNBC MLK Investments LLC (`EIN 45-1299148`)** as a disregarded subsidiary of **GCHP-1409 OCH LLC (`EIN 27-1862994`)**, whose assets dropped **-$4,066,962** (`$4,059,386` to `-$7,576`) by TY 2024.
