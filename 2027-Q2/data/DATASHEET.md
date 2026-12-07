# Datasheet: PharmaWatch Q2 2027 Nigeria Telemetry (Pre-Launch Schema & Baseline) 
 
## Disclaimer & Launch Status 
This release represents a pre-launch open telemetry schema and baseline template prepared ahead of official licensing and live production rollout. Sample/baseline rows in this repository are for pipeline verification and reproducibility testing, not live regulatory enforcement or official NAFDAC rulings. 
 
## Overview 
Anonymized drug verification scan schema covering all six Nigerian geopolitical zones (North-Central, South-East, South-West, South-South, North-West, North-East). 
 
## Schema (Includes Disclaimer Metadata) 
- **scan_date**: Date of verification (YYYY-MM-DD) 
- **zone**: Geopolitical zone (North-Central, South-East, South-West, South-South, North-West, North-East) 
- **state**: Nigerian state 
- **lga**: Local Government Area 
- **drug_class**: Therapeutic category of scanned medicine 
- **method**: Verification channel (NAFDAC_Reg, DataMatrix, OCR_Pack) 
- **outcome**: Result (Verified, Unregistered, Duplicate_Batch, Packaging_Anomaly) 
- **data_status_disclaimer**: Pre-launch baseline/schema validation prior to official licensed operation 
 
## Privacy & Limitations 
All pharmacy names, user identifiers, and exact GPS coordinates are stripped prior to export.
