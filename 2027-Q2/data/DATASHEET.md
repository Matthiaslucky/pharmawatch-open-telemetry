# Datasheet: PharmaWatch Q2 2027 North-Central Nigeria Telemetry 
 
## Overview 
Anonymized drug verification scan records collected via PharmaWatch across North-Central Nigeria (April 1 - June 30, 2027). 
 
## Schema 
- **scan_date**: Date of verification (YYYY-MM-DD) 
- **state**: Nigerian state (Kwara, Niger, Kogi, Benue, Plateau, Nasarawa, FCT) 
- **lga**: Local Government Area 
- **drug_class**: Therapeutic category of scanned medicine 
- **method**: Verification channel (NAFDAC_Reg, DataMatrix, OCR_Pack) 
- **outcome**: Result (Verified, Unregistered, Duplicate_Batch, Packaging_Anomaly) 
 
## Privacy & Limitations 
All pharmacy names, user identifiers, and exact GPS coordinates are stripped prior to export. Data reflects active PharmaWatch scans rather than a random national sample.
