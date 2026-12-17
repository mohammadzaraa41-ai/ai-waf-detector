import os
from PIL import Image, ImageDraw, ImageFont

NAVY = (26, 54, 93)
BURGUNDY = (139, 30, 63)
BLUE = (37, 99, 235)
EMERALD = (16, 185, 129)
AMBER = (217, 119, 6)
SLATE = (71, 85, 105)
LIGHT_BG = (248, 250, 252)
BOX_BG = (241, 245, 249)
WHITE = (255, 255, 255)
BORDER = (148, 163, 184)
TEXT = (15, 23, 42)


def get_fonts():
    try:
        return (
            ImageFont.truetype("arialbd.ttf", 22),
            ImageFont.truetype("arialbd.ttf", 16),
            ImageFont.truetype("arial.ttf", 14),
            ImageFont.truetype("arial.ttf", 12),
        )
    except Exception:
        d = ImageFont.load_default()
        return d, d, d, d


def draw_box(draw, xy, title, subtitle="", fill=BOX_BG, outline=NAVY, title_color=NAVY, width=2):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle([x1, y1, x2, y2], radius=10, fill=fill, outline=outline, width=width)
    _, f_md, f_sm, f_xs = get_fonts()
    if subtitle:
        draw.text((x1 + 12, y1 + 10), title, fill=title_color, font=f_md)
        draw.text((x1 + 12, y1 + 36), subtitle, fill=SLATE, font=f_xs)
    else:
        tb = draw.textbbox((0, 0), title, font=f_md)
        tw = tb[2] - tb[0]
        th = tb[3] - tb[1]
        draw.text((x1 + (x2 - x1 - tw) / 2, y1 + (y2 - y1 - th) / 2), title, fill=title_color, font=f_md)


def draw_arrow(draw, x1, y1, x2, y2, color=NAVY):
    draw.line([x1, y1, x2, y2], fill=color, width=3)
    if abs(x2 - x1) >= abs(y2 - y1):
        # Horizontal
        d = 1 if x2 > x1 else -1
        draw.polygon([(x2, y2), (x2 - 10 * d, y2 - 6), (x2 - 10 * d, y2 + 6)], fill=color)
    else:
        d = 1 if y2 > y1 else -1
        draw.polygon([(x2, y2), (x2 - 6, y2 - 10 * d), (x2 + 6, y2 - 10 * d)], fill=color)


