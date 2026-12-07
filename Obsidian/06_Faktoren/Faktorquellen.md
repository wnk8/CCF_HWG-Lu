---
typ: "index"
tags:
  - "typ/index"
  - "typ/quelle"
---
# Faktorquellen

> [!note] Abbild von [[Arbeit/03_Modell/Quellen/03_Faktorregister_v7_2026-12-07.xlsx]], erzeugt am 07.12.2026.
> Maßgeblich ist das Quelldokument (G5). Änderungen dort vornehmen und den Vault neu erzeugen.

## Literaturquellen

- [[Q-01]] Umweltbundesamt (2026): Entwicklung der spezifischen Treibhausgas-Emissionen des deutschen Strommix in den Jahren 1990 bis 2025. Climate Cha
- [[Q-02]] Umweltbundesamt (2025): Entwicklung der spezifischen Treibhausgas-Emissionen des deutschen Strommix in den Jahren 1990 bis 2024. Climate Cha
- [[Q-03]] Umweltbundesamt (2025): CO2-Emissionen pro Kilowattstunde Strom 2024. Themenseite, 09.04.2025.
- [[Q-04]] Association of Issuing Bodies (2025): European Residual Mixes 2024, Version 1.1, 11.08.2025.
- [[Q-05]] DESNZ, Defra (2024): Greenhouse gas reporting: conversion factors 2024, Flat File v1.1, 30.10.2024.
- [[Q-06]] Juhrich, K. (2022): CO2-Emissionsfaktoren für fossile Brennstoffe. Umweltbundesamt, Climate Change 28/2022.
- [[Q-07]] Gebäudeenergiegesetz (GEG) vom 08.08.2020, Anlage 9, in der 2024 geltenden Fassung.
- [[Q-08]] KfW (2024): Infoblatt CO2-Faktoren, KfW-Energieeffizienzprogramm Produktionsanlagen/-prozesse (292), Stand 24.10.2024.
- [[Q-09]] Umweltbundesamt (2025): Vergleich der durchschnittlichen Emissionen einzelner Verkehrsmittel im Personenverkehr in Deutschland 2024, TREMOD 
- [[Q-10]] IPCC (2021): AR6 WG I, Chapter 7 Supplementary Material, Table 7.SM.7.
- [[Q-11]] GHG Protocol (2024): IPCC Global Warming Potential Values, Version 2.0, 07.08.2024.
- [[Q-12]] GHG Protocol (2015): Scope 2 Guidance.
- [[Q-13]] Stadler, K., Wood, R. et al. (2026): EXIOBASE 3, Version 3.10.1. Zenodo.
- [[Q-14]] Europäische Zentralbank: Euro-Referenzkurse USD, Zeitreihe.
- [[Q-15]] Statistisches Bundesamt: Verbraucherpreisindex für Deutschland, Jahresdurchschnitte.
- [[Q-16]] Deutscher Wetterdienst: Monatsgradtage nach VDI 3807, Station Mannheim (05906), 2024. Open Data.

## Soll-Ist der Ablage

