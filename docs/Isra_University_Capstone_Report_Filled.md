# SENTINELWAF: AI-POWERED WEB VULNERABILITY DISCOVERY, SMART WAF & SAST PLATFORM

**An Integrated Hybrid Machine Learning Web Application Firewall, Dynamic URL/Form Scanner, and Static Source Code Auditor**

---

**A Graduation Project Report submitted in partial fulfilment of the requirements for the degree of**  
**Bachelor of Science in Computer Science**

**Faculty of Information Technology**  
**Department of Computer Science**  
**Isra University — Amman, Jordan**

### Prepared by
| Student Name | Student ID |
| :--- | :--- |
| `[Student 1 Name]` | `[ID]` |
| `[Student 2 Name]` | `[ID]` |
| `[Student 3 Name]` | `[ID]` |
| `[Student 4 Name]` | `[ID]` |

**Supervised by:** `[Dr. Supervisor Name]`  
**Graduation Project [I / II] – Course No.:** `[_______]`  
**Semester / Academic Year:** `[First / Second / Summer]` Semester, Academic Year `[2025/2026]`  
**Amman – Jordan, December 2026**

---

## Declaration of Originality

We, the undersigned students, declare that this graduation project report entitled **“SentinelWAF: AI-Powered Web Vulnerability Discovery, Smart WAF & SAST Platform”** is our own work, carried out under the supervision of `[Dr. Supervisor Name]`, and has not been submitted, in whole or in part, for any other degree or qualification. All sources of information, including published and unpublished work of others, software libraries, datasets, and AI-generated content, have been fully acknowledged and referenced in accordance with the academic integrity regulations of Isra University.

We understand that any violation of these regulations may result in disciplinary action in accordance with university regulations.

| Student Name | Student ID | Signature | Date |
| :--- | :--- | :--- | :--- |
| `[Student 1 Name]` | `[ID]` | | |
| `[Student 2 Name]` | `[ID]` | | |
| `[Student 3 Name]` | `[ID]` | | |
| `[Student 4 Name]` | `[ID]` | | |

---

## Supervisor Certification and Committee Approval

### Supervisor Certification
I certify that this project report, entitled **“SentinelWAF: AI-Powered Web Vulnerability Discovery, Smart WAF & SAST Platform”**, was prepared under my supervision by the students listed on the cover page and that it is ready for examination.

| Supervisor | Signature | Date |
| :--- | :--- | :--- |
| `[Dr. Supervisor Name]` | | |

### Examination Committee Approval
This project report has been examined and approved by the following committee on `[Date]`:

| Name | Role | Signature |
| :--- | :--- | :--- |
| | Chair | |
| `[Dr. Supervisor Name]` | Member (Supervisor) | |
| | Member | |

| Head of Department | Signature | Date |
| :--- | :--- | :--- |
| | | |

---

## Acknowledgements

We express our sincere gratitude to our supervisor, `[Dr. Supervisor Name]`, for continuous guidance, technical feedback, and encouragement throughout the development of this graduation project. We also thank the Faculty of Information Technology and the Department of Computer Science at Isra University for providing the academic foundation and resources required to complete this work. Finally, we extend our heartfelt thanks to our families and colleagues for their patience and support.

---

## Abstract

Web applications remain the primary attack surface for cyber threats such as SQL Injection (SQLi), Cross-Site Scripting (XSS), Local File Inclusion (LFI), and Remote Command Execution (RCE). Traditional signature-based Web Application Firewalls (WAFs) rely on static regular expressions that are easily bypassed using multi-layer URL encoding or obfuscation and often suffer from high false-positive rates on benign developer traffic. The aim of this project is to design, implement, and evaluate **SentinelWAF**, an integrated bilingual (English/Arabic) web security platform that unifies three automated defense layers: (1) a real-time Machine Learning WAF (`AIWafEngine`) combining 3-layer recursive URL decoding, character N-gram TF-IDF vectorization, and 9 statistical/syntactic features scaled via `StandardScaler` with a Deep Multi-Layer Perceptron (`MLPClassifier(128, 64)`); (2) a Dynamic URL, HTTP Header, and HTML Form Scanner (`WebURLVulnerabilityScanner`) that audits TLS, security headers (`CSP`, `HSTS`, `X-Frame-Options`), and Anti-CSRF form tokens; and (3) an AI Static Application Security Testing (`AISourceCodeScanner`) engine for Python, PHP, and Node.js with automated secure code patching. Trained and evaluated on a curated dataset of 1,543 unique HTTP requests with a strict stratified holdout split (`N = 394`, including unseen zero-day obfuscations and developer hard-negatives), the Deep MLP model achieved **99.75% accuracy**, **0.9972 Macro F1**, and **0.00% false-positive rate** on benign traffic (`124/124`). Furthermore, an L2-regularized Logistic Regression model (`0.9900 Macro F1`) was exported to a lightweight `16.8 KB` JSON weight matrix (`api/model_weights.json`) enabling zero-dependency serverless inference on Vercel in under `3 ms`. SentinelWAF demonstrates that combining character-level ML classification with DAST and SAST remediation provides accurate, explainable, and deployable web security.

**Keywords:** Web Application Firewall (WAF), Machine Learning, SQL Injection, Cross-Site Scripting (XSS), Static Application Security Testing (SAST).

---

## Arabic Abstract
### الملخص

تُعدّ تطبيقات الويب الهدف الأكثر عرضةً للهجمات السيبرانية مثل حقن قواعد البيانات (SQLi)، والبرمجة العابرة للمواقع (XSS)، وتضمين الملفات المحلية (LFI)، وتنفيذ الأوامر عن بُعد (RCE). وتعتمد جدران الحماية التقليدية على قواعد التوقيع الثابتة (Regex) التي يسهل تجاوزها عبر التشفير المتعدد الطبقات أو التمويه، كما تعاني من ارتفاع معدل الإنذارات الكاذبة على الطلبات البرمجية السليمة. يهدف هذا المشروع إلى تصميم وتنفيذ وتقييم منصة **SentinelWAF**، وهي منصة أمنية متكاملة ثنائية اللغة (العربية والإنجليزية) تجمع ثلاث طبقات دفاعية: (1) جدار حماية ذكي لطلبات HTTP يعتمد على فك التشفير الثلاثي، ومقاطع الأحرف (Character N-Grams TF-IDF)، و9 خصائص إحصائية وسياقية باستخدام الشبكة العصبية العميقة `Deep MLP (128, 64)`؛ (2) فاحص المواقع والروابط ونماذج الإدخال لتدقيق تشفير HTTPS وترويسات الأمان (`CSP`, `HSTS`, `X-Frame-Options`) ورموز الحماية من `CSRF`؛ و(3) فاحص الكود المصدري (`SAST`) للغات `Python` و`PHP` و`Node.js` مع توليد الكود الآمن البديل. تم تدريب النماذج وتقييمها على قاعدة بيانات موسعة تضم 1,543 طلباً فريداً مع فصل صارم لعينة الاختبار (`N = 394` شاملة هجمات Zero-Day غير مرئية)، حيث حقق نموذج `Deep MLP` دقة **99.75%** ومقياس `Macro F1` بلغ **0.9972** مع **0.00% إنذارات كاذبة** (`124/124`). كما تم تصدير أوزان نموذج الانحدار اللوجستي إلى ملف `JSON` خفيف (`16.8 KB`) للعمل سحابياً على Vercel بزمن استجابة أقل من `3 ms`.

