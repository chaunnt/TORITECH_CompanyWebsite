# Skill: TORITECH Evidence, Metrics & Comparative Benchmarking

## Purpose

Make evidence and measurable outcomes a distinctive part of TORITECH's AI Connectivity story. Numbers must help customers evaluate a real workflow, not decorate a sales page.

This skill is mandatory whenever a page makes claims about speed, reliability, security, infrastructure, cost, ease of use, workforce productivity, training or AI adoption.

## 1. Non-negotiable evidence rules

- Never invent, estimate and present as measured, or extrapolate without disclosure.
- Every quantitative claim must have a source, owner, measurement date, method, sample size, scope, test conditions and limitations.
- Label values as **Measured**, **Customer-provided**, **Vendor-published**, **Calculated estimate**, **Illustrative scenario** or **Target / not yet achieved**.
- Keep measured results separate from projections, benchmarks and marketing targets.
- If no evidence exists, write “Chưa có số liệu đo kiểm” and define a benchmark plan; do not fill the gap with fabricated numbers.
- Do not generalize a result from one workflow, customer or test environment to all customers.
- Keep raw data, anonymization method and calculation workbook/logs available for internal review where permitted.

## 2. Required comparison framework

Where appropriate, compare three methods for the same task:

1. **Manual:** a human performs the workflow through the existing application.
2. **AI browser/UI operation:** an AI model navigates the website or application interface.
3. **AI via TORITECH MCP/API connectivity:** an AI model calls explicitly exposed tools through a connector/MCP server.

The comparison must use equivalent task definitions, source data, system versions, permissions, AI model/version where applicable, network conditions and success criteria. Record differences that cannot be controlled.

Do not set up a strawman: manual users may be faster for simple or exceptional tasks; browser agents may be the only feasible option for legacy systems without APIs; MCP may require integration investment and maintenance.

## 3. Core measurement dimensions

### A. Time and throughput
Measure end-to-end elapsed time (median, p90/p95), active human time, AI execution and queue time, tasks completed per hour/day, and time spent on correction, retries and approvals. Define start/end events precisely. Separate elapsed time from human labor time.

### B. Reliability and correctness
Measure task completion rate, correct completion rate against independently verified expected results, error rate by severity, retry and recovery rate, human intervention/escalation rate, and duplicate/partial/unintended action rate. A completed tool call is not necessarily a correct business outcome.

### C. Data security and governance
Do not reduce security to a single unsupported score. Describe and verify where source data resides and whether it is copied, cached, logged or transmitted; which fields are sent to the model/provider; encryption; identity; least privilege; tenant isolation; retention/deletion; audit; incident response; human approval; and provider contractual commitments.

Important distinctions:
- A well-designed MCP connector can expose only limited tools and fields; it does not inherently know the full enterprise dataset.
- Data may still be transmitted to an AI provider when a model needs it. Do not say data stays entirely in the customer's system unless architecture confirms that.
- Provider no-training commitments depend on exact service, plan, contract and configuration. Cite current official terms and date; do not generalize from consumer terms to enterprise offerings.
- “MCP doanh nghiệp” is not itself a standardized privacy certification or guarantee.

### D. Infrastructure and device efficiency
Measure client CPU, RAM, storage, browser tabs/extensions and network; server CPU/RAM, connector runtime, database/API load and concurrency; extra infrastructure/licensing/operations; and whether end users need to install software or can use an already configured AI client.

Do not claim “no installation” universally. State the deployment pattern: for example, users access a centrally configured integration without installing a separate application, if verified.

### E. Cost and economics
Calculate total cost per successfully completed task, not token cost alone. Include model input/output tokens and provider pricing; connector hosting, monitoring, maintenance and integration amortization; existing application/API costs; human setup, review, correction and exception handling; browser automation runtime; training/onboarding; and support.

For labor:
- Use an explicitly stated salary assumption in VND/month, source/date and working-hours assumption.
- Formula: hourly labor cost = monthly gross salary / productive paid hours per month.
- Show sensitivity for low/base/high salary assumptions rather than claiming one “Vietnam basic wage” applies to all roles or regions.
- Distinguish statutory regional minimum wage, role-specific salary assumption and actual customer payroll; they are not interchangeable.
- Convert to USD using a cited exchange rate and date. Keep original VND amount visible.
- Cost per successful task = total attributable cost / independently verified successful tasks.

### F. Ease of use and adoption
Measure setup time for administrators and end users separately, steps/clicks/prompts, training time to proficiency, first-time-right rate, satisfaction, new accounts/apps/extensions/desktop agents required, and onboarding support requests.

Do not claim “no setup” when an administrator must configure credentials, permissions, server deployment or AI client settings.

### G. Reduced training and internal development burden
Measure time/cost to onboard new employees, time to independent proficiency, recurring training after process changes, internal cost to build/maintain an in-house AI agent or MCP connector, required skills, engineering hours, testing, security review, hosting and maintenance, and time to integrate TORITECH connector versus build in-house on equivalent scope.

