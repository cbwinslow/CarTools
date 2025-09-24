from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from datetime import datetime

def build_condition_report(vin: str, findings: list[dict], out_path: str) -> str:
    c = canvas.Canvas(out_path, pagesize=letter)
    w,h = letter
    c.setTitle(f"Condition Report - {vin}")
    c.setFont("Helvetica-Bold",16); c.drawString(1*inch, h-1*inch, "Condition Report")
    c.setFont("Helvetica",10)
    c.drawString(1*inch, h-1.3*inch, f"VIN: {vin}")
    c.drawString(1*inch, h-1.5*inch, f"Generated: {datetime.utcnow().isoformat()}Z")
    y=h-2*inch
    for f in findings[:40]:
        line = f"- {f.get('type')}/{f.get('subtype','')} sev={f.get('severity','?')} conf={f.get('confidence','?')} panel={f.get('panel','?')}"
        c.drawString(1*inch, y, line); y-=0.22*inch
        if y<1*inch: c.showPage(); y=h-1*inch
    c.showPage(); c.save(); return out_path
