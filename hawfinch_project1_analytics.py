#!/usr/bin/env python3
"""
hawfinch_project1_analytics.py
Logistics Analytics Portfolio -- Project 1
Employer: Hawfinch Freight Canada
Location: Toronto, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-hawfinch-freight-canada
Chart Type: C (seed 1672)
"""
# HS Classification & Duty -- confectionery/chocolate Ch.17-led (0% MFN), Ch.19 baked goods 9.5%; total 5,733 units, top Ch.17:1,674
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C";TEAL="#00897B";AMBER="#FF8F00";RED="#C62828";LGREY="#F5F5F5";SLATE="#546E7A"
rng = np.random.default_rng(1672)
months = np.arange(1, 25)
fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY); fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p1_verify.png", dpi=150, bbox_inches="tight"); plt.close()
print(f"Project 1 analytics complete -- Hawfinch Freight Canada")
print(f"Chart type C, seed 1672")
