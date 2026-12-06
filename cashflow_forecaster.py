#!/usr/bin/env python3
"""
MSME GST Cash Flow Forecaster - Starter Script

A practical demo tool for Indian MSMEs to:
- Track outstanding invoices vs payments (UPI/bank style)
- Forecast 30-day cash flow
- Estimate working capital buffer
- Flag basic GST mismatches

Sample data is embedded. Replace with real CSV loads for production use.
"""

from datetime import datetime, timedelta
from collections import defaultdict
import json

# Sample data simulating real MSME invoices and UPI/bank payments
# Invoices: customer, amount (incl GST), gst_rate, due_date, invoice_id
SAMPLE_INVOICES = [
    {"id": "INV-001", "customer": "Retail Store A", "amount": 118000, "gst_rate": 18, "due_days": 15, "status": "pending"},
    {"id": "INV-002", "customer": "Wholesaler B", "amount": 59000, "gst_rate": 5, "due_days": 30, "status": "pending"},
    {"id": "INV-003", "customer": "Online Buyer C", "amount": 23600, "gst_rate": 18, "due_days": 7, "status": "paid"},
    {"id": "INV-004", "customer": "Manufacturer D", "amount": 177000, "gst_rate": 18, "due_days": 45, "status": "pending"},
    {"id": "INV-005", "customer": "Service Client E", "amount": 35400, "gst_rate": 18, "due_days": 10, "status": "pending"},
]

# Payments received (simulating UPI/NEFT)
SAMPLE_PAYMENTS = [
    {"ref": "UPI-12345", "amount": 23600, "matched_invoice": "INV-003", "days_ago": 2},
    {"ref": "NEFT-67890", "amount": 50000, "matched_invoice": None, "days_ago": 5},  # Partial or unmatched
]

def calculate_outstanding(invoices):
    """Calculate total outstanding receivables from pending invoices."""
    outstanding = 0
    details = []
    for inv in invoices:
        if inv["status"] == "pending":
            outstanding += inv["amount"]
            details.append(f"{inv['id']}: ₹{inv['amount']:,} from {inv['customer']} (due in {inv['due_days']} days)")
    return outstanding, details

def forecast_cashflow(invoices, payments, days=30):
    """Simple 30-day cash flow forecast based on due dates and known payments."""
    today = datetime.now()
    daily_inflows = defaultdict(float)
    
    # Expected inflows from pending invoices
    for inv in invoices:
        if inv["status"] == "pending":
            due_date = today + timedelta(days=inv["due_days"])
            if due_date <= today + timedelta(days=days):
                day_key = due_date.strftime("%Y-%m-%d")
                daily_inflows[day_key] += inv["amount"]
    
    # Add recent known payments as confirmed
    total_known = sum(p["amount"] for p in payments)
    
    total_forecast_inflow = sum(daily_inflows.values())
    return total_forecast_inflow, total_known, dict(daily_inflows)

def estimate_working_capital(outstanding, monthly_expenses_estimate=150000):
    """Recommend a working capital buffer (rule of thumb: 1.5-2 months expenses + 20% of outstanding)."""
    buffer = monthly_expenses_estimate * 1.5 + (outstanding * 0.2)
    return round(buffer)

def check_gst_mismatches(invoices):
    """Basic GST check: flag unusual rates or calculate total GST component."""
    flags = []
    total_gst = 0
    for inv in invoices:
        base = inv["amount"] / (1 + inv["gst_rate"] / 100)
        gst_amount = inv["amount"] - base
        total_gst += gst_amount
        # Common MSME rates: 0, 5, 12, 18, 28
        if inv["gst_rate"] not in [0, 5, 12, 18, 28]:
            flags.append(f"Unusual GST rate {inv['gst_rate']}% on {inv['id']}")
    return total_gst, flags

def main():
    print("=" * 60)
    print("MSME GST Cash Flow Forecaster")
    print("Starter demo for Indian MSMEs | " + datetime.now().strftime("%Y-%m-%d"))
    print("=" * 60)
    
    outstanding, details = calculate_outstanding(SAMPLE_INVOICES)
    print(f"\n📊 Outstanding Receivables: ₹{outstanding:,.0f}")
    for d in details:
        print(f"  • {d}")
    
    forecast_inflow, known_payments, daily = forecast_cashflow(SAMPLE_INVOICES, SAMPLE_PAYMENTS)
    print(f"\n📈 30-Day Expected Inflow (from due invoices): ₹{forecast_inflow:,.0f}")
    print(f"   Recent confirmed payments: ₹{known_payments:,.0f}")
    if daily:
        print("   Daily breakdown (sample):")
        for day, amt in sorted(daily.items())[:5]:
            print(f"     {day}: ₹{amt:,.0f}")
    
    wc_buffer = estimate_working_capital(outstanding)
    print(f"\n💰 Recommended Working Capital Buffer: ₹{wc_buffer:,.0f}")
    print("   (Based on 1.5 months estimated expenses + 20% of outstanding)")
    
    total_gst, gst_flags = check_gst_mismatches(SAMPLE_INVOICES)
    print(f"\n📋 Total GST Component in Sample Invoices: ₹{total_gst:,.0f}")
    if gst_flags:
        print("   ⚠️ GST Flags:")
        for f in gst_flags:
            print(f"     - {f}")
    else:
        print("   ✅ No unusual GST rates detected in sample data.")
    
    print("\n" + "=" * 60)
    print("Next: Load real data from CSV, add payment delay ML, or integrate bank APIs.")
    print("This is a starter for building full AI cash-flow systems for MSMEs.")
    print("=" * 60)

if __name__ == "__main__":
    main()