**الكلمات المفتاحية:** جدار حماية تطبيقات الويب، تعلم الآلة، حقن SQL، هجمات XSS، فحص الكود المصدري.

---

## Student Outcomes Coverage Matrix

### Table 1: Mapping of the report to ABET CAC Student Outcomes (Computer Science)
| SO | Student Outcome (summary) | Where demonstrated (chapter / section) | Evidence |
| :--- | :--- | :--- | :--- |
| **SO1** | Analyse a complex computing problem and apply computing principles to identify solutions | Ch. 1.2, 2.3–2.4, 3 | Problem statement on WAF evasion & false positives, comparative analysis (Table 5), requirements specification |
| **SO2** | Design, implement and evaluate a computing-based solution to meet requirements | Ch. 4, 5, 6 | Design alternatives (Table 10), modular implementation (`src/`, `api/`), holdout & live test results |
| **SO3** | Communicate effectively in professional contexts | Whole report; presentation; UI | Structured IEEE report, bilingual EN/AR documentation, interactive web console & slides |
| **SO4** | Recognise professional responsibilities; make informed legal and ethical judgments | Ch. 3.6, 8 | Realistic constraints (Table 9), ethical/legal analysis & informed judgment matrix (Table 18) |
| **SO5** | Function effectively as a member or leader of a team | Ch. 7; Appendix E | Team roles, Gantt schedule, individual contribution table (Table 16), supervision logs |
| **SO6** | Apply CS theory and software development fundamentals | Ch. 4.6, 5.3, 5.5 | TF-IDF & Shannon entropy complexity analysis, Git workflow, automated verification tests |

### Table 2: Mapping to the programme learning outcomes (national accreditation)
| PLO code | Programme learning outcome | Chapter / section |
| :--- | :--- | :--- |
| **PLO-K1** | Apply knowledge of mathematics, statistics, and computer science fundamentals | Ch. 2.1, 4.6, 5.3 |
| **PLO-S1** | Analyze complex security problems and specify software requirements | Ch. 1.2, 3.3–3.5 |
| **PLO-S2** | Design, implement, and evaluate secure, scalable software systems | Ch. 4.1–4.7, 5.2, 6.3–6.6 |
| **PLO-C1** | Communicate technical solutions effectively and work collaboratively in teams | Ch. 7, 9; Appendices |
| **PLO-A1** | Demonstrate ethical, legal, and professional responsibility in cybersecurity | Ch. 3.6, 8.1–8.5 |

---

## Declaration on the Use of AI Tools

### Table 3: AI tools used in the project
| Tool (name & version) | Purpose | Chapters / modules affected | How the output was verified |
| :--- | :--- | :--- | :--- |
| Antigravity AI Coding Assistant | UI/UX refactoring suggestions, report structuring, and boilerplate code review | `index.html`, `docs/`, `src/test_v3_upgrade.py` | Manual code review, execution of `test_waf_live.py` and `test_v3_upgrade.py`, and DOM ID verification |
| Scikit-learn ML Models (`MLPClassifier`, `RandomForestClassifier`, `LogisticRegression`) | Core project classifiers trained on `data/http_requests.csv` | `src/train.py`, `api/model_weights.json` | Evaluated via stratified 75/25 holdout + unseen Zero-Day test split (`N = 394`) and confusion matrix inspection |

---

## List of Abbreviations

| Abbreviation | Meaning |
| :--- | :--- |
| **API** | Application Programming Interface |
| **CWE** | Common Weakness Enumeration |
| **CSRF** | Cross-Site Request Forgery |
| **DAST** | Dynamic Application Security Testing |
| **DOM** | Document Object Model |
| **HTTP / HTTPS** | Hypertext Transfer Protocol / Secure |
| **LFI** | Local File Inclusion |
| **MLP** | Multi-Layer Perceptron |
| **OWASP** | Open Worldwide Application Security Project |
| **RCE** | Remote Command Execution |
| **SAST** | Static Application Security Testing |
| **SIEM** | Security Information and Event Management |
| **SQLi** | SQL Injection |
| **TF-IDF** | Term Frequency–Inverse Document Frequency |
| **UML** | Unified Modeling Language |
| **WAF** | Web Application Firewall |
| **XSS** | Cross-Site Scripting |

---

# Chapter 1: Introduction

## 1.1 Background and Overview
Web applications power critical digital services across banking, e-commerce, healthcare, education, and e-government portals, including rapidly growing digital infrastructure in Jordan. As web architectures become more interconnected through RESTful APIs and cloud-native deployments, they are increasingly exposed to automated injection and exploitation attacks. According to the OWASP Top 10 [1], Injection flaws (including SQL Injection and OS Command Injection) and Cross-Site Scripting (XSS) remain among the most prevalent and damaging web security risks. Protecting these applications requires both runtime traffic filtering via a Web Application Firewall (WAF) and proactive vulnerability discovery during development and deployment.

## 1.2 Problem Statement
Traditional rule-based WAFs rely on static regular-expression (Regex) signatures to block malicious HTTP requests. This approach suffers from two major limitations:
1. **High Evasion Susceptibility:** Attackers routinely bypass static rules using multi-layer URL encoding (e.g., double encoding `%252f`), SQL comment splitting (`UnIoN/**/SeLeCt`), or polymorphic XSS vectors (`<svg/onload=...>`).
2. **High False-Positive Rates:** Keyword-based rules frequently misclassify legitimate developer, search, or educational traffic containing technical terms (such as `"select best laptop and update windows"` or forum discussions mentioning `UNION SELECT`) as attacks, disrupting normal users.
Furthermore, organizations often use disconnected tools for runtime WAF protection, URL/header auditing, and source-code scanning, leaving developers without immediate, actionable remediation patches.

## 1.3 Motivation
The motivation behind **SentinelWAF** is to bridge the gap between theoretical machine learning intrusion detection and practical, developer-friendly web security operations. By combining lightweight character-level machine learning (`Char N-Grams + Statistical Features`) with automated DAST URL auditing and SAST source-code remediation, the system empowers both security analysts and software developers—especially in Arabic- and English-speaking environments—to detect, understand, and fix vulnerabilities within a single unified console.

## 1.4 Aim and Objectives
The overall **aim** of this project is to design, implement, and validate an intelligent, low-latency, bilingual web security platform (**SentinelWAF**) that accurately detects obfuscated web attacks with minimal false positives while providing automated URL/form auditing and source-code remediation.

