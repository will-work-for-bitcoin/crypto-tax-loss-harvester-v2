#!/usr/bin/env python3
"""
Crypto Tax Loss Harvester - Identify tax loss harvesting opportunities
Helps maximize tax deductions from crypto investments

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import json
import urllib.request
import sys
from datetime import datetime

def get_tax_loss_opportunities():
    """Find tax loss harvesting opportunities"""
    holdings = [
        {'symbol': 'BTC', 'cost_basis': 45000, 'current_price': 42000},
        {'symbol': 'ETH', 'cost_basis': 3200, 'current_price': 2800},
        {'symbol': 'SOL', 'cost_basis': 150, 'current_price': 120},
    ]
    
    print("=" * 70)
    print("CRYPTO TAX LOSS HARVESTER")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    print(f"\n{'Symbol':<8} {'Cost Basis':>12} {'Current Price':>14} {'Loss':>10} {'Tax Savings':>14}")
    print("-" * 58)
    
    total_loss = 0
    for holding in holdings:
        loss = holding['cost_basis'] - holding['current_price']
        tax_savings = loss * 0.20  # Assume 20% tax bracket
        
        if loss > 0:
            total_loss += loss
            print(f"{holding['symbol']:<8} ${holding['cost_basis']:>10,.2f} ${holding['current_price']:>12,.2f} ${loss:>10,.2f} ${tax_savings:>12,.2f}")
    
    print(f"\nTotal Tax Loss Harvesting Opportunity: ${total_loss:,.2f}")
    print(f"Potential Tax Savings (20% bracket): ${total_loss * 0.20:,.2f}")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    get_tax_loss_opportunities()

if __name__ == "__main__":
    main()
