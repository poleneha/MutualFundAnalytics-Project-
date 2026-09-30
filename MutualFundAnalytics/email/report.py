from jinja2 import Template
from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Sample summary data
report_data = {
    "title": "Weekly Mutual Fund Performance Report",
    "week": "This Week",
    "total_funds": 40,
    "top_fund": "ABC Growth Fund",
    "avg_return": "12.45%",
    "best_category": "Large Cap",
    "risk_level": "Moderate"
}

# Read HTML template
template_path = BASE_DIR / "email" / "report.html"

with open(template_path, "r", encoding="utf-8") as file:
    template = Template(file.read())

html = template.render(report_data)

# Save generated report
output_path = BASE_DIR / "email" / "weekly_report.html"

with open(output_path, "w", encoding="utf-8") as file:
    file.write(html)

print("HTML report generated successfully!")
print(f"Saved at: {output_path}")