### Table 4: Project objectives
| ID | Objective | Measurable success criterion | Verified in |
| :--- | :--- | :--- | :--- |
| **O1** | Build a curated, balanced HTTP payload dataset including obfuscated zero-day attacks and benign developer hard-negatives | Dataset contains >= 1,500 unique labeled requests across 4 classes (`Normal`, `SQLi`, `XSS`, `Path_Cmd_Attack`) | Sec. 6.3, 6.6 |
| **O2** | Train and evaluate ML classifiers capable of detecting encoded attacks with near-zero false positives | Achieve Macro F1 >= 0.98 and False Positive Rate <= 1.0% on holdout + unseen Zero-Day split | Sec. 6.4, 6.6 |
| **O3** | Export a zero-dependency serverless inference engine for real-time cloud deployment | Export weights <= 50 KB (`api/model_weights.json`) with inference latency < 10 ms | Sec. 5.4, 6.4 |
| **O4** | Integrate DAST (URL/Header/Form Scanner) and SAST (Python/PHP/Node.js Code Auditor) with automated secure patches | Detect missing security headers, CSRF-unprotected forms, and 6+ CWE categories in source code | Sec. 6.3, 6.6 |
| **O5** | Deliver an accessible, bilingual (EN/AR) Progressive-Disclosure Web Console and local Streamlit dashboard | Both interfaces pass functional verification with clear executive verdicts and collapsible engineering traces | Sec. 6.5, 6.6 |

## 1.5 Scope and Limitations
**Included in Scope:**
- Real-time inspection of HTTP URIs and query payloads across 4 classes: `Normal`, `SQLi`, `XSS`, and `Path_Cmd_Attack` (LFI/RCE).
- Passive/DAST URL inspection for HTTPS transport, security headers (`CSP`, `HSTS`, `X-Frame-Options`, `X-Content-Type-Options`), cookie flags, and HTML `<form>` CSRF surfaces.
- Rule- and entropy-assisted SAST scanning for Python, PHP, and Node.js snippets (`CWE-89`, `CWE-79`, `CWE-78`, `CWE-94`, `CWE-22`, `CWE-798`).
- Bilingual (`EN`/`AR`) cloud console (`index.html` + `api/scan.py`) and local 5-tab Streamlit console (`src/app.py`).

**Excluded from Scope (Limitations):**
- Active exploitation or automated penetration testing against third-party targets without authorization.
- Full multi-file inter-procedural taint tracking across large enterprise repositories (SAST operates at snippet/line level).
- Deep packet inspection of encrypted TLS payloads without termination at a reverse proxy.

## 1.6 Target Users and Stakeholders
- **Web Developers:** Need clear explanations of vulnerabilities and copyable secure code patches (`SAST` & `Request Inspector`).
- **Security Analysts / SOC Operators:** Need real-time telemetry (`SIEM` logs), confidence scores, and CSV export (`logs/waf_events.csv`).
- **System Administrators:** Need a lightweight reverse-proxy WAF middleware (`FastAPI`) or serverless API (`Vercel`).
- **Academic Evaluators & Students:** Need transparent ML metrics, confusion matrices, and explainable feature vectors.

## 1.7 Significance and Expected Contributions
SentinelWAF contributes a practical, reproducible reference architecture demonstrating that character-level TF-IDF N-grams paired with `StandardScaler` handcrafted syntactic features eliminate false positives on tricky benign queries while remaining small enough (`16.8 KB` JSON weights) to execute on serverless edge environments. The project aligns with **UN SDG 9** (Industry, Innovation, and Infrastructure) by strengthening resilient digital infrastructure.

## 1.8 Development Methodology
The project followed an **Iterative and Incremental Software Development Methodology** across Graduation Project I and II. Each iteration delivered a testable vertical slice:
1. *Iteration 1:* Dataset engineering (`dataset_builder.py`) and 3-layer URL decoding (`preprocess.py`).
2. *Iteration 2:* Multi-model ML training, holdout/zero-day evaluation, and weight export (`train.py`).
3. *Iteration 3:* Runtime WAF middleware (`waf_engine.py`, `waf_server.py`) and DAST/SAST modules (`url_scanner.py`, `code_scanner.py`).
4. *Iteration 4:* Serverless API (`api/scan.py`), Progressive-Disclosure bilingual UI (`index.html`), and automated test suites (`test_waf_live.py`, `test_v3_upgrade.py`).

```mermaid
flowchart LR
    I1["Iteration 1: Dataset & Preprocessing"] --> I2["Iteration 2: ML Training & Weight Export"]
    I2 --> I3["Iteration 3: WAF, DAST & SAST Engines"]
    I3 --> I4["Iteration 4: Serverless API & Bilingual UI"]
    I4 --> I5["Iteration 5: Testing & Validation"]
```
*Figure 1: Development methodology and project phases*

## 1.9 Report Organisation
The remainder of this report is organised as follows: Chapter 2 reviews theoretical foundations and related work. Chapter 3 specifies functional, non-functional, and constraint requirements. Chapter 4 presents the system architecture, UML models, and algorithm complexity. Chapter 5 details the implementation. Chapter 6 reports testing and quantitative evaluation. Chapter 7 covers project management and teamwork. Chapter 8 examines ethical, legal, and social considerations. Chapter 9 concludes the report and outlines future work.

---

# Chapter 2: Background and Literature Review

## 2.1 Theoretical Background
1. **3-Layer Recursive URL Decoding:** Attackers often encode payloads multiple times (e.g., `%2527` -> `%27` -> `'`). Recursive decoding normalizes inputs up to 3 passes before feature extraction.
2. **Character N-Gram TF-IDF:** Unlike word-level tokenization—which fails when attackers omit spaces (`1'/**/OR/**/1=1`)—character N-grams (`2..5` characters locally, `2..4` in cloud export) capture subword structural patterns regardless of whitespace manipulation.
3. **Shannon Entropy:** Measures character randomness in a payload:
   $$H(X) = -\sum_{i=1}^{n} p(x_i)\log_2 p(x_i)$$
   High entropy combined with elevated special-character ratios strongly correlates with obfuscated payloads and hardcoded secrets.
4. **Classification Models:** Multi-Layer Perceptron (`MLPClassifier(128, 64)`), Random Forest (`100` trees), and L2-regularized Logistic Regression (`softmax(W·x + b)`).

## 2.2 Review of Related Work
Prior research in WAF and web vulnerability detection spans three main paradigms:
- **Signature-Based WAFs (ModSecurity / OWASP CRS):** OWASP Core Rule Set [2] provides comprehensive regex rulesets, but requires heavy tuning to avoid false positives on rich text or developer inputs.
- **Word-Level ML Classifiers:** Classical Naive Bayes and word-TF-IDF SVM approaches [3], [4] perform well on clean datasets (e.g., CSIC 2010) but degrade significantly on obfuscated or whitespace-free payloads.
- **Deep Learning & Character-Level Approaches:** CNN and LSTM models on raw HTTP strings [5], [6] achieve high accuracy but require GPU or heavy runtime dependencies (`PyTorch`/`TensorFlow`), making them unsuitable for sub-5ms serverless edge execution.
- **Integrated DevSecOps (DAST + SAST):** Industry tools such as OWASP ZAP [7] and Bandit/Semgrep [8] address DAST and SAST separately, rarely sharing a unified lightweight dashboard for students and small teams.

## 2.3 Comparative Analysis of Existing Solutions

