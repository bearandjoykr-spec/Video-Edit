"""Calendar with period bars (Joy, 7 Dec 2026: "캘린더처럼", from a sales-calendar story she liked).
Monday-first weeks so class weeks (Mon–Fri) start each row. A period is one tinted bar with a coloured left edge, cut per week
and labelled again at the start of each week; one-day events are small coloured notes at the bottom of the day cell.
Used by make_ready_kit.py (3 weeks, page 1) and make_calendar_grid.py (whole term)."""
import datetime as dt

KO_DOW = "월화수목금토일"


def bar_cal(start, weeks, bars, marks, row_h=120, num=26, bar_h=30, bar_font=19, mark_font=17, today=None, dim=None, tint=None, days=7, label_once=False):
    """start: a Monday. bars: [(d0, d1, label, colour, lane)]. marks: {date: [(text, colour)]}.
    dim: (first, last) dates shown at full strength; others are faded. tint: {date: background colour} for single days.
    days=5 shows Mon–Fri only (Joy, 7 Dec: 주말은 빼줘). label_once: a bar's label only on its first row."""
    out = ['<div style="background:#fff;border-radius:26px;overflow:hidden;box-shadow:0 2px 10px rgba(60,50,30,.05)">',
           f'<div style="display:grid;grid-template-columns:repeat({days},1fr);border-bottom:2px solid #F1ECE2">']
    for i, k in enumerate(KO_DOW[:days]):
        c = "#3F78C9" if i == 5 else "#D9534F" if i == 6 else "#5A6659"
        out.append(f'<div style="text-align:center;padding:10px 0;font-size:{num - 4}px;font-weight:900;color:{c}">{k}</div>')
    out.append("</div>")
    for w in range(weeks):
        ws = start + dt.timedelta(days=7 * w)
        out.append(f'<div style="position:relative;height:{row_h}px;display:grid;grid-template-columns:repeat({days},1fr);'
                   f'{"border-top:1.5px solid #F1ECE2" if w else ""}">')
        for i in range(days):
            d = ws + dt.timedelta(days=i)
            faded = dim and not (dim[0] <= d <= dim[1])
            col = "#3F78C9" if i == 5 else "#D9534F" if i == 6 else "#2F3B2E"
            lab = f"{d.month}/{d.day}" if d.day == 1 or (w == 0 and i == 0) else str(d.day)
            ms = "".join(f'<div style="font-size:{mark_font}px;font-weight:900;color:{c};line-height:1.15;white-space:nowrap">{t}</div>' for t, c in marks.get(d, []))
            hi = f"background:{(tint or {}).get(d, '#FFF7DD' if d == today else 'transparent')};"
            out.append(f'<div style="position:relative;padding:8px 10px;{hi}{"border-left:1.5px solid #F6F2EA" if i else ""};opacity:{.35 if faded else 1}">'
                       f'<div style="font-size:{num}px;font-weight:900;color:{col};line-height:1">{lab}</div>'
                       f'<div style="position:absolute;left:10px;right:4px;bottom:8px">{ms}</div></div>')
        for d0, d1, label, c, lane in bars:
            a, b = max(d0, ws), min(d1, ws + dt.timedelta(days=days - 1))
            if a > b: continue
            c0, c1 = (a - ws).days, (b - ws).days
            top = num + 16 + lane * (bar_h + 6)
            out.append(f'<div style="position:absolute;left:calc({c0} * 100% / {days} + 6px);width:calc({c1 - c0 + 1} * 100% / {days} - 12px);top:{top}px;height:{bar_h}px;'
                       f'background:{c}29;border-left:5px solid {c};border-radius:6px;box-sizing:border-box;padding-left:8px;display:flex;align-items:center;'
                       f'font-size:{bar_font}px;font-weight:900;color:{c};white-space:nowrap;overflow:hidden;filter:saturate(1.1)">{"" if label_once and a != d0 else label}</div>')
        out.append("</div>")
    out.append("</div>")
    return "".join(out)


def legend(items, font=22):
    """items: [(label, dates, colour)] in a 2-column grid like the reference's 판매 기간 boxes."""
    return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">' + "".join(
        f'<div style="background:{c}1F;border-left:6px solid {c};border-radius:10px;padding:12px 16px;display:flex;justify-content:space-between;'
        f'align-items:center;font-size:{font}px;font-weight:900;color:#2F3B2E"><span>{l}</span><span style="color:{c}">{d}</span></div>' for l, d, c in items) + "</div>")
