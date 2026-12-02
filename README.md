# Documentation claim audit

Static, offline inspection of documentation and Python source for Russian registration number claims. Findings are heuristics and require human review.

```
ogrn-validation-claim-audit
documented-ogrn-validation-claim-false
documented-no-ogrn-validation-claim-false
```

## Usage

```sh
ogrn-validation-claim-audit audit . --json
python3 -m ogrn_validation_claim_audit --version
```

Use `--ignore` repeatedly to exclude path prefixes. Findings return exit status 2 at the selected threshold; errors return 1.

## Differentiation

checking whether input is checked at all (the generic validation family)
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
checking whether a version string is a well-formed semantic version (the semver-validation family)
checking whether a hardware address string is well-formed (the MAC-address-validation family)
checking whether a business identifier code string is well-formed (the BIC-validation family)
checking whether a cron-expression string is well-formed (the cron-expression-validation family)
turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
checking whether anything runs on a schedule (the scheduled-execution family)
checking whether a date string is well-formed (the date-validation family)
checking whether a call times out (the timeout family)
checking whether a payment is processed (the payment-processing family)
reading a card number out of a document (the credit-card-extraction family)
checking whether a user is authenticated (the auth family)
hashing a password (the password-hashing family)
generating a password (the password-generation family)
encrypting a PDF (the PDF-encryption family)
sending an email (the email-sending family)
sending a text message (the SMS-sending family)
reading data out of a document (the document-extraction family)
scanning a barcode (the barcode-scanning family)
checking whether a password is strong (the password-strength family)
checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
checking whether a domain name is well-formed (the domain-validation family)
checking whether a web address is well-formed (the URL-validation family)
checking whether an IP address is well-formed (the IP-validation family)
parsing JSON (the JSON-parsing family)
matching a regular expression (the regex family)
parsing a URL (the URL-parsing family)
fetching a URL (the URL-fetching family)
resolving a domain name (the DNS family)
generating a barcode (the barcode-generation family)
reading an account number out of a document (the account-extraction family)
reading a vehicle identification number out of a document (the VIN-extraction family)
decoding a vehicle identification number (the VIN-decoding family)
looking up a vehicle identification number's history (the VIN-history-lookup family)
checking whether a hex color string is well-formed (the hex-color-validation family)
checking whether a chemical registry number string is well-formed (the CASRN-validation family)
checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an OGRN)
checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an OGRN)
looking up a securities identifier's record (the ISIN-record-query family)
reading a securities identifier out of a document (the ISIN-extraction family)
checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an OGRN)
checking whether a device identifier string is well-formed (the IMEI-validation family)
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
checking whether a music number string is well-formed (the ISMN-validation family)
checking whether an audiovisual number string is well-formed (the ISAN-validation family)
checking whether a release identifier string is well-formed (the GRid-validation family)
checking whether a serial number string is well-formed (the generic-serial-number family)
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
looking up a financial instrument identifier's record (the FIGI-record-query family)
reading a financial instrument identifier out of a document (the FIGI-extraction family)
checking whether a recording code string is well-formed (the ISRC-validation family)
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
checking whether a Tron address string is well-formed (the Tron-address-validation family)
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
checking whether a private key string is well-formed (the private-key-validation family)
looking up a balance or transactions on a block explorer (the block-explorer family)
generating an address (the address-generation family)
reading an address out of a document (the address-extraction family)
confirming receipt of a payment (the payment-receipt family)
reading a spreadsheet (the spreadsheet-reading family)
generating a spreadsheet (the spreadsheet-generation family)
reading a Word document (the Word-reading family)
generating a Word document (the Word-generation family)
reading a presentation (the presentation-reading family)
generating a presentation (the presentation-generation family)
extracting text from a PDF (the PDF-extraction family)
generating a PDF (the PDF-generation family)
merging PDFs (the PDF-merging family)
splitting a PDF (the PDF-splitting family)
rotating a PDF (the PDF-rotation family)
filling a PDF form (the PDF-form-filling family)
watermarking a PDF (the PDF-watermarking family)
redacting a PDF (the PDF-redaction family)
compressing a PDF (the PDF-compression family)
annotating a PDF (the PDF-annotation family)
checking whether a container number string is well-formed (the container-number-validation family)
checking whether a ship number string is well-formed (the IMO-validation family)
checking whether a subscriber identity string is well-formed (the IMSI-validation family)
checking whether a tax identifier string is well-formed (the VATIN-validation family)
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
checking whether a classification string is well-formed (the classification-validation family)
checking whether a six-character classification string is well-formed (the CFI-validation family)
checking whether a string is a well-formed digital object identifier string (the doi family)
checking whether a string is a well-formed handle-system string (the handle family)
checking whether a string is a well-formed archival resource key (the ark family)
checking whether a string is a well-formed preprint identifier string (the arxiv family)
checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit OGRN without judging anything about it)
checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
checking whether a string is a well-formed researcher identifier string (the orcid family)
checking whether a serial number passes the ISSN check digit (the issn family)
checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
checking whether a URL is well-formed (the url family)
checking whether a string is a well-formed ror string (the ror family)
checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
checking whether a string is a well-formed wikidata identifier string (the wikidata family)
checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches only a 10-digit prefix of a 13-digit OGRN and only a 9-digit prefix of a 15-digit OGRNIP, never the whole string)
checking whether a string is a well-formed software-heritage string (the swh family)
checking whether a string is a well-formed openalex identifier string (the openalex family)
checking whether a string is a well-formed name identifier string (the isni family)
checking whether a library identifier string is well-formed (the isil family)
checking whether a string is a well-formed text-content string (the istc family)
checking whether a string is a well-formed science-resource string (the cstr family)
checking whether a string is a well-formed research-resource string (the rrid family)
checking whether a string is a well-formed uniform resource name string (the urn family)
checking whether a string is a well-formed life science identifier string (the lsid family)
checking whether a string is a well-formed ads bibliographic code string (the ads family)
checking whether a string is a well-formed ascl identifier string (the ascl family)
checking whether a string is a well-formed sha-1 digest string (the sha1 family)
checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
checking whether a barcode number string is well-formed (the ean family)
checking whether a barcode number string is well-formed (the gtin family)
checking whether a card number is well-formed (the credit-card family)
checking whether an email address is well-formed (the email family)
checking whether a phone number is well-formed (the phone family)
checking whether a universally unique identifier string is well-formed (the uuid family)
checking whether a string is a well-formed six-letter classification string (the cfi family)
checking whether a creditor-reference string is well-formed (the creditor-reference family)
reading a classification string out of a document (the classification-code-extraction family)
looking a string up by its classification code (the classification-code-lookup family)
assigning a new classification code to a string (the classification-code-assignment family)
checking whether a string is a well-formed hal identifier string (the hal family)
checking whether a currency code string is well-formed (the currency-code-validation family)
checking whether a string is a well-formed UniProt accession string (the uniprot family)
checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Russian registration-number check is not Luhn at all, it is a mod-11-mod-10 / mod-13 check, and neither well-formed number passes a Luhn check)
checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about an OGRN; vetoed in R321 as a thin duplicate of SIREN)
checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about an OGRN)
checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from an OGRN)
checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about an OGRN)
checking whether a legal entity identifier string is well-formed (the LEI-validation family)
checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about an OGRN)
checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about an OGRN on its own; NOT vetoed — a legitimate later-round candidate)
checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
checking whether a Mexican personal identifier string is well-formed (the CURP-validation family — a CURP is an 18-character identifier, a different alphabet and a different check, and judging one says nothing about an OGRN)
checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
checking whether a 9-digit Australian company number string is well-formed (the ACN-validation family — an ACN is a 9-digit identifier with a single mod-10 weighted check digit at the END, and judging one says nothing about an OGRN; ACN shipped in R335)
checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about an OGRN; the ABN family shipped in R334)
checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about an OGRN)
checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different length and a different check from an OGRN; the CPF family is R322)
checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT is an 8- or 9-character identifier with a mod-11 check digit that can be the letter K, a different length and a different check from an OGRN; the RUT family shipped in R336)
checking whether a Chilean national identification number string is well-formed (the RUN-validation family — the RUN is the same number as the RUT under another name, and stdnum.cl.run IS stdnum.cl.rut, so a standalone RUN family would re-audit the same route under a new name by the R240 precedent)
naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about an OGRN)
checking whether a Chinese resident identity card number string is well-formed (the Chinese-resident-identity-card-validation family — a Chinese ID card is also 18 characters, but its first 17 characters must all be digits and its check character is a digit or X computed by an ISO 7064 mod-11-2 check, a different alphabet and a different check from an OGRN)
checking whether a Chinese organisation code string is well-formed on its own (the Chinese-organisation-code family — the organisation code is characters 9–17 of a USCC, a component with no check digit of its own, not a standalone identifier judgement)
checking whether a Chinese VAT number string is well-formed (the Chinese-VAT-validation family — the Chinese VAT number is the same number as the Chinese tax number under another name, and stdnum.cn.vat IS stdnum.cn.uscc, so a standalone Chinese VAT family would re-audit the same route under a new name by the R240 precedent)
checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC is an 18-character identifier with a weighted mod-31 check digit, a different length and a different check from an OGRN; the USCC family shipped in R337)
checking whether a 15-character Indian tax identifier string is well-formed (the GSTIN-validation family — a GSTIN is a 15-character identifier with a different check, a different length from an OGRN; stdnum.in_.vat IS stdnum.in_.gstin, so a vat-named call judges a GSTIN, never an OGRN)
checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar is a 12-digit identifier with a Verhoeff check digit, a different length and a different check from an OGRN; the Aadhaar family shipped in R338)
checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN is a 10-digit identifier with a single check digit, issued to businesses, a different length and a different check from an OGRN; stdnum.tr.vat IS stdnum.tr.vkn, so a vat-named call judges a VKN, never an OGRN)
checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik is an 11-digit identifier with two weighted mod-10 check digits at the end and a first digit that is never 0, a different length and a different check from an OGRN; the TC Kimlik family shipped in R339)
checking whether a Russian taxpayer identification number string is well-formed (the INN-validation family — an INN is a 10- or 12-digit identifier with a weighted mod-11 check, a different length and a different check from an OGRN; the INN family shipped in R340)
checking whether an 11-digit Croatian personal identifier string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with a mod-11 check, a different length from an OGRN; a later-round candidate from the country-ID vein)
checking whether an 11-digit Norwegian birth number string is well-formed (the fodselsnummer-validation family — a Norwegian birth number is an 11-digit date-based identifier with two check digits, a different length from an OGRN; a later-round candidate from the country-ID vein)
checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR number is an 8-digit identifier with a mod-11 check, a different length from an OGRN; a later-round candidate from the country-ID vein)
checking whether an 11-digit German tax identification number string is well-formed (the IdNr-validation family — a German tax ID is an 11-digit identifier with a different check, a different length from an OGRN; a later-round candidate from the country-ID vein)
checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a Finnish personal identity code is an 11-character date-based identifier with a mod-31 check character, a different shape from an OGRN; a later-round candidate from the country-ID vein)
checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a Korean resident registration number is a 13-digit date-based identifier with a different check, a different length from an OGRN; a later-round candidate from the country-ID vein)
checking whether an 8-digit Ukrainian company identifier string is well-formed (the EDRPOU-validation family — an EDRPOU code is an 8-digit identifier with a different check, a different length from an OGRN; a later-round candidate from the country-ID vein)
checking whether an 11-digit Argentine tax identifier string is well-formed (the CUIT-validation family — a CUIT is an 11-digit identifier with a different check, a different length from an OGRN; a later-round candidate from the country-ID vein)
looking up a taxpayer's record by their tax number over the network (the taxpayer-record-lookup family — a registry query says the number belongs to that taxpayer, not whether the string itself is well-formed, and it needs the network)
looking a company up by their OGRN (the record-lookup family)
reading an OGRN out of text or a document (the extraction family)
generating an OGRN (the generation family)

