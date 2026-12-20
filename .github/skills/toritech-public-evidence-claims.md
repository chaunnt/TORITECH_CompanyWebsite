# Skill: TORITECH Public Evidence & Honest Claim Framing

## Purpose

Help authors publish useful, persuasive AI-connectivity content even when TORITECH has not completed its own benchmark. Use credible public evidence for market context, protocol capabilities, vendor plan terms and independently published service commitments. Never convert external evidence into a TORITECH test result or use it to fill a missing internal result with an invented number.

This skill is mandatory whenever a page lacks internal performance, reliability, cost, adoption, productivity or availability measurements, or when it makes claims about AI subscriptions, fixed operating costs, automation, unattended operation or 24/7 service.

## 1. Evidence hierarchy

Prefer sources in this order:

1. Primary official documentation, specifications, pricing pages, contractual terms, product documentation, public service status and SLA pages from the provider or standards body.
2. Government publications, regulators, public procurement records and peer-reviewed research.
3. Independent research institutions and reputable technical publications with transparent methodology.
4. Reputable journalism for context only; do not use it as the sole support for technical, legal, security or pricing claims.
5. Vendor blogs, case studies and testimonials may illustrate a vendor's own claims, but must be identified as vendor-published and are not independent verification.
6. Forums, social posts and community discussions are leads for further research, not evidence for material quantitative or security claims.

Do not cite search snippets when the underlying source page can be opened. Prefer a canonical source URL. For changing terms, record the access/review date and check the source again before publication.

## 2. Separate evidence classes visibly

Every statement used in an article must be classifiable as one of:

- **TORITECH measured:** reproduced in TORITECH's own authorized test, with environment, date, sample size, method and limitations.
- **Customer-/operator-provided observation:** supplied by a customer or operator; state that it is a reported observation and do not imply independent audit.
- **Publicly documented:** directly supported by an official external source. Name the publisher and link to the exact document.
- **Independent research:** external research with its own sample, scope and methodology. Do not generalize beyond it.
- **Calculated estimate:** transparent formula and inputs, with all assumptions stated.
- **Illustrative scenario:** hypothetical example, clearly labelled as such.
- **Target / design objective:** intended outcome, not achieved performance.
- **Not measured / not verified:** omit numerical claims where they add no value; otherwise state the gap and explain what is being validated.

Never mix these categories in one chart or table without a clear label for each row/series.

## 3. What to do when TORITECH has no benchmark result

Do not leave the article empty and do not fabricate a result. Instead:

1. Explain the workflow and architecture using verified implementation facts.
2. Use official public sources to explain what the protocol, provider plan, cloud service or standard does and does not guarantee.
3. Provide a small evidence panel with source, publisher, scope, publication/update date if available, and what the source does not prove.
4. Add an explicit note: external documentation describes the provider/standard, not a TORITECH performance test.
5. Publish the internal test protocol and list the measurements still pending.
6. Omit unsupported comparisons, percentages, savings and cost-per-task claims. Do not add a “Chưa đo kiểm” banner to every paragraph; use one precise note where it matters.

A useful article can therefore explain the actual workflow, supported operations, prerequisites, permissions, exception handling and expected operational model without claiming a speedup or saving that has not been measured.

## 4. Automation claims: scope them precisely

### 4.1 “100% thay thế thao tác thủ công”

This wording is permitted only when the scope is explicit and all routine manual actions in that defined workflow have been removed and verified. State the exact workflow, system/version, action list, test coverage, date and exceptions.

Preferred wording:
- “Tự động hóa toàn bộ các bước thao tác thường lệ trong quy trình X đã tích hợp và kiểm thử.”
- “Trong phạm vi tác vụ A–B–C, AI gọi công cụ qua MCP để thực hiện thay cho việc nhân viên thao tác từng bước trên giao diện.”
- “Không cần người vận hành thao tác thường xuyên ở các bước đã tự động hóa; con người vẫn xử lý các ngoại lệ được xác định.”

Do not say “thay thế 100% nhân sự”, “không cần con người”, “tự động hóa mọi quy trình” or “100% chính xác”. A workflow may still require human authorization, exception handling, audit, quality review, account recovery or legal approval.

Before saying “100% thao tác thủ công”, verify:
- Every manual step in the declared scope is mapped to an automated operation.
- Inputs, outputs and side effects are tested.
- Session expiry, MFA/OTP, CAPTCHA, schema changes, rate limits, timeout, partial failure, duplicate submission and recovery are handled.
- Human handoff and approval boundaries are disclosed.
- Logs and independent outcome verification exist.
- No hidden manual action is required between scheduled runs.

If any routine manual step remains, say “giảm/loại bỏ các bước thao tác lặp lại đã tích hợp” rather than 100%.

