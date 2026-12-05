# Windows Access Control Lists Govern Object Rights Through Ordered Security Entries

*Understand security descriptors, tokens, inheritance, and effective access before changing permissions on Windows files, services, registry keys, and other securable objects.*

**By Wiki of Ohara Editorial · Published 2026-12-03T00:06:21-08:00**

![An access request combines a token, requested rights, and a security descriptor before Windows returns an access result](../media/diagrams/windows-access-control-lists-feature.svg)

*Figure 1. A DACL is evaluated against a particular token and requested access mask, not a displayed account name alone. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of Microsoft (n.d.-a, n.d.-b); no Windows access check was run.*

A Windows access control list (ACL) is an ordered collection of access control entries (ACEs) inside an object's security descriptor. A discretionary ACL (DACL) expresses which trustees may obtain particular rights to that object. The result depends on the caller's access token, the rights requested, and the object type, so a permissions label by itself cannot establish effective access.

Files, directories, registry keys, services, processes, and other Windows objects use related security-descriptor concepts, but their meaningful rights differ. A file's ability to read data is distinct from a service's ability to change configuration. Auditing through a system ACL (SACL), mandatory integrity controls, privileges, and application policy may also affect an operation.

The most dangerous conceptual mistake is treating a null DACL as an empty one. Microsoft documents that a null or absent DACL grants broad access under the discretionary check, whereas a present DACL with no ACEs grants no rights through that list (Microsoft, n.d.-c). The diagrams here describe the decision path but do not depict a tested Windows installation.

## Identify the Descriptor, Trustee, and Requested Rights

A security descriptor records an owner and can contain a DACL and a SACL. Each DACL ACE identifies a trustee by security identifier (SID), says whether rights are allowed or denied, and stores an access mask. Names shown by an administration tool are translations of SIDs; a rename does not change the underlying identifier. The descriptor must be read from the object being examined, because a parent's intended policy need not match the child's stored entries (Microsoft, n.d.-a).

The caller brings an access token. It represents the user, enabled groups, and other security attributes relevant to that request. An administrator opening a console with a different token can observe a different result from a service process or a non-elevated session, even when the visible account appears similar. Diagnosing a denial therefore requires the actual token context, not merely the account named on the object.

The requested access mask matters as much as identity. A caller can request read data, append data, delete, change permissions, or another object-specific right, and each request may produce a different answer. Generic rights such as `GENERIC_READ` are mapped into rights suitable for the object type. Testing a successful read does not prove that the same token can change a DACL, replace a file, or reconfigure a service (Microsoft, n.d.-b).

## Follow ACE Order Without Assuming the List Is Canonical

Windows evaluates applicable ACEs against the remaining requested rights. Microsoft explains that an applicable deny ACE can deny a requested right and that allow ACEs can grant rights as evaluation proceeds (Microsoft, n.d.-b). The evaluation is more specific than the simple slogan “deny always wins”: order, applicability, requested mask, and previously granted rights all matter.

The preferred DACL order places explicit deny entries before explicit allow entries, followed by inherited entries under Microsoft's ordering rules (Microsoft, n.d.-d). Programmatically assembled or migrated descriptors may not be in the preferred order. An analyst should read the stored ACL rather than mentally reordering it or relying only on a summary in a graphical interface.

Ownership and privileges complicate a purely ACE-based explanation. They may make security-descriptor operations possible even when a simple file-data permission review suggests otherwise. A SACL, by contrast, specifies audit behavior and does not serve as the ordinary DACL allow list. Record these mechanisms separately so an incident report does not attribute an administrative recovery action or audit event to a DACL entry alone (Microsoft, n.d.-a).

![The ordered DACL distinguishes explicit deny and allow entries from inherited entries while checking a particular access mask](../media/diagrams/windows-access-control-lists-order.svg)

*Figure 2. Entry order is part of a DACL's meaning; this is a conceptual sequence, not a universal permissions recipe. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Microsoft (n.d.-b, n.d.-d); no ACE ordering experiment was performed.*

## Trace Inheritance Across a File or Object Tree

Inheritance lets a container pass eligible ACEs to child objects according to inheritance flags. It helps keep a directory tree manageable, but it does not mean all descendants have identical permissions. A child may carry explicit entries, protected inheritance settings, or inherited entries from a different ancestry after an administrative operation. Microsoft documents inheritance rules for ACEs and their placement in a child's DACL (Microsoft, n.d.-e).

