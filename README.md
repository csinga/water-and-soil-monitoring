# Open water and vegetation moisture

Two scenes can show both an expanding water surface and drying land. This comparison fixes the valid footprint and keeps those signals separate.

The example gains 1,800 m² of water and loses 900 m² elsewhere. Reporting only the net change would hide the turnover.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python water.py
python water.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](water.py) · [Tests](test_water.py)

## How it works

Each pixel supplies co-registered green, NIR and SWIR reflectance at two dates. MNDWI compares green and SWIR to flag open water. NDMI compares NIR and SWIR to describe vegetation moisture. The mean NDMI change uses only cells classified as land twice. Nulls and undefined ratios drop out at both dates. Optional field flags refer to the second date.

## Interpretation and limits

NDMI is an optical proxy for moisture in vegetation. A quantitative soil moisture product would require independent calibration or appropriate microwave observations. All example pixels and field labels are synthetic.

Author · Cedric Singa