Position the benefit as **reducing the need for every business to independently design, code, secure, test and maintain its own MCP/AI integration**. Do not mock customers or imply they are incapable; explain that this is specialized engineering work that most businesses do not need to duplicate.

## 4. Benchmark protocol

Before publishing a comparison:
1. Define one concrete business task and success criteria.
2. Select representative test cases, including normal, edge and failure cases.
3. Freeze the system, dataset, permissions, model and software versions.
4. Run each method enough times to capture variability; document sample size.
5. Randomize or alternate run order where practical to reduce learning/time bias.
6. Record elapsed time, human time, tokens, infrastructure, errors, retries and interventions.
7. Independently verify the final business result.
8. Calculate median and percentile values; report sample size and uncertainty.
9. Document exclusions, failed runs and known limitations.
10. Have a reviewer reproduce the calculations before publication.

For high-impact public-sector, financial, legal or personal-data workflows, include security review and human approval requirements in the benchmark design.

## 5. Recommended evidence table

| Metric | Manual | AI browser/UI | AI via TORITECH MCP |
|---|---:|---:|---:|
| Median end-to-end time | measured | measured | measured |
| Active human time | measured | measured | measured |
| Correct completion rate | measured | measured | measured |
| Error / retry rate | measured | measured | measured |
| Human intervention rate | measured | measured | measured |
| Token / runtime cost per success | N/A or measured | measured | measured |
| Labor cost per success (VND/USD) | calculated | calculated | calculated |
| Setup / onboarding time | measured | measured | measured |
| Infrastructure footprint | measured | measured | measured |
| Security/data-flow assessment | documented | documented | documented |

Use N/A only with an explanation. Do not publish a blank table as if it were test evidence.

## 6. Cost formulas

Let S = monthly gross salary assumption (VND), H = productive paid hours per month, R = S / H = hourly labor rate (VND/hour), FX = VND per USD on the stated conversion date, C_model = model cost in VND, C_infra = attributable infrastructure and connector cost, C_setup = amortized setup/integration cost, C_review = human review/correction cost, and N_success = independently verified successful tasks.

- Labor cost = human hours × R
- Total cost per successful task = (Labor + C_model + C_infra + C_setup + C_review) / N_success
- USD cost = VND cost / FX

Show assumptions and amortization period. Do not compare one-time setup cost against recurring cost without a stated time horizon.

## 7. Safe claim patterns

Good:
- “Trong thử nghiệm gồm N hồ sơ, phương pháp MCP có thời gian trung vị X, so với Y khi thao tác thủ công; kết quả áp dụng cho quy trình và môi trường thử nghiệm được mô tả.”
- “Theo điều khoản [tên gói/dịch vụ] được kiểm tra ngày [date], nhà cung cấp cam kết [exact scope].”
- “Người dùng cuối không cần cài ứng dụng riêng trong mô hình triển khai [specific architecture]; quản trị viên vẫn cần cấu hình kết nối và phân quyền.”
- “Ước tính chi phí dựa trên mức lương giả định X VND/tháng, H giờ làm việc hữu ích và đơn giá model tại ngày D.”

Bad:
- “Nhanh hơn 10 lần” without reproducible evidence.
- “Chính xác 100%”, “bảo mật tuyệt đối”, “không dữ liệu nào rời hệ thống” without proof.
- “Miễn phí”, “không cần cài đặt”, “không cần đào tạo” without exact scope.
- “MCP luôn tốt hơn browser agent.”
- “Tiết kiệm X% chi phí nhân sự” without a baseline, sample and total-cost model.

## 8. Page publication requirements

Every published metric must include value and unit, method label, date, sample size/scope, baseline/comparator, source or calculation assumptions, and limitations.

If these details cannot fit the page, show a concise methodology note and link to a fuller benchmark report. The Content Quality Gate treats unsupported metrics as a critical failure.

## 7. When a live connector/API exists
- Prefer a reproducible benchmark on the actual implemented workflow over a hypothetical comparison, but only run it with authorized test accounts, synthetic or approved data, and explicit scope.
- Capture real MCP tool calls and corresponding REST/API calls where both interfaces support equivalent operations. Record endpoint version, MCP protocol/server version, tool name, request/response shape, timestamps, status, retries, payload size, tokens (if available), human approvals and independently verified business outcome.
- Keep credentials, bearer tokens, cookies, personal data and customer identifiers out of published logs. Publish sanitized examples and a reproducibility note.
- If no authorized environment, test account or comparable baseline is available, publish the benchmark protocol and mark results “Chưa đo kiểm”; never substitute estimates and call them measured.
- Do not compare an API/MCP path that has broader permissions or preloaded data against a manual/browser path with narrower permissions. Keep scope and success criteria equivalent.

