# TOKEN METER — LLM Usage & Cost Estimator

A transparent token-and-cost estimator for AI experiments using configurable price-per-1K-token rates.

## Features
- Estimate tokens using a documented 4-characters-per-token approximation.
- Calculate input/output cost using configurable rates.
- Compare costs at different request volumes.
- Distinguish estimates from provider-reported billing.

## Run
```bash
python -m unittest discover -s tests -v
python main.py estimate samples/request.json --input-rate 0.15 --output-rate 0.60 --requests 1000
```
Python 3.10+, standard library only. Author: Anike-Moses Melie Jesse. MIT License.