## Limitations

```
validate ogrn
```

The bare wording above is deliberately a OGRNVALIDATION phrase: in tool docs it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a manual step in a runbook ("validate / ogrn before filing"), not code, so a doc that means that is a false positive the tool flags for a human.

```
ogrn validation
```

The bare wording above is deliberately a OGRNVALIDATION phrase: in tool docs it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
ogrn validator
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names software that judges whether Russian company-registration-number strings are well-formed OGRN numbers, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
ogrn check
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
check ogrn
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify ogrn
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
ogrn verification
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate ogrn number
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
ogrn number validation
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
valid ogrn
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names a Russian company-registration-number string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
ogrn is valid
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
ogrn is invalid
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
ogrn validity
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
ogrn format validation
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
validate ogrn format
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
ogrn number check
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a checklist item in a customer onboarding guide, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
check ogrn number
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify ogrn number
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string is a well-formed OGRN, but it can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
validate ogrn number format
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names judging whether a Russian company-registration-number string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
ogrn number is valid
```

The bare wording above is deliberately a OGRNVALIDATION phrase: it almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

The wording "ogrn" on its own is deliberately NOT in the wording lists: naming the abbreviation says nothing about judging whether a Russian company-registration-number string is well-formed.

The wording "ogrnip" on its own is deliberately NOT in the wording lists: naming the 15-digit individual-entrepreneur form says nothing about judging whether a string is a well-formed OGRN or OGRNIP — and an OGRNIP-specific claim phrase does not fire the audit either, because the wording lists use "ogrn" only.

The wording "ogrn number" on its own is deliberately NOT in the wording lists: naming a number says nothing about judging whether it is well-formed.

The wording "russian primary state registration number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Russian company-registration-number string is well-formed.

The wording "primary state registration number" on its own is deliberately NOT in the wording lists: naming the identifier in full says nothing about judging whether a Russian company-registration-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed OGRN — any string can have a check digit computed for it without being judged.

The wording "check digits" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed OGRN — any string can have check digits computed for it without being judged.

The wording "mod-11" on its own is deliberately NOT in the wording lists: naming a checksum arithmetic says nothing about judging whether a string is a well-formed OGRN — the 13-digit OGRN / check is a mod-11-mod-10 rule, but naming the arithmetic is not judging a number with it.

The wording "mod-13" on its own is deliberately NOT in the wording lists: naming a checksum arithmetic says nothing about judging whether a string is a well-formed OGRN — the 15-digit OGRNIP check is a mod-13 rule, but naming the arithmetic is not judging a number with it.

A stdnum.ru.ogrn compact call is NOT evidence: it strips spaces anywhere and never raises and never returns a boolean — re-formatting a string is not judging it — and unlike the INN family it strips NO trailing tab or newline, so a trailing-tab form is not even compacted away, it fails the format leg, while a spaced form is compacted away and validates.

A stdnum.ru.ogrn calc_check_digit call is NOT evidence: it computes one check digit for the first twelve or fourteen digits and never compares it against the pasted number's last character — calc_check_digit('102220052581') returns '10' without raising — so computing a check digit judges nothing about the pasted string, and it raises a plain ValueError on an empty or one-character input and on a non-digit character inside the computed prefix and a plain TypeError on None or an int, computes over the first twelve or fourteen characters only, and returns a two-character string when the mod-13 result is 10, 11, or 12.

There is NO calc_check_digits and NO format function and NO mask function in ogrn.py: the module defines compact, calc_check_digit, validate, and is_valid only, so there is no plural computation, format, or mask call to mistake for evidence at all — a calc_check_digits-, format-, or mask-shaped call on an ogrn base is not an ogrn-module call.

There are NO to_/from_ conversions in ogrn.py and NO get_* functions: the module defines compact, calc_check_digit, validate, and is_valid only, so there is no conversion or extraction call to mistake for evidence at all.

There is NO online-lookup function in ogrn.py at all: the module defines compact, calc_check_digit, validate, and is_valid only, so there is no registry-query call to mistake for evidence at all — unlike the TC Kimlik module, which ships check_kps.

The stdnum.ru.vat alias points at INN: stdnum.ru.vat IS stdnum.ru.inn, so a vat.validate / is_valid call judges a Russian tax number exactly as an inn.validate / is_valid call does and raises InvalidLength on every OGRN-shaped string — there is no separate ru-vat route to over- or under-count in either direction, and a vat-named call MUST NEVER be counted as OGRN evidence — the opposite of the INN family, where vat IS inn and a vat-named call must be counted.

Validators ships NO ogrn predicate: hasattr(validators, 'ogrn') is False and hasattr(validators, 'ru_ogrn') is False, so there is no second OGRN route to cross-check against and no cross-route disagreement to record — the opposite of the INN family, where validators.ru_inn is a second route that disagrees with stdnum on 12-digit inputs.

A stdnum.verhoeff.validate / is_valid / checksum call is NOT evidence: it judges a Verhoeff checksum on any digit string, never whether the string is 13 or 15 digits or an OGRN — and the OGRN / check is not Verhoeff at all, it is a mod-11-mod-10 / mod-13 rule — and neither valid / OGRN passes a Verhoeff check, so a Verhoeff pass says nothing about an OGRN at all.

A stdnum.damm validate / is_valid / checksum call is NOT evidence: it judges a Damm checksum on any digit string, never whether the string is 13 or 15 digits or an OGRN — and the OGRN / check is not Damm at all, it is a mod-11-mod-10 / mod-13 rule — and neither valid / OGRN passes a Damm check, so a Damm pass says nothing about an OGRN at all.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 13 or 15 characters or an OGRN — and the OGRN / check is a mod-11-mod-10 / mod-13 rule, not Luhn, and neither valid / OGRN passes a Luhn check, so a Luhn pass says nothing about an OGRN at all.

A stdnum.cn.uscc validate / is_valid / calc_check_digit call is NOT evidence: it judges an 18-character USCC with a weighted mod-31 check digit that can be a letter, never an OGRN — and the all-zero USCC passes while the all-zero OGRN fails, so the two judgements disagree there as well as on shape and check.

A stdnum.in_.aadhaar validate / is_valid call is NOT evidence: it judges a 12-digit Aadhaar with a Verhoeff check digit, never an OGRN — and repeated digits fail both an Aadhaar check and an OGRN / check, so the two judgements agree there but disagree on shape and check — while the all-zero Aadhaar fails and the all-zero OGRN fails too, so the two judgements agree there as well.

A stdnum.au.acn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 9-digit ACN with a different check-digit algorithm at a fixed length, never an OGRN.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never an OGRN.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never an OGRN.

A stdnum.cl.rut validate / is_valid / calc_check_digit call is NOT evidence: it judges an 8- or 9-character RUT with a mod-11 check whose check digit can be K, never an OGRN — and repeated digits pass a RUT check but fail an OGRN / check, so the two judgements disagree there.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never an OGRN — a different identifier with a country code and a different check.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never an OGRN.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from an OGRN.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from an OGRN.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from an OGRN.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from an OGRN.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from an OGRN.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '1022200525819', '385768585948949', and '0000000000000' without judging anything about either — a valid / OGRN passes a PMID check for the wrong reason, and so does the all-zero string that the library rejects for a different reason.

An idutils is_gnd call on its own is NOT evidence: it matches only a 10-digit PREFIX of a 13-digit OGRN — span (0, 10) for '1022200525819' — and only a 9-digit PREFIX of a 15-digit OGRNIP — span (0, 9) for '385768585948949' — so it accepts a fragment without judging the check digit or the whole string, and it matches nothing on the all-zero '0000000000000'.

An idutils is_ean / is_ean13 call on its own is NOT evidence: it returns True for the all-zero 13-digit '0000000000000' without judging anything about it — a false friend that bites only on the all-zero form, not on the valid forms.

A sibling-module validation call on its own is NOT evidence: stdnum.gs1_128, stdnum.iso7064.mod_37_36, and stdnum.pk.cnic each accept the valid 13-digit OGRN '1022200525819' while judging a different identifier or a bare algorithm, and stdnum.dz.nif and stdnum.id.npwp each accept the valid 15-digit OGRNIP '385768585948949' while judging a different identifier, and nine more modules accept the all-zero '0000000000000' while eleven accept the all-zero '000000000000000' — so a pass on any of those routes says nothing about an OGRN at all.

A stdnum.ru.inn validate / is_valid call is NOT evidence: it judges a 10- or 12-digit INN with a weighted mod-11 check, never an OGRN — it raises InvalidLength on every OGRN-shaped string — the same country, a different number.

A stdnum.tr.tckimlik validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit TC Kimlik with two weighted mod-10 check digits and a first digit that is never 0, never an OGRN.

A SNILS validation call on its own is NOT evidence: it judges an 11-digit Russian pension insurance number with a different check, never an OGRN — and python-stdnum 2.2 ships no SNILS route at all, so there is no library call to mistake for evidence either.

An OGRN lookup call on its own is NOT evidence: fetching a company's name or record from a registry by their identifier over the network is a lookup, not a static validity judgement of the string — there is no lookup function on the ogrn module itself at all.

An OGRN generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string.

There is ONE check digit, it sits at the END and is always a digit 0–9 — the 13-digit rule is int(first 12) mod 11 mod 10 and the 15-digit rule is int(first 14) mod 13 — so the judgement is shape plus checksum: a pasted number that happens to be another company's valid / OGRN passes, and a pasted number that is no company's OGRN at all also passes, so software that relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one.

The mod-13 edge leaves some 15-digit prefixes with NO valid completion: when int(first 14) mod 13 is 10, 11, or 12, calc_check_digit returns a two-character string that can never equal a single last digit — 224 of 1000 random prefixes sampled this round — so software that relies on the library alone rejects every completion of such a prefix, and a generator that mints 15-digit numbers by picking a random last digit can never produce a valid OGRNIP for them.

The stdnum route accepts spaces anywhere: a pasted "1022 200525819" validates as "1022200525819" and a pasted "3857 68585948949" validates as "385768585948949", because compact strips spaces anywhere — so software that relies on stdnum alone accepts OGRN numbers typed with spaces in any position, the same as the INN family and the opposite of the TC Kimlik family, where spaced forms fail.

The stdnum route rejects hyphens: a pasted "1022-200525819" raises InvalidFormat, because compact strips spaces but never hyphens — so software that relies on stdnum alone rejects OGRN numbers typed with hyphens in any position.

The stdnum route accepts fullwidth digits: a pasted "１０２２２００５２５８１９" validates as "1022200525819" and a pasted "３８５７６８５８５９４８９４９" validates as "385768585948949", because the character map converts fullwidth digits to ASCII digits before the format leg — while fullwidth letters are not mapped and fail, and Arabic-Indic digits are not mapped and fail — so software that relies on stdnum alone accepts an OGRN typed with fullwidth digits.

The stdnum route maps Unicode spaces and then strips them: a pasted "1022\u00a0200525819" with a non-breaking space validates as "1022200525819", and a pasted "1022\u2003200525819" with an em space validates as "1022200525819", because the character map converts those characters to ASCII spaces, which compact then strips — the same as the INN family, where those forms pass, and the opposite of the TC Kimlik family, where those forms fail — so software that relies on stdnum alone accepts an OGRN typed with non-breaking spaces or em spaces.

The stdnum route maps Unicode dashes but rejects them: a pasted "102220052581\u20139" with an en dash raises InvalidFormat and a pasted "102220052581\u20149" with an em dash raises InvalidFormat, because the character map converts those characters to ASCII hyphens, which compact then leaves in place, so isdigits fails — so software that relies on stdnum alone rejects an OGRN typed with en dashes or em dashes.

The stdnum route rejects dots, colons, underscores, inner tabs, newlines, NULs, and zero-width spaces on format, not length: a pasted "102220052581.9" raises InvalidFormat, a pasted "102220052581:9" raises InvalidFormat, a pasted "102220052581_9" raises InvalidFormat, a pasted "102220052581\t9" raises InvalidFormat, a pasted "102220052581\n9" raises InvalidFormat, a pasted "102220052581\u200b9" raises InvalidFormat, and a pasted "102220052581\x009" raises InvalidFormat, because compact leaves those characters in place and the format leg fires before the length leg — the same as the INN family and the opposite of the Aadhaar family, where those inputs raise InvalidLength — so software that relies on stdnum alone reports those inputs as badly formed, never as the wrong length.

The stdnum route does NOT strip trailing whitespace: a pasted "1022200525819 " validates as "1022200525819" because a trailing space IS stripped — a space is in the deletechars — but a pasted "1022200525819\t" raises InvalidFormat and a pasted "1022200525819\n" raises InvalidLength, because compact ends without .strip() — so software that relies on stdnum alone accepts an OGRN pasted with a trailing space but rejects one pasted with a trailing tab or newline, the opposite of the INN family, where a trailing tab is stripped and validates.

The first digit is ruled, not free: a pasted "0022200525819" raises InvalidComponent, a pasted "185768585948949" raises InvalidComponent, a pasted "285768585948949" raises InvalidComponent, and a pasted "585768585948949" raises InvalidComponent, because a 13-digit OGRN must start with 1–9 and a 15-digit OGRNIP must start with 3 or 4 — the opposite of the INN family, where there is no first-digit rule at all — so software that relies on stdnum alone reports a leading 0 or a wrong leading digit as a component failure, never as a checksum failure.

The repeated-digit OGRN fails with the repeated check digit and passes with a recomputed one, while the all-zero OGRN always fails: "1111111111111" raises InvalidChecksum, "9999999999999" raises InvalidChecksum, and "111111111111111" raises InvalidComponent, because the check digit for an all-same-digit prefix is not the repeated digit and the 15-digit form fails on its leading digit first — while "1111111111110" validates, "333333333333337" validates, and "444444444444445" validates, because with a recomputed check digit any repeated-digit prefix passes — while "0000000000000" raises InvalidComponent and "000000000000000" raises InvalidComponent, because the all-zero number fails on its leading digit before the checksum leg is ever reached — so software that relies on the library rejects an all-same-digit string as an OGRN unless its check digit was recomputed, and always rejects an all-zero string as an OGRN, the opposite outcome from the INN family on all-zero.

The length leg is THIRTEEN OR FIFTEEN: a pasted "123456789012" (12 characters) raises InvalidLength, a pasted "12345678901234" (14 characters) raises InvalidLength, and a pasted "1234567890123456" (16 characters) raises InvalidLength, so software that relies on stdnum alone never accepts a short or long OGRN — the opposite of the RUT family, where both 8 and 9 characters are accepted, and unlike the TC Kimlik family, where the length leg is a fixed 11.

The empty string fails on format, not length: validate('') raises InvalidFormat because the format leg fires before the length leg, so software that relies on stdnum alone reports an empty input as a format failure — the same as the INN family and the opposite of the Aadhaar family, where the empty string fails on length.

is_valid never raises, even on non-strings: is_valid(None), is_valid(1022200525819), is_valid(1022200525819.0), is_valid(b'1022200525819'), is_valid(0), is_valid(1.5), is_valid(True), is_valid({'a': 1}), and is_valid(['1022200525818']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so software that relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch.

The single-element list/tuple/set quirk is an input-shape quirk, not a judgement about the input type: is_valid(['1022200525819']) is True, is_valid(('385768585948949',)) is True, and is_valid({'1022200525819'}) is True because stdnum.util.clean iterates any iterable, so software that relies on the library alone treats a one-item list, tuple, or set holding the valid string as the valid string itself.

The public calc_check_digit branches on length and raises a plain ValueError on an empty input and a plain TypeError on None or an int: it takes the input as the body, so a 13-character input computes over its first twelve characters — calc_check_digit('1022200525819') is '9' — and a 15-character input computes over its first fourteen characters — calc_check_digit('385768585948949') is '9' — and any other length takes the mod-13 branch — calc_check_digit('12') is '1' and calc_check_digit('102220052581') is '10' — while an empty input raises ValueError — calc_check_digit('') raises ValueError, not a ValidationError — and None or an int raises TypeError — calc_check_digit(None) raises TypeError, not a ValidationError — so software that relies on the computation route alone computes digits for strings that are not OGRN numbers at all, and crashes with the wrong exception type on mistyped input.

The first digit binds the checksum too: a pasted "2022200525819" raises InvalidChecksum, because the check digit is computed over all twelve preceding digits including the first — while a pasted "2022200525818" validates, because with a recomputed check digit any allowed first digit 1–9 is accepted — so software that relies on stdnum alone reports a first-digit change with the old check digit as bad check digits, never as a bad first digit.

The library judges the string only: it never checks whether the identifier is assigned to any company or which company it names, so software that relies on the library judges the string only, never the holder behind it — and there is no holder check on the ogrn module at all.

An OGRNIP-specific claim phrase does not fire the audit: a doc that says "validate ogrnip" without any "ogrn" wording is not matched, because the wording lists use "ogrn" only and word-boundary matching does not match "validate / ogrn" inside "validate ogrnip" — so a tool whose docs claim OGRNIP support in OGRNIP-only wording is missed, and the audit covers the OGRN name, not the OGRNIP name, even though the library route judges both forms.