| Nr. | Soll | Datei | Status |
|---|---|---|---|
| X1 | GHG Protocol Corporate Standard, Revised Edition | [[Arbeit/03_Modell/ghg-protocol-revised.pdf\|ghg-protocol-revised.pdf]] | vorhanden |
| X2 | GHG Protocol Scope 2 Guidance | [[Arbeit/03_Modell/Scope 2 Guidance.pdf\|Scope 2 Guidance.pdf]] | vorhanden |
| X3 | GHG Protocol Scope 3 Standard | [[Arbeit/03_Modell/Corporate-Value-Chain-Accounting-Reporing-Standard_041613_2.pdf\|Corporate-Value-Chain-Accounting-Reporing-Standard_041613_2.pdf]] | vorhanden |
| X4 | Technical Guidance for Calculating Scope 3 Emissions | [[Arbeit/03_Modell/Scope3_Calculation_Guidance_0[1].pdf\|Scope3_Calculation_Guidance_0[1].pdf]] | vorhanden |
| X5 | IPCC AR6 WG I, Kap. 7 und Tab. 7.SM.7 | IPCC_AR6_WGI_Chapter07.pdf; IPCC_AR6_WGI_FGD_Chapter07_SM.pdf | vorhanden, Werte bestätigt |
| X6 | ISO 14064-1:2018 |  | entfällt |
| F1 | UBA Climate Change 16/2026 Strommix | [[Arbeit/03_Modell/16_2026_CC.pdf\|16_2026_CC.pdf]] | vorhanden, Werte bestätigt |
| F2 | AIB European Residual Mixes 2024 v1.1 | [[Arbeit/03_Modell/2024_Final _Residual mix calculation results_11082025.pdf\|2024_Final _Residual mix calculation results_11082025.pdf]] | vorhanden, Werte bestätigt |
| F3 | Stromkennzeichnung Lieferanten 2024 |  | entfällt |
| F4 | Proxy GEG Anlage 9 | [[Arbeit/03_Modell/Screenshot 2026-12-07 at 14.20.12.png\|Screenshot 2026-12-07 at 14.20.12.png]] | vorhanden, Werte bestätigt |
| F5 | UBA Climate Change 28/2022 | [[Arbeit/03_Modell/28_2022_cc.pdf\|28_2022_cc.pdf]] | vorhanden, Wert präzisiert |
| F6 | DESNZ GHG Conversion Factors 2024 und Methodology Paper | ghg-conversion-factors-2024-FlatFormat_v1_1.xlsx; 2024-greenhouse-gas-conversion-factors-methodology.pdf | vorhanden, Werte bestätigt |
| F7 | UBA TREMOD Vergleich Verkehrsmittel 2024, Personen- und Güterverkehr | vtv_2024_pv_tab_pdf.pdf; vtv_2024_gv_tab_pdf_0.pdf | vorhanden, Werte bestätigt |
| F8 | EEIO-Faktoren | SupplyChainGHGEmissionFactors_v1.3.0_NAICS_CO2e_USD2022.csv; ..._byGHG_USD2022.csv | vorhanden (EPA statt EXIOBASE) |
| F9 | Wechselkurs, Preisindizes |  | Werte erfasst |
| F10 | Hersteller-PCF |  | offen |
| F11 | DWD Monatsgradtage 2024 |  | optional |

## Hilfsgrößen

| ID | Größe | Einheit | Quelle |
|---|---|---|---|
| H-001 | Wechselkurs USD je EUR, Jahresdurchschnitt 2024 | USD/EUR | EZB-Referenzkurse, arithmetisches Mittel aus 256 Tageskursen 02.01. bis 31.12.2024 (eigene Berechnung aus usd.xml) |
| H-002 | Verbraucherpreisindex DE 2024 | Index 2020=100 | Destatis, VPI Jahresdurchschnitt |
| H-003 | VPI DE 2022 | Index 2020=100 | Destatis |
| H-005 | US-Verbraucherpreisindex CPI-U 2022 | Index 1982-84=100 | FRED, Serie CPIAUCSL, Jahresdurchschnitt (Quelle BLS); lokal CPIAUCSL.csv |
| H-006 | US-Verbraucherpreisindex CPI-U 2024 | Index 1982-84=100 | FRED, Serie CPIAUCSL, Jahresdurchschnitt (Quelle BLS); lokal CPIAUCSL.csv |
| H-004 | Verhältnis Brennwert zu Heizwert Erdgas | Hs/Hi | Konvention DIN V 18599 / GEG (zu verifizieren) |
| Monatsgradtage VDI 3807 (20/15), DWD-Station Mannheim 05906, 2024 |  |  |  |
| Monat | Gradtage 2024 |  |  |
| 2024-01 | 543.7 |  |  |
| 2024-02 | 328.4 |  |  |
| 2024-03 | 328.2 |  |  |
| 2024-04 | 237.3 |  |  |
| 2024-05 | 54.7 |  |  |
| 2024-06 | 11.8 |  |  |
| 2024-07 | 0 |  |  |
| 2024-08 | 0 |  |  |
| 2024-09 | 77.3 |  |  |
| 2024-10 | 218.2 |  |  |
| 2024-11 | 396.2 |  |  |
| 2024-12 | 508.3 |  |  |
| Summe | 2704.1 |  |  |
| Monatsanteil s_m = Gradtage Monat / Jahressumme (für AP 4, nur bei fehlenden Wärmemonaten). |  |  |  |
| Quelle: https://opendata.dwd.de/climate_environment/CDC/derived_germany/techn/monthly/heating_degreedays/hdd_3807/recent/gradtage_2024MM.csv, Abruf 07.12.2026 |  |  |  |

## Dateien in 03_Modell