## 9. Fair comparison design for MCP/API products (mandatory)
For an AI workflow where both MCP and a common REST API exist, do not collapse the protocol and the delivered platform into one comparator. Use five arms when technically feasible:
- A — human/manual baseline.
- B — AI via browser/UI.
- C — AI calling REST API directly.
- D — AI calling MCP backed by the same connector/backend as C.
- E — delivered platform (e.g. NOVARIACE × TORITECH) with its actual orchestration, connector and governance features enabled.
The key protocol comparison is C vs D: keep backend, connector, task, data, model, permissions and success criteria equivalent; change only the interaction/discovery interface. D vs E measures platform/orchestration value only when the additional features are explicitly listed and logged. If an arm cannot perform an equivalent operation, mark N/A and explain; never invent a strawman.
- Report both protocol-level and end-to-end business outcomes. Do not attribute connector/backend improvements to MCP itself.
- Compare identical permission scopes and data availability. Randomize or alternate run order where practical; preserve failures and disclose exclusions.

## 10. Failure scenarios and stopping rules
Include relevant cases such as normal flow, expired session, OTP handoff, CAPTCHA handoff (never bypass), changed HTML/API schema, timeout/rate limit, partial batch failure and duplicate request/idempotency. Record the failure stage, classification, retry/backoff, recovery, human time and final verified outcome.
Before validation, freeze per-step timeout, overall deadline, maximum retries and backoff policy. A pilot may inform the thresholds; do not change them mid-validation. Runs exceeding the frozen threshold count as failed or needs-human, with actual elapsed time retained. A practical starting proposal may be up to two retries with backoff, but the final threshold must reflect the target service/SLA and be documented rather than treated as universal.
For sensitive portals, use staging or authorized test accounts and synthetic/approved data. If no staging exists, obtain explicit operational/legal approval and safeguards before any production test. Never log OTPs, passwords, cookies, bearer tokens or personal identifiers.

## 11. Cost allocation and publication plan
Use:
- Hourly labor rate = stated gross monthly salary assumption (VND) / productive paid hours per month.
- Total cost per verified successful task = (labor + model/token + connector/API + infrastructure + review/recovery + amortized setup/integration) / independently verified successful tasks.
State VND assumptions, source/date for model/API prices and FX if converting, productive hours, amortization period and test horizon. Separate one-time setup from recurring operation. Count failed-run and recovery costs in the numerator; only verified successful outcomes in the denominator.
Pilot sample sizes such as 30 runs/arm and validation such as 100 runs/arm are planning defaults, not statistical guarantees. Adjust final sample size based on pilot variance, confidence needs and available resources. Publish n, date, environment, version, p50/p95, success/correctness rate, intervention rate, uncertainty, exclusions and limitations.


## 12. Public evidence when internal measurements are unavailable

Apply `.github/skills/toritech-public-evidence-claims.md` whenever TORITECH has not yet measured a claimed outcome. Public sources may explain protocol capabilities, provider plan limits, pricing models and service-specific SLAs; they must never be presented as TORITECH test results. Keep external facts, customer/operator observations, measured results, estimates and targets in separate evidence classes.

Do not leave useful content empty just because no benchmark exists: explain verified architecture and workflow, cite primary public documentation, disclose scope and limitations, publish the pending test protocol, and omit unsupported percentages or savings. The public-evidence skill governs automation wording, 24/7 availability language and fixed-vs-variable cost statements.

### Current C12 operator observation (case-specific, not a general benchmark)

An operator-reported trial described one complete C12 check covering 8 periods and one downloaded file:
- Approximately 11 seconds end-to-end.
- Approximately 2,000 tokens estimated from payload length (not provider-reported token telemetry).
- Login request approximately 5.0 seconds; C12 lookup approximately 3.2 seconds; one file download call approximately 2.9 seconds.
- One expired-session call was observed before re-login; proactive login may remove that failed call when implemented and verified.
- Email was read-only; no email was sent.
- Downloading the PDF separately with curl was reported as approximately 2.4 seconds for 687 KB and did not consume MCP tokens.

Label this **Customer-/operator-provided observation**, not independently audited. It is one observed run, token counts are estimates, timing includes the operator's stated latency adjustment, and it does not establish p50/p95, reliability, cost per successful task, 24/7 uptime or 100% automation. Do not generalize beyond this test scope.


## 13. Keep benchmark reporting on a dedicated page

All benchmark methodology, test conditions, raw or summarized results, operator observations, sample sizes, token estimates and limitations must be maintained on the dedicated public page benchmark-danh-gia-hieu-qua-mcp.html. The solution article may contain only a short explanatory paragraph and a link to that page. Do not reproduce benchmark tables, detailed comparison arms or partial measurement logs in a marketing/solution article.

As real runs accumulate, update the dedicated page with date, environment, versions, sample size, method, result, uncertainty and limitations. Keep operator-reported observations distinct from independently verified results. Do not remove earlier runs without documenting corrections or exclusions.