Imagine a hypothetical log directory under `C:\ProgramData\ExampleApp\Logs`. The service account needs to create and append records, operators need to read them, and ordinary users should not alter them. A design might assign narrow rights at the parent and allow selected entries to inherit, but the result must be inspected on a newly created log as well as the directory.

A copy, move, restore, or installer update can change the descriptor that users actually encounter. The exact behavior depends on the operation, destination, and tool, so it should be tested in that environment rather than inferred from a generic slogan about inheritance. Capture the descriptor before and after a change, then check the specific child objects that matter. A parent ACL screenshot alone is not evidence that every existing child has the intended rights.

## Diagnose Effective Access and Security Consequences

Suppose a service cannot remove an old log. A group in its token may match an explicit deny ACE for delete while a later allow entry appears to grant broad modification. Adding another allow entry without identifying the requested mask and actual token may fail to repair the operation or create an unrelated overgrant. Inspect the service process's token context, the target file and parent directory descriptors, and the requested right before proposing a change.

File rights are only one piece of service security. A principal that can change a service object or its executable path can affect what runs, even if an executable file appears protected. The service object, executable, configuration registry entries, and account rights should be reviewed together. The [Windows service security](windows-service-security.md) article discusses that wider path; this page explains the DACL component rather than treating every configuration permission as equivalent.

Null DACLs present the clearest failure mode: Microsoft warns that they permit all types of access in the discretionary layer, whereas an empty DACL denies access through ACEs (Microsoft, n.d.-c). Broad grants to a common group may similarly reach more users than intended. A restrictive change can also break software or recovery workflows if required service identities were missed. Use a staged change, precise rollback record, and operation-specific checks rather than assuming that fewer displayed checkmarks always means a safer system.

![A permission review compares the target descriptor and caller token, tests the operation, and records the resulting evidence](../media/diagrams/windows-access-control-lists-review.svg)

*Figure 3. Effective-access review ties the observed result to an object, token, right, and descriptor revision. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original review workflow informed by Microsoft (n.d.-a, n.d.-b, n.d.-e); no effective-access test was performed.*

## Verify a Permission Change Against the Intended Operation

Begin with a named object and operation. Record the object's security descriptor, owner, DACL presence, ACE order, inheritance state, and the exact right the caller needs. Record the token used to test, including the relevant group identities and whether the process is elevated. A statement such as “operators can read logs” should be tied to a test of that operation on the actual object class, not inferred from a broad role label.

Apply a candidate change in a controlled environment with a rollback path. Test a principal that should succeed and one that should fail, then inspect the resulting descriptor and relevant audit records. Repeat on newly created children if inheritance is part of the policy. These steps describe what an operator should verify; this article did not execute them, and no claimed result should be transferred to a different deployment.

Document the limits of the finding. Share permissions, application authorization, privileges, data copies, and mandatory controls can change the practical outcome beyond the DACL. A security conclusion should name the object, token, operation, Windows configuration, and time observed. Independent review is especially valuable for rights that alter configuration, ownership, or code execution paths, because a small difference in masks can have large consequences.

## What's Next?

Select one consequential object and draw its actual access path: caller token, object descriptor, requested mask, and operation result. Check whether the DACL is present, how ACEs are ordered, and which entries are inherited. Use a low-risk test environment to compare intended and observed access for two principals before changing production policy.

Then inspect the object after a child creation or configuration update and record any drift. The article's Microsoft documentation and internal links were checked, but no Windows token, descriptor, service, or access check was executed for this revision.

## Related Articles

- [Windows service security](windows-service-security.md) — service objects and configuration paths.
- [Linux file permissions](linux-file-permissions.md) — a contrasting file-rights model.
- [Least privilege](least-privilege.md) — scoping permissions to necessary operations.

## Sources and References

Microsoft. (n.d.-a). *Access control lists.* Microsoft Learn. https://learn.microsoft.com/en-us/windows/win32/secauthz/access-control-lists

Microsoft. (n.d.-b). *How AccessCheck works.* Microsoft Learn. https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object

Microsoft. (n.d.-c). *Creating a DACL.* Microsoft Learn. https://learn.microsoft.com/en-us/windows/win32/secbp/creating-a-dacl

Microsoft. (n.d.-d). *Order of ACEs in a DACL.* Microsoft Learn. https://learn.microsoft.com/en-us/windows/win32/secauthz/order-of-aces-in-a-dacl

Microsoft. (n.d.-e). *ACE inheritance rules.* Microsoft Learn. https://learn.microsoft.com/en-us/windows/win32/secauthz/ace-inheritance-rules

## About the Author

Wiki of Ohara Editorial prepared this researched draft from Microsoft's primary documentation. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
