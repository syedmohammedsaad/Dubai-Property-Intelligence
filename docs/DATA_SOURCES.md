# Data sources & lineage

## Primary source
- Publisher: Dubai Land Department (DLD).
- Official page: https://dubailand.gov.ae/en/open-data/real-estate-data/
- Previous-year catalogue: https://data.dubai/
- Official transaction fields listed by DLD include transaction number/date/type/sub-type, registration type, freehold status, usage, area, property type/sub-type, amount, transaction size (sq.m), property size (sq.m), rooms, parking, nearest metro/mall/landmark, buyer/seller counts, master project and project.
- DLD also publishes a separate rent transaction table with registration/start/end dates, area, contract amount, annual amount, property size, type/sub-type and other attributes.

## Import process
Download the official CSV from DLD and upload it to the app. The app records the uploaded filename, row count, valid date range and selected source fields. It does not embed fabricated transaction records.

## Important interpretation
Transaction price is a registered transaction amount, not an asking price or valuation guarantee. Price per sq.m uses transaction amount divided by transaction size when mapped. Rental yield is not inferred from sales alone; a separate official rent extract is required and must be modelled on comparable geography/property type and period.

## Licence and attribution
Retain DLD/Dubai Pulse attribution and follow the terms displayed by the official source for the downloaded dataset. This repository does not redistribute source extracts.