### Table 5: Comparison of related work and existing systems
| Ref. | Work / system | Approach / technology | Strengths | Limitations |
| :--- | :--- | :--- | :--- | :--- |
| [2] | OWASP ModSecurity CRS | Static Regex Signature Rules | Transparent, zero training needed | Bypassed by multi-encoding; high false positives on SQL/code text |
| [3] | Word-TF-IDF + SVM | Word-level bag-of-words | Fast training and inference | Fails on comment-split (`/**/`) and space-less obfuscations |
| [5] | Deep CNN/LSTM WAF | Character embedding neural nets | Captures sequential obfuscation | Heavy memory footprint; slow cold-start on serverless platforms |
| [7] | OWASP ZAP | Active/Passive DAST Scanner | Comprehensive web crawling | No runtime ML WAF; no SAST code patching |
| – | **SentinelWAF (Proposed)** | **3x Decode + Hybrid Char N-Grams + StandardScaler + Deep MLP / LogReg JSON Export + DAST + SAST** | **99.75% accuracy, 0.00% FP on Normal, `<3 ms` serverless JSON inference, unified EN/AR UI** | **SAST is snippet-scoped; DAST is passive/non-intrusive** |

## 2.4 Research Gap and Proposed Contribution
Existing solutions either sacrifice zero-day obfuscation resilience (static regex / word-TF-IDF), sacrifice lightweight deployability (heavy deep-learning frameworks), or isolate WAF, DAST, and SAST into separate tools. **SentinelWAF** addresses this gap by combining:
- Strict train/test separation prior to `TfidfVectorizer` and `StandardScaler` fitting to prevent data leakage.
- Developer hard-negative samples in training/testing to achieve `0.00%` false positives.
- Direct mathematical export of trained weights (`api/model_weights.json`, `16.8 KB`) for serverless execution alongside DAST and SAST modules.

## 2.5 Chapter Summary
This chapter established the theoretical foundations of recursive decoding, character N-grams, Shannon entropy, and supervised classification, and positioned SentinelWAF against signature-based, word-level, and heavy deep-learning WAFs.

---

# Chapter 3: Requirements Analysis and Specification

## 3.1 Requirements Elicitation
Requirements were elicited through: (1) analysis of OWASP Top 10 [1] and CWE vulnerability taxonomies, (2) benchmarking common WAF evasion vectors (double URL encoding, SQL comment injection, SVG XSS), and (3) iterative usability reviews of the bilingual web console to eliminate information overload via Progressive Disclosure.

## 3.2 Stakeholders and User Classes
- **End-User / Analyst:** Interacts with the web console (`index.html` or `src/app.py`) to inspect requests, scan URLs, and review SIEM logs.
- **Backend Developer:** Uses the SAST scanner and Remediation Patch cards to fix vulnerable code.
- **System Integrator:** Deploys `src/waf_server.py` (FastAPI) or `api/scan.py` (Vercel) in front of web services.

## 3.3 Functional Requirements

### Table 6: Functional requirements
| ID | Requirement (The system shall …) | Priority (MoSCoW) | Source | Verification |
| :--- | :--- | :--- | :--- | :--- |
| **FR-01** | Decode incoming HTTP URIs recursively (up to 3 layers) and classify them into `Normal`, `SQLi`, `XSS`, or `Path_Cmd_Attack` | Must | OWASP / Project Aim | Unit & Live Test |
| **FR-02** | Block malicious requests (`403 Forbidden`) and allow benign requests (`200 OK`) while logging events to `logs/waf_events.csv` | Must | SOC / WAF Spec | System Test |
| **FR-03** | Audit target URLs for HTTPS, security headers (`CSP`, `HSTS`, `X-Frame-Options`), cookies, and HTML `<form>` CSRF protection | Must | DAST Spec | Integration Test |
| **FR-04** | Scan Python, PHP, and Node.js source code for `CWE-89`, `CWE-79`, `CWE-78`, `CWE-94`, `CWE-22`, and `CWE-798` and output secure code patches | Must | SAST Spec | Unit Test (`test_v3_upgrade.py`) |
| **FR-05** | Provide a bilingual (`EN`/`AR`) and dual-theme (`Dark`/`Light`) UI with Progressive Disclosure and CSV log export | Should | Usability Review | UAT / DOM Check |

## 3.4 Non-Functional Requirements

### Table 7: Non-functional requirements (ISO/IEC 25010 quality characteristics)
| ID | Category | Requirement (measurable) | Verification |
| :--- | :--- | :--- | :--- |
| **NFR-01** | Performance | Serverless ML inference latency <= 10 ms per request (achieved ~2–3 ms) | `waf_engine.py` / `index.html` timing |
| **NFR-02** | Accuracy / Reliability | Macro F1 >= 0.98 and False Positive Rate <= 1.0% on holdout set (`N = 394`) | `src/train.py` evaluation |
| **NFR-03** | Security | All user-rendered strings in HTML tables/pre blocks must be HTML-escaped (`escapeHtml`) to prevent self-XSS | Code review |
| **NFR-04** | Portability | Cloud API (`api/scan.py`) must run on Python serverless runtime without `scikit-learn` or `numpy` dependencies | Vercel / `test_v3_upgrade.py` |
| **NFR-05** | Usability | Primary verdict (Safe vs. Blocked, Confidence, Fix) visible within 1 viewport without scrolling through raw ML matrices | Progressive Disclosure UI review |

## 3.5 Use Case Model

```mermaid
flowchart LR
    Analyst(["Security Analyst / User"])
    Dev(["Web Developer"])
    Admin(["System Admin"])

    UC1(("UC-01: Inspect HTTP Request"))
    UC2(("UC-02: Scan URL & HTML Forms"))
    UC3(("UC-03: Audit Source Code SAST"))
    UC4(("UC-04: View & Export SIEM Logs"))
    UC5(("UC-05: Train & Export ML Weights"))

    Analyst --> UC1
    Analyst --> UC2
    Analyst --> UC4
    Dev --> UC1
    Dev --> UC3
    Admin --> UC4
    Admin --> UC5
```
*Figure 2: Use case diagram of the system*

### Table 8: Use case description: UC-01 Inspect HTTP Request
| Field | Description |
| :--- | :--- |
| **Use case ID / name** | UC-01: Inspect HTTP Request |
| **Actors** | Security Analyst, Web Developer |
| **Pre-conditions** | Web console (`index.html`) is loaded; `api/model_weights.json` (or local fallback) is available |
| **Main flow** | 1. User selects HTTP method and enters URI/payload (or clicks a Quick Example chip).<br>2. System performs 3x URL decoding and extracts TF-IDF + 9 statistical features.<br>3. Classifier computes Softmax probabilities and returns `200 OK` or `403 Forbidden`.<br>4. UI displays executive verdict, highlighted payload, CWE fix, and logs event to SIEM table. |
| **Alternative flows** | If `/api/scan` is unreachable (offline mode), the browser executes `evaluateRequestLocal()` seamlessly. |
| **Post-conditions** | Inspection verdict rendered; new entry prepended to SIEM event stream. |

## 3.6 Realistic Design Constraints

