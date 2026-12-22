"""Extract and reconcile invoice fields from text or an optional image OCR pass."""
import argparse, json, re
from decimal import Decimal, InvalidOperation
from pathlib import Path

def extract(text):
    def field(pattern):
        m=re.search(pattern,text,re.I|re.M)
        return m.group(1).strip() if m else None
    invoice_id=field(r"^Invoice(?:\s+No)?\s*:\s*([A-Z0-9-]+)")
    date=field(r"^Date\s*:\s*(\d{4}-\d{2}-\d{2})")
    total=field(r"^Total\s*:\s*([\d.]+)")
    items=[]
    for name,qty,price in re.findall(r"^Item\s*:\s*([^|\n]+)\|\s*(\d+)\s*\|\s*([\d.]+)",text,re.I|re.M):
        items.append({"name":name.strip(),"quantity":int(qty),"unit_price":price})
    try:
        subtotal=sum((Decimal(i["unit_price"])*i["quantity"] for i in items),Decimal("0"))
        match=total is not None and subtotal==Decimal(total)
    except InvalidOperation:
        subtotal=Decimal("0");match=False
    return {"invoice_id":invoice_id,"date":date,"items":items,"subtotal":str(subtotal),
            "total":total,"needs_review":not (invoice_id and date and items and match)}

def read(path):
    if path.suffix.lower() in (".png",".jpg",".jpeg"):
        from PIL import Image
        import pytesseract
        return pytesseract.image_to_string(Image.open(path))
    return path.read_text(encoding="utf-8")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("file",nargs="?",default=str(Path(__file__).with_name("invoice.txt")))
    print(json.dumps(extract(read(Path(p.parse_args().file))),indent=2))
