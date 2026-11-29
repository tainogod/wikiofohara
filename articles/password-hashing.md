# Password hashing

> **Last updated:** 2026-11-29 13:32 UTC

> **Article status:** Researched draft · **Scope:** storage and verification of human-chosen passwords · **Sources checked:** 2026-11-29 · **Technical review:** pending

**Password hashing** converts a password into a stored verifier using a password-specific, deliberately expensive one-way scheme. A verifier compares a candidate password with that record at sign-in. The goal is to make an offline attack against a stolen verifier database costly; hashing does not stop phishing, session theft, or guessing against a live login endpoint (National Institute of Standards and Technology [NIST], 2025).

## Background and terminology

A general-purpose digest such as a single SHA-256 computation is fast by design. Fast computation is useful for file integrity but gives an attacker many guesses per unit of time after a database leak. A password hashing scheme instead accepts a password, a unique salt, and work parameters, and returns a verifier that can be recomputed for comparison. A **salt** is public, random per-password input; it prevents identical passwords from producing identical stored records and frustrates reuse of precomputed tables. A server-held **pepper** is different: it is secret, should live outside the database, and adds an operational key-management problem (NIST, 2025; OWASP Foundation, n.d.).

The current NIST SP 800-63B revision requires salted password storage and recommends an approved password hashing scheme. The algorithm identifier, salt, and cost parameters need to remain available with the verifier so the service can check old records and migrate them. A password manager or passkey changes the authentication workflow, but an application that still accepts passwords must protect the verifier database (NIST, 2025).

## Mechanism

At enrollment, the service generates a fresh salt, selects work parameters that fit its capacity and threat model, computes the password verifier, and stores the result with the algorithm metadata. At login, it reads the record, recomputes with the submitted password and stored parameters, and compares the derived value without exposing the stored record to the caller. Successful login can be an opportunity to upgrade an older record: after verifying with its old parameters, recompute with a current scheme and replace it atomically (OWASP Foundation, n.d.).

```mermaid
flowchart TD
  A["Password and fresh salt"] --> B["Password hashing scheme"]
  B --> C["Store salt, cost, algorithm, verifier"]
  D["Login password"] --> E["Recompute from stored parameters"]
  C --> E
  E --> F["Compare and decide"]
```

*Figure 1. Original password-verifier lifecycle. Alt text: enrollment stores the salt and work parameters beside the verifier; login recomputes and compares. Provenance: original diagram based on NIST SP 800-63B and the OWASP Password Storage Cheat Sheet.*

## Applications and worked example

Suppose a GitHub-connected training portal stores 10,000 password accounts. Two users choose the same password. With distinct random salts, their stored verifier records differ even when the scheme and cost parameters match. If the portal later raises its cost setting, it can migrate each record after the user's next successful login; accounts that never return need a separate expiration or reset policy. This is an illustrative design, not a test of a live portal.

An operator should measure verification latency on the actual deployment hardware and under realistic concurrent sign-in load. A high cost that exhausts the server during an ordinary traffic spike can create an availability problem, while an extremely low cost weakens resistance to offline guessing. Rate limits and abuse monitoring still matter because password hashing protects the stored-verifier scenario, not the online endpoint (NIST, 2025).

## Failure modes, tradeoffs, and open questions

Reusing a salt, omitting algorithm and cost metadata, or truncating derived output can complicate validation or migration. Logging submitted passwords defeats the storage design. A database backup containing password verifiers needs the same access controls as the primary store. Weak user-selected passwords can still be recovered eventually, so breached-password screening and phishing-resistant authentication reduce risks that hashing alone cannot address (NIST, 2025).

Argon2id, scrypt, PBKDF2, and bcrypt have different resource and compatibility properties; a deployment must follow its governing standard and tested implementation rather than treating their names as interchangeable. The exact work factor is a maintained operational setting, not a timeless number to copy from an article (OWASP Foundation, n.d.).

## Operational verification

An application owner can review the storage path without learning any user's password. Inspect a test account record to confirm that the algorithm identifier, salt, and cost parameters are present and that no plaintext or reversible password field is stored. Create two test accounts with the same test password and verify that their stored records differ. Then check that a correct password succeeds, an incorrect one fails, and a migrated record still authenticates after the work factor changes. These checks require a controlled test environment; they were not executed for this article. A penetration test of the login endpoint serves a different purpose, because it examines online guessing controls rather than the resistance of a leaked verifier file. Finally, review backups, error logs, and support exports for accidental password or verifier disclosure. The security property belongs to the whole storage and operational path, not only the chosen hashing function.

## Related articles

- [Security foundations](../security/foundations.md)
- [Threat modeling](../security/threat-modeling.md)
- [Topic index](../reference/topic-index.md)

## References

National Institute of Standards and Technology. (2025). *Digital identity guidelines: Authentication and authenticator management* (NIST SP 800-63B-4). https://pages.nist.gov/800-63-4/sp800-63b.html

OWASP Foundation. (n.d.). *Password storage cheat sheet*. https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

## Editorial and verification record

NIST SP 800-63B-4 and the OWASP guidance were checked on 2026-11-29. The portal scenario and diagram are original illustrations; no password-hashing benchmark was run. Markdown and internal links were checked automatically. Independent technical review is pending.
