"""Voice-note transcript -> structured tasks."""
from __future__ import annotations
import json, re
from datetime import date, timedelta

WEEKDAYS={d:i for i,d in enumerate(["monday","tuesday","wednesday","thursday","friday","saturday","sunday"])}
CUES=re.compile(r"\b(remind me to|i need to|we need to|please|don't forget to|لازم|فكرني)\b\s*",re.I)
def due_date(text:str,today:date):
    t=text.lower()
    if "tomorrow" in t or "بكره" in t: return today+timedelta(days=1)
    if "next week" in t: return today+timedelta(days=7)
    for name,idx in WEEKDAYS.items():
        if name in t:
            delta=(idx-today.weekday())%7 or 7
            return today+timedelta(days=delta)
    m=re.search(r"\d{4}-\d{2}-\d{2}",t)
    return date.fromisoformat(m.group()) if m else None

def extract(transcript:str,today:date|None=None):
    today=today or date.today(); tasks=[]
    for sentence in re.split(r"[.!?\n]+",transcript):
        s=sentence.strip()
        if not s: continue
        cleaned=CUES.sub("",s).strip(" ,")
        priority="high" if re.search(r"\b(urgent|important|asap|ضروري)\b",s,re.I) else "normal"
        due=due_date(s,today)
        title=re.sub(r"\b(by|on)?\s*(tomorrow|next week|monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b","",cleaned,flags=re.I).strip(" ,")
        if len(title.split())>=2:
            tasks.append({"title":title[0].upper()+title[1:],"due":due.isoformat() if due else None,"priority":priority})
    return tasks

if __name__=="__main__":
    note="Remind me to send the proposal tomorrow. I need to book the client call by Friday, it is urgent. Please review the CV next week."
    print(json.dumps(extract(note,date(2026,12,28)),indent=2,ensure_ascii=False))