### 4.2 “Sẵn sàng 24/7”

Distinguish these phrases:
- **Designed for 24/7 operation:** architecture/process is intended to run continuously, subject to dependencies, quotas, maintenance and monitoring.
- **Scheduled 24/7:** scheduler is configured for continuous operation; actual execution success still needs monitoring data.
- **Observed 24/7 availability:** only use with a stated measurement period, monitoring method, denominator, excluded maintenance and incident history.
- **SLA-backed availability:** quote the exact contracted service, tier, region, measurement window, exclusions and remedy. A cloud-provider SLA is not automatically the SLA of TORITECH's whole solution.

Preferred wording:
“Có thể cấu hình vận hành tự động 24/7; khả năng thực thi thực tế phụ thuộc vào kết nối, hệ thống nguồn, dịch vụ AI, hạn mức tài khoản và cơ chế giám sát/khôi phục.”

Never claim “uptime 100%”, “không gián đoạn” or a percentage availability based only on the fact that a scheduler or cloud service exists. End-to-end availability is bounded by the weakest required dependency and the resilience of the architecture.

## 5. Cost language: fixed infrastructure vs AI subscription vs usage billing

Never collapse all operating costs into “chi phí cố định” unless every included component is contractually fixed for the stated term and the workload stays within the included limits.

Break down total cost into:
- **Fixed/committed infrastructure:** VM/container/database/storage/network/monitoring licenses or reserved capacity billed at a fixed monthly rate, where the contract and configuration support that description.
- **AI subscription:** a recurring seat or plan fee. State provider, plan, number of seats, billing term, currency, tax treatment, included usage and applicable caps/limits.
- **Metered API/model usage:** input/output tokens, tool calls, image/audio/video processing, cached tokens, background tasks or other usage-based billing. Calculate separately using official current rates.
- **Overages/credits:** top-ups, pay-as-you-go, usage credits, throttling or additional capacity.
- **Variable dependencies:** third-party service fees, egress, storage, database growth, SMS/email/OTP, transaction fees, support and human exception handling.
- **One-time and amortized costs:** integration, deployment, security review, migration, training and maintenance.

Important:
- A consumer or team subscription does not automatically include API usage or authorize unattended server-side automation. Verify the exact provider product, terms and supported integration path.
- Official provider plans often have usage limits, fair-use restrictions, credits or separate API billing. Never infer unlimited AI work from a flat monthly subscription.
- If TORITECH uses a human-operated AI client under an individual subscription, describe that actual deployment and do not imply it is equivalent to an API contract.
- If an API is used, use the provider's official API pricing and actual usage logs; do not use subscription sticker prices as token cost.
- Cost can be “predictable within the subscription allowance” rather than “fixed” if excess usage is throttled or billed separately.

Preferred wording:
“Chi phí hạ tầng có thể được dự toán theo cấu hình/gói thuê cố định. Chi phí AI phụ thuộc mô hình tích hợp: gói subscription có phí định kỳ và hạn mức sử dụng; API thường tính theo mức sử dụng. Các khoản vượt hạn mức và dịch vụ bên thứ ba cần được tách riêng.”

## 6. Public source research procedure

For every public evidence panel:
1. Search for the primary source, not merely a vendor summary or a search snippet.
2. Open and read the exact source. Check the publication/update date and the date accessed.
3. Confirm that the source supports the precise sentence being written.
4. Record the source's scope, region, plan/version, exclusions, eligibility and limitations.
5. Use no more than the claim the source supports. A protocol spec does not prove a product implementation; a provider SLA does not prove end-to-end uptime; a subscription page does not prove a connector is permitted to automate that account.
6. If a credible source cannot be found or its scope is unclear, omit the claim.
7. Recheck changing pricing, terms, quotas, supported features and SLAs immediately before publication.

Source record template:

| Field | Required value |
|---|---|
| Claim supported | Exact sentence or fact |
| Evidence class | Publicly documented / independent research |
| Publisher | Organization |
| Source title | Exact title |
| Canonical URL | Direct source URL |
| Published/updated | Date shown by publisher, or “not stated” |
| Access checked | YYYY-MM-DD |
| Scope | Plan, product, region, version, sample or service |
| Limitations | What it does not prove |
| Article placement | Section/table/footnote |

## 7. Example of a properly bounded public evidence panel

Examples below are research starting points, not endorsements and not proof of TORITECH performance. Recheck before each publication:

