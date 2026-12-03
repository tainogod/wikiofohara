# Windows access control lists

> **Last updated:** 2026-12-03 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Discretionary access checks for Windows securable objects using security descriptors and DACLs · **Sources checked:** 2026-12-03 · **Technical review:** pending

**Windows access control lists (ACLs)** are ordered sets of access control entries (ACEs) attached to securable objects through a security descriptor. A discretionary ACL (DACL) determines which users or groups may perform requested operations on an object, subject to the object's type and the caller's access token. Files, registry keys, services, processes, and other objects can use this model. This article focuses on discretionary access decisions; audit ACLs, integrity levels, privileges, and application-level policy add other layers (Microsoft, n.d.-a).

## Background and terminology

A security descriptor identifies an owner and may contain a DACL and a system ACL (SACL). An ACE names a trustee through a security identifier (SID) and specifies allowed or denied access rights. A process or thread presents an access token containing its user SID, group SIDs, and other security attributes. The requested operation is translated into an access mask appropriate to the object type. A displayed account name is a convenience; the SID and token membership are what the access check uses (Microsoft, n.d.-a, n.d.-b).

The difference between a **null DACL** and an **empty DACL** is critical. With no DACL present, ordinary discretionary access is broadly allowed. With a present DACL containing no ACEs, no discretionary rights are granted through entries. Confusing those states can turn a restrictive intent into an open object. A SACL has a different purpose: it can specify audit rules and is not the main allow-or-deny list (Microsoft, n.d.-a, n.d.-b).

## Mechanism

When a caller requests an object handle, Windows checks applicable ACEs in the DACL against the caller's token and the requested access mask. ACE order matters because a denied entry encountered for a requested right can block access before a later allow entry would grant it. Canonical order generally places explicit deny ACEs before explicit allow ACEs and inherited entries after explicit entries, but analysts should inspect the actual ACL rather than assume a file or application always stored it canonically. Microsoft describes the access-check sequence and the role of each ACE (Microsoft, n.d.-b).

```mermaid
flowchart TD
  A["Caller access token"] --> B["Requested object and rights"]
  B --> C["Evaluate DACL ACEs"]
  C --> D["Granted or denied mask"]
  D --> E["Handle or failure"]
```

*Figure 1. Original editorial diagram of a Windows discretionary access check. Alt text: Windows compares a caller's token and requested rights with the object's DACL ACEs, then grants a handle or denies the request. Provenance: created from Microsoft access-control documentation; privileges and mandatory controls are omitted.*

Rights are object-specific. A file's read-data right is not identical to the right to change its DACL or take ownership. Generic rights such as `GENERIC_READ` are mapped to object-specific rights before evaluation. A user may be able to read a file but not modify its permissions, or modify its permissions without being able to read its contents, depending on ownership and privileges. Administrative status alone is not a complete explanation of an access result because token elevation, privileges, and inherited ACEs can differ (Microsoft, n.d.-b).

Inheritance lets a container, such as a directory, pass ACEs to child objects under defined flags. It helps maintain policy across a tree, but a child can have explicit ACEs that change the effective result. Moving or copying an object can also affect inherited permissions according to the destination and operation. Therefore, a permissions review should examine the target's actual security descriptor after the operation, not just the parent directory's intended ACL.

## Applications and worked example

Consider a **hypothetical** Windows service that writes logs under `C:\ProgramData\ExampleApp\Logs`. The service account needs to create and append log files. Operators need read access, while ordinary users should not edit or remove logs. The administrator can design a DACL that grants the service account the required rights and operators read rights, while limiting broad write grants. After applying it, they should test as the service account and an ordinary user, then inspect effective access and audit events. No ACL was changed for this article.

Suppose an explicit deny ACE for a group blocks deletion, while the service account belongs to that group through nested membership. An allow ACE later in the DACL may not overcome the deny for that right. The correct diagnosis is to inspect the token's SIDs, the ACE order, and the precise requested access mask. Blindly adding another allow ACE can leave the denial in place or grant excess permissions elsewhere. A least-privilege repair adjusts the policy deliberately and retests the specific operation.

Service and registry object ACLs need the same care. A user who can change a service's executable path or start parameters may gain more power than the label “write configuration” suggests. A file ACL protecting the executable is only one part of service security. Review the service object, executable path, registry configuration, and account rights together. The related Windows service security article addresses those operational consequences in more detail.

## Failure modes, tradeoffs, and open questions

ACL complexity can hide effective access. Multiple groups, explicit and inherited ACEs, generic-right mapping, and privileges can interact. A GUI may display a simplified permission such as “Modify” that maps to several underlying rights. For a consequential object, record the SDDL or another precise representation, the token used for testing, and the access operation. Do not claim that a user “cannot access” an object after testing only one of several possible rights (Microsoft, n.d.-a, n.d.-b).

Overuse of deny ACEs can make administration brittle. A narrower allow policy and carefully scoped groups are often easier to reason about, although explicit denials have valid uses. A broad `Everyone` or `Authenticated Users` grant may expose an object far beyond the intended team. Conversely, removing inherited entries without understanding service dependencies can break updates or recovery. Test changes in a controlled environment and retain a rollback path.

Finally, a DACL is not a complete data-protection boundary. A privileged process may bypass ordinary checks, an application may copy data elsewhere, and a network share can impose additional access rules. An investigation should look at both NTFS and share permissions where applicable, plus the process token and application behavior. Independent review is needed for security-sensitive ACL designs because small differences in rights or inheritance can change the outcome substantially.

## Related articles

- [Windows service security](windows-service-security.md)
- [Linux file permissions](linux-file-permissions.md)
- [Least privilege](least-privilege.md)

## References

Microsoft. (n.d.-a). *Access control lists*. Microsoft Learn. https://learn.microsoft.com/en-us/windows/win32/secauthz/access-control-lists

Microsoft. (n.d.-b). *How AccessCheck works*. Microsoft Learn. https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object

Microsoft. (n.d.-c). *DACLs and ACEs*. Microsoft Learn. https://learn.microsoft.com/en-us/windows/win32/secauthz/dacls-and-aces

## Editorial and verification record

Microsoft's access-control references were checked on 2026-12-03. The figure and log-directory example are original. No Windows access token, DACL, or service was inspected or modified. Effective access and inheritance must be tested on the target object and operating-system version. Independent technical review is pending.