- [[Arbeit/03_Modell/03_CCF_Rechenmodell_v3_2026-12-07.xlsx|03_CCF_Rechenmodell_v3_2026-12-07.xlsx]]
- [[Arbeit/03_Modell/03_Pruefprotokoll_Rechenmodell_v1_2026-12-07.docx|03_Pruefprotokoll_Rechenmodell_v1_2026-12-07.docx]]
- [[Arbeit/03_Modell/16_2026_CC.pdf|16_2026_CC.pdf]]
- [[Arbeit/03_Modell/2024-greenhouse-gas-conversion-factors-methodology-2.pdf|2024-greenhouse-gas-conversion-factors-methodology-2.pdf]]
- [[Arbeit/03_Modell/2024-greenhouse-gas-conversion-factors-methodology.pdf|2024-greenhouse-gas-conversion-factors-methodology.pdf]]
- [[Arbeit/03_Modell/2024_Final _Residual mix calculation results_11082025.pdf|2024_Final _Residual mix calculation results_11082025.pdf]]
- [[Arbeit/03_Modell/28_2022_cc.pdf|28_2022_cc.pdf]]
- [[Arbeit/03_Modell/CPIAUCSL.csv|CPIAUCSL.csv]]
- [[Arbeit/03_Modell/Corporate-Value-Chain-Accounting-Reporing-Standard_041613_2.pdf|Corporate-Value-Chain-Accounting-Reporing-Standard_041613_2.pdf]]
- [[Arbeit/03_Modell/Datenerfassung CCF1.xlsx|Datenerfassung CCF1.xlsx]]
- [[Arbeit/03_Modell/IPCC_AR6_WGI_Chapter07.pdf|IPCC_AR6_WGI_Chapter07.pdf]]
- [[Arbeit/03_Modell/IPCC_AR6_WGI_FGD_Chapter07_SM.pdf|IPCC_AR6_WGI_FGD_Chapter07_SM.pdf]]
- [[Arbeit/03_Modell/Quellen/00_Externe_Daten_v1_2026-12-07.docx|Quellen/00_Externe_Daten_v1_2026-12-07.docx]]
- [[Arbeit/03_Modell/Quellen/03_Faktorregister_v7_2026-12-07.xlsx|Quellen/03_Faktorregister_v7_2026-12-07.xlsx]]
- [[Arbeit/03_Modell/Scope 2 Guidance.pdf|Scope 2 Guidance.pdf]]
- [[Arbeit/03_Modell/Scope3_Calculation_Guidance_0[1].pdf|Scope3_Calculation_Guidance_0[1].pdf]]
- [[Arbeit/03_Modell/Screenshot 2026-12-07 at 14.20.12.png|Screenshot 2026-12-07 at 14.20.12.png]]
- [[Arbeit/03_Modell/SupplyChainGHGEmissionFactors_v1.3.0_NAICS_CO2e_USD2022.csv|SupplyChainGHGEmissionFactors_v1.3.0_NAICS_CO2e_USD2022.csv]]
- [[Arbeit/03_Modell/SupplyChainGHGEmissionFactors_v1.3.0_NAICS_byGHG_USD2022.csv|SupplyChainGHGEmissionFactors_v1.3.0_NAICS_byGHG_USD2022.csv]]
- [[Arbeit/03_Modell/bAX5Y5-2024-greenhouse-gas-conversion-factors-methodology.pdf|bAX5Y5-2024-greenhouse-gas-conversion-factors-methodology.pdf]]
- [[Arbeit/03_Modell/creea_booklet_web_spreads_lowres.pdf|creea_booklet_web_spreads_lowres.pdf]]
- [[Arbeit/03_Modell/ghg-conversion-factors-2024-FlatFormat_v1_1.xlsx|ghg-conversion-factors-2024-FlatFormat_v1_1.xlsx]]
- [[Arbeit/03_Modell/ghg-protocol-revised.pdf|ghg-protocol-revised.pdf]]
- [[Arbeit/03_Modell/vtv_2024_gv_tab_pdf_0.pdf|vtv_2024_gv_tab_pdf_0.pdf]]
- [[Arbeit/03_Modell/vtv_2024_pv_tab_pdf.pdf|vtv_2024_pv_tab_pdf.pdf]]

<!-- AUTO ENDE: Text unterhalb dieser Zeile bleibt beim Neuaufbau erhalten -->

## Eigene Notizen