- OpenAI plan and usage documentation: distinguishes included plan allowances, credits/pay-as-you-go and API-key billing. This supports explaining that subscription allowances and API billing are separate; it does not prove that any specific TORITECH workflow fits within a plan. https://learn.chatgpt.com/docs/pricing
- Anthropic Claude plan page: describes plan-specific usage limits and subscription tiers. This supports saying subscriptions have limits; it does not establish that Claude subscriptions include unlimited API automation. https://claude.com/pricing
- Anthropic API billing help: explains prepaid usage credits and separate Console/API billing. https://support.claude.com/en/articles/8977456-how-do-i-pay-for-my-claude-api-usage
- MCP specification: describes MCP as a protocol for connecting LLM applications to tools and external data; it also discusses user consent, data privacy and tool safety. This supports protocol/architecture explanations, not claims about a specific connector's correctness or business outcomes. https://modelcontextprotocol.io/specification/2025-06-18
- MCP authorization specification: documents transport-level authorization for HTTP-based MCP implementations when supported. It does not mean every MCP server automatically implements authorization. https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization
- Google Cloud Compute Engine SLA: publishes service-specific availability commitments and exclusions for covered Compute Engine configurations. It is not an end-to-end SLA for an application running on that infrastructure. https://cloud.google.com/compute/sla
- AWS shared responsibility for resilience: explains that cloud resilience is shared and customers remain responsible for workload architecture. https://docs.aws.amazon.com/wellarchitected/latest/framework/rel-shared-responsibility.html

Do not add a source merely to make the bibliography longer. If a source does not support a material claim, leave it out.

## 8. Citation and editorial style

- Link the claim directly to its source and name the publisher; do not hide all citations in a generic “References” dump.
- Distinguish “provider documents” from “independent research” and “TORITECH measured”.
- Keep source date and review date for volatile information.
- Use cautious verbs: “documents”, “offers”, “specifies”, “lists”, “supports”, “allows”, “is designed to”. Avoid “proves” unless the study actually proves the stated point.
- Avoid borrowing marketing superlatives from vendor pages.
- Never imply that a source endorses TORITECH, NOVARIACE or the integration.

## 9. Pre-publication checklist

- [ ] Each material statement has a clear evidence class.
- [ ] Public claims link to the primary source, opened and checked.
- [ ] The source scope/date/plan/version and limitations are recorded.
- [ ] External evidence is not presented as TORITECH benchmark data.
- [ ] 100% automation claims are limited to a defined, verified workflow.
- [ ] Human approvals, exceptions, OTP/CAPTCHA and recovery paths are disclosed.
- [ ] 24/7 wording distinguishes design intent, configured schedule, observed availability and SLA.
- [ ] Infrastructure, subscription, API usage, overages and one-time costs are separated.
- [ ] Subscription limits and separate API billing are checked for the exact provider/product.
- [ ] Unsupported claims have been removed rather than padded with weak sources.


## 10. Vietnamese legal reference baseline for software and data-processing articles

Every public solution article, project article and software-related case study must contain a concise section such as “Tuân thủ pháp luật và bảo vệ dữ liệu”. It must name relevant legal instruments, link to official government sources and explain that applicability depends on data, purpose, role of each party, system type and deployment. Do not claim that listing a law proves a product is compliant or certified. Do not copy a generic legal disclaimer without checking the article's actual data flows.

At minimum, screen these current/future instruments when relevant:

- Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, effective 01/01/2026. Official source: https://vanban.chinhphu.vn/?docid=214590&pageid=27160
- Nghị định số 356/2025/NĐ-CP, effective 01/01/2026, detailing implementation of the Personal Data Protection Law and replacing Nghị định 13/2023/NĐ-CP from that date. Official source: https://vanban.chinhphu.vn/?classid=1&docid=216387&pageid=27160
- Luật An ninh mạng số 116/2025/QH15, effective 01/07/2026. Official source: https://vanban.chinhphu.vn/?classid=1&docid=216499&pageid=27160. Do not cite the former Luật An ninh mạng số 24/2018/QH14 or Luật An toàn thông tin mạng số 86/2015/QH13 as the current primary law after the 2025 law's effective date; check transitional provisions where relevant.
- Luật Dữ liệu số 60/2024/QH15, effective 01/07/2025, as amended by relevant later laws. Official source: https://chinhphu.vn/?classid=1&docid=212488&pageid=27160&typegroupid=3
- Luật An ninh dữ liệu (số 39/2026/QH16), effective 01/07/2027. It has been enacted but is not yet in force as of 20/12/2026. Official text: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/12/luat39.signed.pdf. Mention it as an upcoming requirement only where relevant; do not present it as already effective.

Add other sector-specific laws where the actual workflow requires them, such as electronic transactions, health, finance, tax, public administration, telecommunications or consumer protection. Verify exact number, title, amendments and effective date from an official source before publication. Do not say every provision applies identically to every software product; describe the actual legal roles and processing activities.