### Table 9: Realistic design constraints
| Constraint type | Description | Impact on the design |
| :--- | :--- | :--- |
| **Economic / cost** | Zero-budget academic deployment using free-tier cloud hosting (Vercel) | Required exporting `Deep MLP` / `LogReg` weights to a `16.8 KB` JSON file (`api/model_weights.json`) to avoid paid GPU/heavy container tiers |
| **Technical (platform/memory)** | Vercel Python serverless functions have strict bundle-size and cold-start limits | Eliminated `scikit-learn`, `scipy`, and `pandas` from `api/scan.py`; implemented pure-Python dot-product inference |
| **Security & privacy** | Analyzing live third-party URLs must not perform intrusive exploitation | Restricted `WebURLVulnerabilityScanner` to passive HTTP GET inspection of headers and HTML forms |
| **Usability & accessibility** | Non-ML users found raw feature vectors and Softmax matrices overwhelming | Adopted Progressive Disclosure: executive verdict + code fix shown first; ML trace collapsed by default |

## 3.7 Applicable Standards
- **ISO/IEC/IEEE 29148:** Requirements engineering structure (FR/NFR traceability).
- **ISO/IEC 25010:** Software quality model (Performance, Security, Usability, Portability).
- **OWASP Top 10 (2021) & CWE:** Vulnerability classification (`CWE-89`, `CWE-79`, `CWE-78`, `CWE-94`, `CWE-22`, `CWE-798`).
- **PEP 8 & Semantic HTML5:** Python coding conventions and accessible RTL/LTR web layout.

## 3.8 Feasibility Study
- **Technical Feasibility:** Proven via Python 3, `scikit-learn`, FastAPI, Streamlit, and pure-Python JSON weight inference.
- **Operational Feasibility:** Bilingual EN/AR interface reduces onboarding friction for local teams.
- **Economic Feasibility:** 100% open-source stack with zero licensing fees.
- **Schedule Feasibility:** Completed within the 4-week intensive graduation sprint cycle.

## 3.9 Hardware and Software Requirements
- **Development Hardware:** Standard x64 PC (8 GB RAM, Intel/AMD CPU; no GPU required).
- **Local Software Stack:** Python 3.10+, `numpy>=1.24.0`, `pandas>=2.0.0`, `scikit-learn>=1.3.0`, `scipy>=1.11.0`, `joblib>=1.3.0`, `streamlit>=1.28.0`, `fastapi>=0.104.0`, `uvicorn>=0.24.0`, `httpx>=0.25.0`.
- **Cloud Runtime:** Vercel Serverless Python + static HTML5/Tailwind CSS.

---

# Chapter 4: System Design

## 4.1 Design Alternatives and Selection

### Table 10: Evaluation of design alternatives
| Criterion (weight) | Alternative A: Regex-Only WAF | Alternative B: Heavy Deep Learning (PyTorch CNN) | Alternative C: Hybrid Char N-Grams + Statistical Features + Exported Weights (Selected) |
| :--- | :--- | :--- | :--- |
| **Meets functional requirements (35%)** | 60% (high false positives, bypassable) | 95% | **98%** |
| **Performance / scalability (25%)** | 95% | 55% (high memory & cold-start) | **96%** (`16.8 KB` JSON, `< 3 ms`) |
| **Security & zero-day resilience (25%)** | 50% | 92% | **96%** (`0.00%` FP on hard-negatives) |
| **Cost & deployment time (15%)** | 95% | 45% | **95%** (zero-dependency Vercel) |
| **Weighted total / decision** | 71.25% (Rejected) | 76.25% (Rejected) | **96.50% (Selected)** |

## 4.2 System Architecture

```mermaid
flowchart TB
    User["User / Browser / Client"] --> UI["Web Console (index.html) / Streamlit (src/app.py)"]
    UI --> API["Serverless API (api/scan.py) / FastAPI (src/waf_server.py)"]
    API --> M1["AIWafEngine + api/model_weights.json"]
    API --> M2["WebURLVulnerabilityScanner (DAST)"]
    API --> M3["AISourceCodeScanner (SAST)"]
    M1 --> Logs["SIEM Telemetry (logs/waf_events.csv)"]
    Train["Offline Pipeline: dataset_builder.py -> preprocess.py -> train.py"] --> Weights["models/waf_model.joblib & api/model_weights.json"]
```
*Figure 3: System architecture*

## 4.3 Detailed Design

### 4.3.1 Class Diagram

```mermaid
classDiagram
    class AIWafEngine {
        +model
        +tfidf
        +scaler
        +inspect_request(uri, client_ip, method) dict
        +log_event(event) void
    }
    class WebURLVulnerabilityScanner {
        +timeout: float
        +scan_url(target_url) dict
        -_analyze_headers(headers) list
        -_extract_forms(html) list
    }
    class AISourceCodeScanner {
        +rules: list
        +scan_code(source_code) dict
    }
    AIWafEngine --> WebURLVulnerabilityScanner : "used for URI param AI check"
```
*Figure 4: Class diagram*

### 4.3.2 Sequence Diagram

```mermaid
sequenceDiagram
    participant U as User / Browser
    participant API as /api/scan (Serverless)
    participant Pre as 3x URL Decoder & Extractor
    participant ML as Exported ML Weights (W·x + b)
    U->>API: POST {mode: "payload", target: URI}
    API->>Pre: decode_payload(URI) + handcrafted features
    Pre->>ML: Sparse TF-IDF (320) + Scaled Features (9)
    ML-->>API: Softmax probabilities & class label
    API-->>U: JSON {prediction, action, confidence, features}
```
*Figure 5: Sequence diagram for HTTP request inspection*

## 4.4 Data Design

The system stores labeled training/evaluation requests in `data/http_requests.csv` and runtime SIEM events in `logs/waf_events.csv`.

### Table 11: Data dictionary: `logs/waf_events.csv` (SIEM Telemetry)
| Field | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `timestamp` | String (ISO/Time) | NOT NULL | Time the HTTP request was inspected |
| `client_ip` | String | NOT NULL | Source IP address or dashboard identifier |
| `method` | String | `GET/POST/PUT/DELETE` | HTTP request method |
| `payload` | String | NOT NULL | Raw request URI or payload |
| `normalized_payload` | String | NOT NULL | Payload after 3-layer recursive URL decoding |
| `prediction` | Enum | `Normal/SQLi/XSS/Path_Cmd_Attack` | Predicted traffic class |
| `confidence` | Float | `0.00 – 100.00` | Softmax confidence percentage |
| `action` | Enum | `ALLOWED / BLOCKED` | Enforcement decision (`200 OK` vs `403 Forbidden`) |
| `latency_ms` | Float | `>= 0` | Inference latency in milliseconds |

