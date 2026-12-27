# TORITECH — Legal entity verification record

**Recorded:** 27 December 2026  
**Purpose:** Correct the release audit's mistaken cross-match and establish the legal-entity source of truth for the website.

## Confirmed legal identity

- **Registered legal name:** CÔNG TY TNHH TORITECH
- **Enterprise / tax identification number:** 0317545179
- **Website:** https://toritech.vn/
- **Domain:** toritech.vn

The Founder confirms that the current Giấy chứng nhận đăng ký doanh nghiệp (GCN ĐKDN) has been checked and that the domain WHOIS information for `toritech.vn` corroborates the TORITECH company identity. The Founder also supplied this secondary public cross-reference: https://masothue.com/0317545179-cong-ty-tnhh-toritech

The MaSoThue listing is a secondary lookup, not a substitute for the current GCN ĐKDN or official business-registration record. This note records the Founder's confirmation; it does not claim that the assistant independently inspected the certificate or retrieved the WHOIS record during this change.

## Website implementation check

The release branch already contains the correct legal identity in:

- `tools/site_config.py`: `legal_name = "CÔNG TY TNHH TORITECH"`, `tax_id = "0317545179"`
- `ve-chung-toi.html`: legal-entity table and Organization / AboutPage JSON-LD
- `ho-so-nang-luc.html`: legal-entity table and Organization JSON-LD

The generated pages and shared configuration therefore do not need a company-name or MST replacement. Do not substitute another company's name, address, or tax code.

## Audit correction

A previous release note incorrectly associated MST 0317545179 with “Công ty Cổ phần Chuyển đổi Dữ liệu Số Trường An” and compared it with an unrelated listing. That cross-match was invalid and is withdrawn.

- Remove the legal-identity P0 from the website release plan.
- Do not treat the company name or MST as an outstanding publication blocker.
- Keep unrelated content-quality, legal-policy review, and evidence requirements open where they independently apply.
- Any future legal-entity change must be checked against the current GCN ĐKDN / official registry before changing the shared configuration or generated pages.
