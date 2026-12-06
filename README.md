# MSME GST Cash Flow Forecaster

AI-powered starter tool for Indian MSMEs to forecast cash flow, estimate working capital needs, and flag basic GST compliance issues using invoice and payment data.

## The Problem

Indian Micro, Small, and Medium Enterprises (MSMEs) frequently face cash flow challenges:

- Delayed customer payments (often 30-90 days)
- Difficulty reconciling UPI/bank transactions with invoices
- GST input tax credit (ITC) mismatches that lock up capital
- Unpredictable working capital requirements around tax filing and festive periods
- Limited visibility into 30-day liquidity outlook

These issues can force businesses to take expensive short-term loans or miss growth opportunities.

## The Solution

This repository provides a practical Python starter that:

- Analyzes sample invoices and payments (simulating real UPI/bank data)
- Calculates outstanding receivables and payables
- Forecasts net cash flow over the next 30 days
- Estimates a recommended working capital buffer
- Performs basic GST rate and amount checks for common MSME categories

It serves as a foundation for building more advanced AI cash-flow systems (e.g., adding payment delay prediction models or bank API integrations).

## Usage

```bash
git clone https://github.com/ShihaiSuru/msme-gst-cashflow-forecaster-2026-12-06.git
cd msme-gst-cashflow-forecaster-2026-12-06
python cashflow_forecaster.py
```

The script uses embedded sample data. Edit the `SAMPLE_INVOICES` and `SAMPLE_PAYMENTS` lists or extend it to load from CSV for real data.

### Expected Output

The script prints:
- Total outstanding receivables
- 30-day cash flow forecast
- Recommended working capital buffer
- Any GST mismatch flags

## Roadmap

- CSV/Excel import for real bank and invoice data
- Simple ML model for predicting payment delays based on customer history
- GST portal integration helpers (where APIs are available)
- Web dashboard for visual cash flow charts
- Alerts for low liquidity or large ITC gaps

## Contributing

This is a starter demo. Feel free to fork and extend for specific MSME use cases.

## License

MIT License