def make_fig1(out):
    img = Image.new("RGB", (1100, 260), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, _, _, _ = get_fonts()
    d.text((30, 18), "Iterative & Incremental Development Methodology (GP1 & GP2)", fill=BURGUNDY, font=f_lg)
    phases = [
        ("Iteration 1", "Dataset (1,543)\n& 3x URL Decode"),
        ("Iteration 2", "ML Training & JSON\nWeight Export"),
        ("Iteration 3", "WAF, DAST & SAST\nSecurity Engines"),
        ("Iteration 4", "Serverless API &\nBilingual Console"),
        ("Iteration 5", "Holdout, Live WAF\n& UAT Testing"),
    ]
    w = 185
    gap = 28
    start_x = 30
    for idx, (t, sub) in enumerate(phases):
        x1 = start_x + idx * (w + gap)
        draw_box(d, (x1, 75, x1 + w, 205), t, sub, fill=LIGHT_BG, outline=BLUE if idx == 3 else NAVY)
        if idx < len(phases) - 1:
            draw_arrow(d, x1 + w + 2, 140, x1 + w + gap - 2, 140, NAVY)
    img.save(out)


def make_fig2(out):
    img = Image.new("RGB", (1000, 420), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, f_md, f_sm, _ = get_fonts()
    d.text((30, 15), "SentinelWAF System Use Case Diagram", fill=BURGUNDY, font=f_lg)
    d.rounded_rectangle([260, 55, 740, 395], radius=12, fill=LIGHT_BG, outline=NAVY, width=2)
    d.text((425, 65), "SentinelWAF Platform", fill=NAVY, font=f_md)

    actors = [("Security Analyst", 110), ("Web Developer", 220), ("System Admin", 330)]
    for name, y in actors:
        d.ellipse([60, y - 20, 90, y + 10], outline=BURGUNDY, width=2)
        d.text((35, y + 16), name, fill=TEXT, font=f_sm)

    ucs = [
        ("UC-01: Inspect HTTP Request", 105),
        ("UC-02: Scan Target URL & HTML Forms", 165),
        ("UC-03: Audit Source Code (SAST)", 225),
        ("UC-04: View & Export SIEM Logs", 285),
        ("UC-05: Train & Export ML Weights", 345),
    ]
    for label, y in ucs:
        d.ellipse([330, y - 22, 670, y + 22], fill=WHITE, outline=BLUE, width=2)
        d.text((365, y - 8), label, fill=NAVY, font=f_sm)

    links = [(110, 105), (110, 165), (110, 285), (220, 105), (220, 225), (330, 285), (330, 345)]
    for ay, uy in links:
        d.line([110, ay, 330, uy], fill=SLATE, width=2)
    img.save(out)


def make_fig3(out):
    img = Image.new("RGB", (1050, 400), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, _, _, _ = get_fonts()
    d.text((30, 15), "SentinelWAF Layered System Architecture", fill=BURGUNDY, font=f_lg)
    draw_box(d, (330, 60, 720, 125), "Presentation Layer", "index.html (Vercel EN/AR)  |  src/app.py (Streamlit)", fill=LIGHT_BG, outline=BLUE)
    draw_arrow(d, 525, 125, 525, 155)
    draw_box(d, (310, 155, 740, 220), "API & Middleware Layer", "api/scan.py (Serverless)  |  src/waf_server.py (FastAPI)", fill=LIGHT_BG, outline=NAVY)
    draw_arrow(d, 380, 220, 185, 255)
    draw_arrow(d, 525, 220, 525, 255)
    draw_arrow(d, 670, 220, 865, 255)
    draw_box(d, (40, 255, 330, 325), "AI WAF Engine", "3x Decode + TF-IDF + Weights", fill=WHITE, outline=BURGUNDY)
    draw_box(d, (380, 255, 670, 325), "DAST URL & Form Scanner", "HTTPS, Headers, Anti-CSRF", fill=WHITE, outline=EMERALD)
    draw_box(d, (720, 255, 1010, 325), "SAST Code Auditor", "Python/PHP/Node + Patches", fill=WHITE, outline=AMBER)
    draw_box(d, (120, 345, 930, 385), "Artifacts: data/http_requests.csv  |  api/model_weights.json (16.8 KB)  |  logs/waf_events.csv", "", fill=BOX_BG, outline=BORDER)
    img.save(out)


def make_fig4(out):
    img = Image.new("RGB", (1050, 320), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, f_md, f_sm, f_xs = get_fonts()
    d.text((30, 15), "Core Security Modules Class Diagram", fill=BURGUNDY, font=f_lg)
    classes = [
        ("AIWafEngine", ["+ model, tfidf, scaler", "+ inspect_request(uri, ip, method)", "+ log_event(event)"], 40),
        ("WebURLVulnerabilityScanner", ["+ timeout: float", "+ scan_url(target_url): dict", "- _analyze_headers(headers)", "- _extract_forms(html)"], 375),
        ("AISourceCodeScanner", ["+ rules: list", "+ scan_code(source_code): dict", "+ generate_patch(cwe): str"], 710),
    ]
    for title, members, x in classes:
        d.rectangle([x, 65, x + 300, 105], fill=NAVY, outline=NAVY)
        d.text((x + 14, 76), title, fill=WHITE, font=f_md)
        d.rectangle([x, 105, x + 300, 260], fill=LIGHT_BG, outline=NAVY, width=2)
        for idx, m in enumerate(members):
            d.text((x + 14, 120 + idx * 32), m, fill=TEXT, font=f_xs)
    draw_arrow(d, 340, 160, 375, 160)
    img.save(out)


def make_fig5(out):
    img = Image.new("RGB", (1050, 340), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, f_md, _, f_xs = get_fonts()
    d.text((30, 15), "Sequence Diagram: Real-Time HTTP Request Inspection", fill=BURGUNDY, font=f_lg)
    parts = [("User / Browser", 110), ("/api/scan", 370), ("3x Decoder & Extractor", 640), ("ML Weights (W·x+b)", 910)]
    for name, cx in parts:
        draw_box(d, (cx - 95, 55, cx + 95, 95), name, "", fill=NAVY, outline=NAVY, title_color=WHITE)
        d.line([cx, 95, cx, 315], fill=BORDER, width=2)
    msgs = [
        (110, 370, 130, "1. POST {mode: 'payload', target: URI}"),
        (370, 640, 175, "2. decode_payload() + handcrafted features"),
        (640, 910, 220, "3. TF-IDF (320) + Scaled Features (9)"),
        (910, 370, 265, "4. Softmax Probabilities & Class"),
        (370, 110, 300, "5. JSON Verdict (200 OK / 403 DROP)"),
    ]
    for x1, x2, y, lbl in msgs:
        draw_arrow(d, x1, y, x2, y, BLUE if x1 < x2 else EMERALD)
        tx = min(x1, x2) + 18
        d.text((tx, y - 18), lbl, fill=TEXT, font=f_xs)
    img.save(out)


def make_fig6(out):
    img = Image.new("RGB", (1050, 320), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, f_md, _, f_xs = get_fonts()
    d.text((30, 15), "Entity-Relationship Diagram (Dataset & SIEM Telemetry)", fill=BURGUNDY, font=f_lg)
    entities = [
        ("HTTP_REQUEST_SAMPLE", ["PK sample_id", "payload (TEXT)", "clean_payload (TEXT)", "label (Normal|SQLi|XSS|Path_Cmd)"], 40),
        ("WAF_SIEM_EVENT", ["PK event_id", "timestamp", "client_ip, method", "prediction, confidence, action", "latency_ms"], 380),
        ("URL_AUDIT_REPORT", ["PK audit_id", "target_url", "security_score, grade", "forms_count, findings_json"], 720),
    ]
    for title, cols, x in entities:
        d.rectangle([x, 65, x + 295, 102], fill=BURGUNDY, outline=BURGUNDY)
        d.text((x + 12, 74), title, fill=WHITE, font=f_md)
        d.rectangle([x, 102, x + 295, 275], fill=LIGHT_BG, outline=BURGUNDY, width=2)
        for idx, c in enumerate(cols):
            d.text((x + 12, 115 + idx * 28), c, fill=TEXT, font=f_xs)
    d.line([335, 170, 380, 170], fill=NAVY, width=2)
    d.line([675, 170, 720, 170], fill=NAVY, width=2)
    img.save(out)


def make_fig7(out):
    img = Image.new("RGB", (1050, 380), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, f_md, f_sm, f_xs = get_fonts()
    d.text((30, 15), "User Interface Design: Progressive-Disclosure Request Inspector", fill=BURGUNDY, font=f_lg)
    d.rounded_rectangle([40, 55, 1010, 355], radius=10, fill=(15, 23, 42), outline=NAVY, width=2)
    d.rectangle([40, 55, 1010, 95], fill=(30, 41, 59))
    d.text((60, 67), "SentinelWAF   |   Request Inspector   |   URL & Form Scanner   |   Code Audit   |   Event Logs   |   Metrics", fill=WHITE, font=f_sm)
    draw_box(d, (65, 110, 985, 175), "Step 1: HTTP Method + URI Input + Quick Example Chips (Safe, SQLi, XSS, LFI, RCE)", "", fill=(30, 41, 59), outline=BLUE, title_color=WHITE)
    draw_box(d, (65, 188, 985, 250), "Step 2: Executive Verdict — 403 FORBIDDEN (SQLi)  |  99.60% Confidence  |  2.14 ms", "", fill=(69, 10, 10), outline=(239, 68, 68), title_color=(254, 202, 202))
    draw_box(d, (65, 263, 515, 338), "Step 3A: Decoded Payload & Red Threat Highlights", "", fill=(30, 41, 59), outline=SLATE, title_color=WHITE)
    draw_box(d, (535, 263, 985, 338), "Step 3B: CWE-89 Recommended Fix + Copy Button", "", fill=(30, 41, 59), outline=EMERALD, title_color=WHITE)
    img.save(out)


def make_fig8(out):
    img = Image.new("RGB", (1050, 300), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, _, _, _ = get_fonts()
    d.text((30, 15), "Main Feature Execution: Multi-Layer AI Inference & Remediation Output", fill=BURGUNDY, font=f_lg)
    draw_box(d, (40, 75, 330, 220), "1. Raw Obfuscated Input", "/products?id=10' UNION SELECT...", fill=LIGHT_BG, outline=AMBER)
    draw_arrow(d, 330, 148, 375, 148)
    draw_box(d, (375, 75, 675, 220), "2. Real ML Weights (W·x + b)", "SQLi: 0.9960 | Normal: 0.0020", fill=LIGHT_BG, outline=BURGUNDY)
    draw_arrow(d, 675, 148, 720, 148)
    draw_box(d, (720, 75, 1010, 220), "3. Enforcement & Patch", "403 DROP + Parameterized SQL", fill=LIGHT_BG, outline=EMERALD)
    img.save(out)


def make_fig9(out):
    img = Image.new("RGB", (1050, 320), WHITE)
    d = ImageDraw.Draw(img)
    f_lg, f_md, f_sm, f_xs = get_fonts()
    d.text((30, 15), "Project Gantt Chart – Planned vs Actual Schedule (4-Week Sprint)", fill=BURGUNDY, font=f_lg)
    # Header weeks
    for wk in range(1, 5):
        x = 340 + (wk - 1) * 165
        d.rectangle([x, 60, x + 165, 92], fill=NAVY, outline=WHITE)
        d.text((x + 55, 68), f"Week {wk}", fill=WHITE, font=f_sm)
    tasks = [
        ("1. Problem & Literature Review", 0, 1),
        ("2. Dataset & 3x URL Preprocessing", 1, 2),
        ("3. ML Training & Weight Export", 1.5, 3),
        ("4. WAF, DAST, SAST & UI Redesign", 2.5, 3.8),
        ("5. Testing, Docs & Deployment", 3.2, 4),
    ]
    for idx, (name, s, e) in enumerate(tasks):
        y = 105 + idx * 40
        d.text((35, y + 6), name, fill=TEXT, font=f_xs)
        x1 = 340 + int(s * 165)
        x2 = 340 + int(e * 165)
        d.rounded_rectangle([x1, y + 2, x2, y + 28], radius=6, fill=BLUE if idx < 4 else EMERALD)
    img.save(out)


def generate_all(fig_dir: str):
    os.makedirs(fig_dir, exist_ok=True)
    makers = [make_fig1, make_fig2, make_fig3, make_fig4, make_fig5, make_fig6, make_fig7, make_fig8, make_fig9]
    paths = []
    for idx, fn in enumerate(makers, start=1):
        p = os.path.join(fig_dir, f"fig{idx}.png")
        fn(p)
        paths.append(p)
    return paths


if __name__ == "__main__":
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(base, "docs", "figures")
    res = generate_all(out_dir)
    print(f"[OK] Generated {len(res)} diagrams in {out_dir}")