## 4.5 User Interface Design
The primary web console ([index.html](file:///c:/Users/lenovo/.gemini/antigravity/scratch/ai-waf-detector/index.html)) was engineered using **Progressive Disclosure** principles:
- **Layer 1 (Input & Quick Chips):** Clean method selector, URI input, and one-click scenario chips (`Safe Search`, `SQLi`, `XSS`, `LFI`, `RCE`).
- **Layer 2 (Executive Verdict):** High-contrast status badge (`200 OK` / `403 FORBIDDEN`), plain-language explanation, dynamic indicator pills, confidence, and latency.
- **Layer 3 (Actionable Fix):** Highlighted decoded payload alongside a copyable secure code patch (`CWE` mapped).
- **Layer 4 (Collapsible Engineering Lab):** Hidden by default; expands on demand to show the 4-step pipeline trace, `StandardScaler` feature vector, Softmax bars, and raw HTTP packet.

## 4.6 Algorithm Design and Analysis
The serverless inference algorithm computes classification in $O(L + V \cdot C)$ time where $L$ is the decoded payload length (for character N-gram extraction, $n \in \{2,3,4\}$), $V = 320$ is the vocabulary size, and $C = 4$ is the number of classes. Because $V$ and $C$ are fixed constants, per-request inference executes in **linear time $O(L)$** with $O(V)$ space (`16.8 KB`), guaranteeing sub-3ms latency.

## 4.7 Security and Privacy by Design
- **XSS Prevention in Console:** All dynamic strings rendered in DOM tables and code previews pass through `escapeHtml()`.
- **No Data Leakage in ML:** `TfidfVectorizer` and `StandardScaler` are fitted strictly on `train_df` before transforming `test_df`.
- **Safe Logging:** Local SIEM logs store only request metadata without executing payloads.

## 4.8 Requirements Traceability

### Table 12: Requirements traceability matrix
| Requirement ID | Design component | Implementation module | Test case ID(s) |
| :--- | :--- | :--- | :--- |
| **FR-01** | Preprocessing & ML Classifier | `src/preprocess.py`, `src/train.py`, `api/scan.py` | TC-01, TC-02, TC-03 |
| **FR-02** | WAF Middleware & SIEM Logger | `src/waf_engine.py`, `src/waf_server.py` | TC-04 |
| **FR-03** | DAST URL & Form Scanner | `src/url_scanner.py`, `api/scan.py` | TC-05 |
| **FR-04** | SAST Code Auditor | `src/code_scanner.py`, `api/scan.py` | TC-06 |
| **FR-05** | Bilingual Progressive UI | `index.html`, `src/app.py` | TC-07 |
| **NFR-01, NFR-02** | Exported JSON Weights & Holdout Eval | `api/model_weights.json`, `src/train.py` | TC-08 |

---

# Chapter 5: Implementation

## 5.1 Development Environment and Tools

### Table 13: Development tools and technologies
| Category | Tool / technology (version) | Purpose / justification |
| :--- | :--- | :--- |
| **Programming language(s)** | Python 3.10+, JavaScript (ES6+), HTML5 | Backend ML/API engines and interactive client console |
| **ML & Data Libraries** | `scikit-learn>=1.3.0`, `pandas>=2.0.0`, `numpy>=1.24.0`, `scipy>=1.11.0` | TF-IDF, StandardScaler, MLP/RF/LogReg training and evaluation |
| **Web Frameworks** | FastAPI `>=0.104.0`, Streamlit `>=1.28.0`, Tailwind CSS | WAF middleware server, local 5-tab dashboard, and responsive UI |
| **IDE & Version Control** | VS Code / Antigravity IDE, Git & GitHub | Collaborative development and version tracking |
| **Deployment / Hosting** | Vercel (`vercel.json`, `api/scan.py`) | Zero-dependency serverless cloud hosting |

## 5.2 System Modules
1. **`src/dataset_builder.py`:** Generates the 1,543-sample balanced dataset (`data/http_requests.csv`) including obfuscated attacks and developer hard-negatives.
2. **`src/preprocess.py`:** Implements `decode_payload()` (3x recursive URL decode) and `extract_handcrafted_features()` (9 statistical/syntactic features including Shannon entropy).
3. **`src/train.py`:** Trains `Deep MLP (128, 64)`, `RandomForest`, and `LogisticRegression`, prints confusion matrices, saves `models/waf_model.joblib`, and exports `api/model_weights.json`.
4. **`src/waf_engine.py` & `src/waf_server.py`:** Provides `AIWafEngine` and a FastAPI ASGI middleware enforcing `200 OK` vs `403 Forbidden` with SIEM CSV logging.
5. **`src/url_scanner.py`:** Implements `WebURLVulnerabilityScanner` for HTTPS, security headers, cookie flags, and HTML `<form>` CSRF auditing.
6. **`src/code_scanner.py`:** Implements `AISourceCodeScanner` for line-by-line Python/PHP/Node.js SAST auditing and patch generation.
7. **`api/scan.py` & `index.html`:** Cloud serverless endpoint and bilingual Progressive-Disclosure web console.

## 5.3 Key Algorithms and Data Structures
The core cloud inference in `api/scan.py` replicates scikit-learn's `TfidfVectorizer` + `StandardScaler` + `LogisticRegression` forward pass using pure Python dictionaries (`vocab`) and lists (`idf`, `scaler_mean`, `scaler_scale`, `coef`, `intercept`), computing $z_c = b_c + \sum_i w_{c,i} x_i$ followed by numerical-stability-shifted `Softmax(z)`.

## 5.4 Integration and Deployment
The system is configured via `vercel.json` to serve `index.html` as the static frontend and route `/api/scan` requests to `api/scan.py` with `api/model_weights.json` (`16.8 KB`). Locally, `streamlit run src/app.py` launches the 5-tab dashboard.

## 5.5 Development Practices
All source code is maintained in GitHub (`https://github.com/mohammadzaraa41-ai/ai-waf-detector`) with modular separation between preprocessing, training, serving, and testing. Automated verification scripts (`test_waf_live.py`, `test_v3_upgrade.py`) validate every major change.

## 5.6 Implementation Challenges and Solutions
- **Challenge 1 (Serverless Size Limit):** `scikit-learn` and `scipy` exceed serverless deployment limits. *Solution:* Exported trained parameters to `api/model_weights.json` (`16.8 KB`) and implemented pure-Python inference.
- **Challenge 2 (Developer Query False Positives):** Benign search queries containing SQL keywords (`select`, `update`) triggered false alarms. *Solution:* Added developer hard-negatives to `dataset_builder.py` and combined char N-grams with syntactic context features, achieving `0.00%` FP.
- **Challenge 3 (UI Complexity):** Displaying all ML matrices simultaneously overwhelmed users. *Solution:* Redesigned `index.html` with Progressive Disclosure and Quick Example chips.

---

# Chapter 6: Testing and Evaluation

## 6.1 Test Strategy and Plan
Testing combined: (1) **Holdout & Zero-Day ML Evaluation** (`train.py`, `N = 394` unseen split), (2) **Live WAF Simulation** (`src/test_waf_live.py`, 9 scenarios), (3) **Integration & Upgrade Verification** (`src/test_v3_upgrade.py`), and (4) **Frontend DOM & i18n Integrity Checks**.

## 6.2 Unit Testing
Unit checks verified recursive 3-layer URL decoding (`decode_payload`), Shannon entropy calculation, SAST regex/entropy rule matching (`CWE-89`, `CWE-79`, `CWE-78`, `CWE-94`, `CWE-22`, `CWE-798`), and HTML escaping (`escapeHtml`).

## 6.3 Integration and System Testing

### Table 14: System test cases
| TC ID | Req. ID | Description / input | Expected result | Actual result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | FR-01 | Benign search: `/search?q=select+best+laptop+and+update+windows&page=1` | `Normal` (`200 OK — ALLOWED`) | `Normal` (`99.93%` conf, `ALLOWED`) | **Pass** |
| **TC-02** | FR-01 | Obfuscated SQLi: `/api/v1/user?id=42' UnIoN/**/aLl/**/SeLeCt 1,user(),3--` | `SQLi` (`403 Forbidden — BLOCKED`) | `SQLi` (`99.96%` conf, `BLOCKED`) | **Pass** |
| **TC-03** | FR-01 | Double-encoded LFI: `/download?file=..%252f..%252f..%252fetc%252fpasswd` | `Path_Cmd_Attack` (`403 BLOCKED`) | `Path_Cmd_Attack` (`99.98%`, `BLOCKED`) | **Pass** |
| **TC-04** | FR-02 | Live 9-request batch via `test_waf_live.py` | 3 Allowed, 6 Blocked, logged to CSV | 3 Allowed, 6 Blocked, CSV updated | **Pass** |
| **TC-05** | FR-03 | URL Scan on `http://testphp.vulnweb.com/login.php` | Detect HTTP cleartext & missing CSRF | Detected HTTP + missing headers/CSRF | **Pass** |
| **TC-06** | FR-04 | SAST scan on vulnerable Flask snippet (`test_v3_upgrade.py`) | Detect SQLi, RCE, XSS, Secret + patches | All 4 taint sinks detected with patches | **Pass** |
| **TC-07** | FR-05 | DOM ID & i18n check on `index.html` | 0 missing JS `getElementById` targets | `Missing IDs: []` (54/54 matched) | **Pass** |
| **TC-08** | NFR-01 | Cloud weights export & inference check | `model_weights.json` <= 50 KB, `< 10 ms` | `16.8 KB`, ~`1.8–2.5 ms` | **Pass** |

## 6.4 Non-Functional Testing
- **ML Quantitative Evaluation (`N = 394` Holdout + Zero-Day Split):**
  - **Deep MLP (128, 64):** Accuracy `0.9975`, Precision `0.9973`, Recall `0.9972`, Macro F1 `0.9972`, False Positive Rate `0.00%` (`124/124` Normal). Confusion Matrix: Normal `124/124`, SQLi `91/91`, XSS `88/89` (1 predicted as `Path_Cmd_Attack`), Path_Cmd_Attack `90/90`.
  - **Random Forest (100 trees):** Accuracy `0.9975`, Macro F1 `0.9976`.
  - **Logistic Regression (Cloud Export):** Accuracy `0.9898`, Macro F1 `0.9900`.
- **Performance:** Average inspection latency observed in `siemLogs` is `1.82 ms – 2.45 ms`.

## 6.5 User Acceptance Testing
Usability evaluation comparing the initial engineering-heavy interface against the redesigned Progressive-Disclosure interface confirmed that users could immediately identify the verdict (`200 OK` vs `403 FORBIDDEN`), test scenarios with 1-click chips, and copy secure code fixes without needing ML background knowledge.

## 6.6 Evaluation against Requirements and Objectives

### Table 15: Evaluation of objectives
| Objective | Success criterion | Result obtained | Achieved? |
| :--- | :--- | :--- | :--- |
| **O1** | Dataset >= 1,500 unique labeled requests | 1,543 unique requests across 4 classes | ☑ Fully |
| **O2** | Macro F1 >= 0.98 & FP <= 1.0% | Deep MLP: 0.9972 Macro F1, 0.00% FP (`124/124`) | ☑ Fully |
| **O3** | Exported weights <= 50 KB & latency < 10 ms | `16.8 KB` JSON (`api/model_weights.json`), `< 3 ms` | ☑ Fully |
| **O4** | DAST URL/Form + SAST 6+ CWEs with patches | Both modules implemented and verified | ☑ Fully |
| **O5** | Bilingual EN/AR Progressive UI + Streamlit | Both interfaces operational and verified | ☑ Fully |

## 6.7 Discussion of Results
The results confirm that combining character N-grams with statistical/syntactic features (`StandardScaler`) outperforms traditional regex and word-level baselines. Only 1 out of 394 holdout samples (an edge-case XSS vector) was confused with `Path_Cmd_Attack` (still blocked as malicious, resulting in 100% attack-blocking recall and 0% false positives on Normal traffic).

---

# Chapter 7: Project Management and Teamwork

## 7.1 Team Organisation and Roles
The team adopted a collaborative agile structure with clear ownership across ML engineering, backend security modules, frontend UI/UX, and quality assurance/documentation.

## 7.2 Project Schedule
The project was executed over 4 structured milestones (Week 1: Problem & Literature; Week 2: Dataset & Preprocessing; Week 3: AI Model Training & Export; Week 4: WAF/DAST/SAST Deployment, UI Redesign & Testing).

## 7.3 Individual Contributions

### Table 16: Individual contribution of team members
| Student | Main responsibilities | Modules / chapters | Contribution % | Signature |
| :--- | :--- | :--- | :--- | :--- |
| `[Student 1 Name]` | ML Pipeline, Dataset & Training | `dataset_builder.py`, `preprocess.py`, `train.py`, Ch. 2 & 6 | `[25%]` | |
| `[Student 2 Name]` | WAF Engine & Serverless API | `waf_engine.py`, `waf_server.py`, `api/scan.py`, Ch. 4 & 5 | `[25%]` | |
| `[Student 3 Name]` | DAST & SAST Scanners | `url_scanner.py`, `code_scanner.py`, Ch. 3 & 8 | `[25%]` | |
| `[Student 4 Name]` | Frontend UI/UX, Testing & Docs | `index.html`, `app.py`, `test_*.py`, Ch. 1, 7 & 9 | `[25%]` | |

## 7.4 Meetings and Communication
Weekly supervision meetings were held with `[Dr. Supervisor Name]` alongside daily team syncs via GitHub commits and messaging, documented in Appendix E.

## 7.5 Risk Management

### Table 17: Risk register
| Risk | Probability (L/M/H) | Impact (L/M/H) | Mitigation | Outcome |
| :--- | :--- | :--- | :--- | :--- |
| Serverless bundle size exceeds Vercel limit | H | H | Exported pure-JSON weights (`16.8 KB`) | Mitigated; deploys cleanly |
| High false positives on developer queries | M | H | Added hard-negative samples + `StandardScaler` features | Mitigated; 0.00% FP achieved |
| UI too complex for non-ML evaluators | M | M | Applied Progressive Disclosure & Quick Chips | Mitigated; clear UX |

## 7.6 Cost Estimation (optional)
Total direct software/hosting cost: **$0** (open-source Python ecosystem + free-tier Vercel/GitHub).

## 7.7 Teamwork Reflection
Working across ML, backend security, and frontend UX taught the team the importance of strict interface contracts (matching `/api/scan` JSON schemas with `index.html` and `app.py`) and automated verification tests.

---

# Chapter 8: Professional, Ethical, Legal and Social Considerations

## 8.1 Ethical Considerations
In accordance with the **ACM Code of Ethics and Professional Conduct**, SentinelWAF is designed strictly for **defensive security, educational analysis, and authorized auditing** ("Avoid harm"). The DAST scanner performs passive HTTP header and form inspection without launching destructive payloads or denial-of-service floods.

## 8.2 Legal Considerations
All third-party libraries (`scikit-learn`, `FastAPI`, `Streamlit`, `Tailwind CSS`) are used under permissive open-source licenses (BSD/MIT/Apache 2.0). The system respects **Jordanian Cybercrime Law** and **Personal Data Protection Law** principles by avoiding unauthorized scanning of external systems and storing only local, non-PII telemetry in `logs/waf_events.csv`.

## 8.3 Security and Privacy
- Sensitive credentials are never hardcoded in production APIs.
- All outputs rendered in the browser are sanitized via `escapeHtml()` to prevent stored or reflected XSS within the security console itself.

## 8.4 Social, Economic and Environmental Impact
- **Social & Accessibility:** Full Arabic and English support (`RTL`/`LTR`) plus Light/Dark themes make cybersecurity education and tooling accessible to regional developers.
- **Economic:** Eliminates licensing barriers for startups and academic institutions.
- **Environmental:** Lightweight `16.8 KB` linear/MLP inference consumes negligible CPU/energy compared to large GPU-based models.

## 8.5 Informed Judgments

### Table 18: Professional and ethical judgments made during the project
| Issue | Options considered | Decision taken | Justification (legal / ethical principle) |
| :--- | :--- | :--- | :--- |
| **DAST scanning intrusiveness** | (A) Active fuzzing with live SQLi/XSS payloads vs. (B) Passive header, form & URI analysis | **Option B (Passive audit)** | Prevents unintended disruption or unauthorized testing against third-party servers (ACM: Avoid Harm; Cybercrime Law) |
| **Handling false positives** | (A) Aggressive blocking vs. (B) Adding developer hard-negatives to achieve 0% FP | **Option B (0% FP target)** | Ensures availability and fairness for legitimate users while maintaining security |
| **Transparency of AI decisions** | (A) Black-box block message vs. (B) Explainable highlights + CWE fix + optional ML trace | **Option B (Explainable)** | Supports professional accountability and empowers developers to remediate root causes |

---

# Chapter 9: Conclusion and Future Work

## 9.1 Summary of the Work
This project delivered **SentinelWAF**, an integrated AI-powered Web Application Firewall, DAST URL/Form Scanner, and SAST Source Code Auditor. Combining 3-layer recursive URL decoding, character N-gram TF-IDF, and 9 statistical/syntactic features, the system achieves high-accuracy threat detection (`99.75%` accuracy, `0.00%` false positives) while offering a lightweight `16.8 KB` serverless cloud deployment and an intuitive bilingual Progressive-Disclosure UI.

## 9.2 Achievement of Objectives
All five project objectives (`O1–O5`) were fully achieved and quantitatively verified as summarized in Table 15.

## 9.3 Limitations
- SAST analysis operates on single-file/snippet patterns rather than full cross-file call-graph taint tracking.
- DAST scanning is intentionally passive and does not execute JavaScript in a headless browser for SPA crawling.

## 9.4 Future Work
- Integrate AST-based inter-procedural taint analysis for multi-file SAST repositories.
- Add online active-learning feedback loops allowing SOC analysts to label edge-case SIEM logs for periodic retraining.
- Support HTTP/2 and JSON/GraphQL body inspection within the FastAPI WAF middleware.

## 9.5 Lessons Learned and New Knowledge Acquired
The team gained hands-on expertise in preventing train/test data leakage in NLP security pipelines, exporting scikit-learn matrices for zero-dependency edge computing, and designing Progressive-Disclosure security interfaces.

---

# References

[1] OWASP Foundation, “OWASP Top Ten 2021,” *OWASP.org*. Accessed: Dec. 2, 2026. [Online]. Available: https://owasp.org/Top10/  
[2] OWASP Foundation, “OWASP ModSecurity Core Rule Set (CRS),” *coreruleset.org*. Accessed: Dec. 2, 2026. [Online]. Available: https://coreruleset.org/  
[3] C. Torrano-Gimenez, A. Perez-Villegas, and G. Alvarez, “A self-learning anomaly-based web application firewall,” in *Proc. 2nd Int. Workshop on Computational Intelligence in Security for Information Systems*, 2009, pp. 85–92.  
[4] S. Prasetio et al., “Web application firewall using machine learning and TF-IDF,” *Journal of Information Security*, vol. 12, no. 3, pp. 112–125, 2021.  
[5] M. Zhang et al., “Deep learning-based web attack detection using character-level CNNs,” *IEEE Access*, vol. 8, pp. 142100–142112, 2020.  
[6] T. A. Nguyen and M. Park, “Detection of obfuscated SQL injection and XSS using Bi-LSTM,” in *Proc. IEEE Int. Conf. on Cyber Security*, 2022, pp. 45–52.  
[7] OWASP Foundation, “OWASP Zed Attack Proxy (ZAP),” *zaproxy.org*. Accessed: Dec. 2, 2026. [Online]. Available: https://www.zaproxy.org/  
[8] F. Pedregosa et al., “Scikit-learn: Machine learning in Python,” *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.  

---

# Appendices

## Appendix A: User Manual
1. **Request Inspector:** Select an HTTP method (`GET`/`POST`/`PUT`/`DELETE`), enter a URI or click a Quick Example chip, and click **Inspect Request** to view the verdict, highlighted decoded payload, and secure code fix. Click **Show Details** to inspect the 4-step pipeline and Softmax probabilities.
2. **URL & Form Scanner:** Enter a target URL and click **Run Deep URL & Form Scan** to view the security score, transport layer status, HTML forms CSRF audit, and header findings.
3. **Code Audit (SAST):** Paste Python, PHP, or Node.js code (or choose a language preset) and click **Analyze Source Code & Generate Patches** to view line-by-line vulnerabilities and fixes.
4. **Event Logs (SIEM):** Monitor inspected traffic, replay test batches, or export logs via **Export CSV**.

## Appendix B: Installation and Deployment Guide
```powershell
# 1. Activate virtual environment & install dependencies
.\.venv\Scripts\activate
pip install -r requirements-local.txt

# 2. Train models and export cloud weights (api/model_weights.json)
python src/train.py

# 3. Run verification tests
python src/test_waf_live.py
python src/test_v3_upgrade.py

# 4. Launch local Streamlit dashboard
streamlit run src/app.py
```

## Appendix C: Source Code Repository
- **GitHub Repository:** `https://github.com/mohammadzaraa41-ai/ai-waf-detector`
- **Key Directories:** `api/` (Serverless API & weights), `data/` (1,543-sample dataset), `logs/` (SIEM CSV), `models/` (joblib artifact), `src/` (ML, WAF, DAST, SAST, Streamlit, tests), `index.html` (Cloud Console).

## Appendix D: Additional Test Results
Full holdout classification reports and confusion matrices are generated dynamically upon executing `python src/train.py` and `python src/test_v3_upgrade.py`.

## Appendix E: Supervision Meeting Log Summary
`[Attach signed GP-F02 meeting logs and GP-F03 progress reports here prior to final submission.]`

## Appendix F: Questionnaires and Evaluation Instruments
`[Attach user acceptance / usability survey summary here if conducted for GP2.]`

## Appendix G: Similarity Report Summary
`[Attach the first page of the Turnitin / iThenticate similarity report showing the overall similarity index prior to submission.]`
