# Linux File Permissions Combine Mode Bits, Ownership, and ACL Masks

*Read effective access through process identity, path traversal, file type, and inherited ACLs before changing a shared directory or secret.*

**By Wiki of Ohara Editorial · Published 2026-12-02T00:06:53-08:00**

![Process credentials compared with file owner, group, ACL mask, and requested operation](../media/diagrams/linux-file-permissions-feature.svg)

*Figure 1. Ordinary discretionary access depends on identity and the requested operation. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial interpretation of Linux acl(5), getfacl(1), and inode(7), checked 2026-12-03; privileged overrides are outside the diagram.*

Linux file permissions govern ordinary discretionary access through numeric ownership, mode bits, and access control lists (ACLs) where supported. They decide whether a process may read or change a file, traverse a directory, or create an entry. They do not express every control on a modern system: capabilities, mandatory access control, mount settings, namespaces, and privileged processes can alter the result. This article focuses on the familiar mode and POSIX-style ACL model (Linux man-pages project, n.d.-a).

The same `rwx` letters mean different things for a file and a directory. A directory's search permission is required to traverse a known path, while its read permission permits listing names. The file's own mode cannot explain access if an ancestor directory blocks traversal. An administrator should therefore trace the full path and the process's real numeric identity before changing a target file.

The sections below explain mode notation, ACL evaluation, a fictional shared-project directory, special bits, and a verification method. The examples are conceptual unless explicitly marked as a local calculation. No production file, ACL, mount, or backup was modified for this revision. Independent Linux administration review remains pending.

## Interpret Mode Bits in Context

Each inode records an owner user ID, group ID, and mode information (Linux man-pages project, n.d.-c). The permission triplets apply to owner, group, and other. For a regular file, `r` permits reading, `w` permits changing contents, and `x` permits execution subject to other system rules. For a directory, `r` lists names, `w` permits changes to entries when combined with search permission, and `x` permits name lookup or traversal.

The octal mode `0640` means owner `rw-`, group `r--`, and other `---`; the leading zero indicates octal notation. This was checked as a numeric mapping: six is four plus two, four is read, and zero grants no bits. A symbolic mode such as `u=rw,g=r,o=` expresses the same base permissions. The number alone says nothing about ACL entries or whether a process has another route through elevated authority.

GNU `chmod` changes mode bits for authorized callers. Its symbolic `X` affects execute or search permission only for directories or files already executable, which helps avoid making every regular file in a tree executable (GNU Project, n.d.). Recursive changes still require care because symlinks, unusual files, and inherited ACLs complicate a tree. Inspect a representative sample before and after any broad operation.

## Follow the ACL Access Check

An access ACL contains base entries for owner, owning group, and other, with optional named users, named groups, and a mask. The kernel compares process credentials with the appropriate entries. The mask caps the effective permissions for named users, named groups, and the owning group; it does not cap the file owner's own entry or the other entry (Linux man-pages project, n.d.-a). A displayed `rw-` ACL entry can therefore have an effective result of only `r--`.

The exact match order matters. The owner's entry applies when the effective user ID matches the owner. A named user entry is checked before group matches; group entries combine relevant matches subject to the mask, and other applies if no earlier class matches. This is not a simple union of every visible ACL row. Read the `acl(5)` access-check algorithm when diagnosing a surprising result rather than reasoning from `ls -l` alone.

`getfacl` displays the file owner, group, access ACL, any directory default ACL, and effective-rights annotations where the mask narrows a grant (Linux man-pages project, n.d.-b). A default ACL on a directory influences newly created children; regular files do not have default ACLs. The creating program's requested mode and creation rules still affect the final child permissions. Inspect the actual child after creation instead of assuming inheritance produces identical rights every time.

![ACL entries and the effective mask show why a named user with rw text can receive only read access](../media/diagrams/linux-file-permissions-acl.svg)

*Figure 2. The mask limits named-user and group-class rights. Credit: Wiki of Ohara Editorial, original diagram. Provenance: simplified ACL example derived from the acl(5) and getfacl(1) descriptions, checked 2026-12-03; no ACL was changed.*

## Design a Shared Project Directory

Imagine a fictional directory for a `team` group. Members need to list files, create new ones, and traverse the path, while unrelated users need no access. An administrator might set group ownership, group `rwx`, and no other permissions, then set the directory's setgid bit so new entries inherit its group. A default ACL may help establish group access on new children, but it is not a substitute for checking the resulting modes.

The administrator should create a test file as an ordinary team member in an isolated environment, then inspect numeric ownership and ACLs with `stat` and `getfacl`. The test should include a team member who is not the owner, an unrelated user, and the service process that actually reads the file. A successful owner test cannot prove the group path works because the owner entry is evaluated differently. No such test was run for this article.

Troubleshoot a denial from the root of the path downward. Check search permission on every ancestor, then the target's ownership, ACL mask, process effective ID, and supplementary groups. A process can open a known filename inside a directory it cannot list if search permission is present; a visible filename does not imply that its contents are readable. If a container is involved, compare numeric IDs across the process and host view rather than relying on user names alone.

## Handle Special Bits and Operational Hazards

Setgid on a directory influences the group assigned to new children; it does not automatically guarantee that every new file has group write permission (Linux man-pages project, n.d.-c). The sticky bit on a shared writable directory limits who may remove or rename entries, as in typical temporary-directory designs. Setuid and setgid on executable files can alter the credentials of a running program and merit separate security review. These bits change the consequences of a mode without replacing the basic permission triplets.

A common repair attempt, `chmod -R 777`, exposes a tree to every local user and can create new risks while masking the original problem. Another hazard is changing the ACL mask with `chmod`, which can narrow or expand effective rights for named entries. Restore tools may also recover file data while omitting ownership or ACL metadata unless configured to preserve them. Test restoration of both content and permission metadata for important data sets.

Mode bits and ACLs are discretionary controls. They cannot prevent an authorized application from copying sensitive contents into an unsafe log or sending them elsewhere. Filesystems and mounts may implement ACLs differently, and privileged processes can have bypass capabilities. The model in this article is useful for ordinary access checks, but a complete security assessment also follows the application, mount, and mandatory policy layers.

![Troubleshooting path from process credentials through ancestor search, target ACL, and other enforcement layers](../media/diagrams/linux-file-permissions-diagnosis.svg)

*Figure 3. Check the path before changing the target mode. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original diagnostic sequence based on Linux manual pages, checked 2026-12-03; it does not claim a test result.*

## Verify the Effective Permission

For a real access issue, record the process's effective user and supplementary group IDs, each ancestor directory's search rights, the target's `stat` details, and its `getfacl` output. Test the requested operation under the actual service identity in a safe setting. Also test a prohibited operation with an identity that must remain denied. Avoid changing production permissions merely to make an error disappear before identifying the blocked boundary.

When a default ACL or setgid bit is involved, create a new file and directory as the intended writer and inspect both results. Test that an existing file and a newly created one have the intended rights. Recheck after a backup restore and after a process restart if group membership changed. Record the filesystem, mount context, utility version, and exact command output for a live investigation.

This revision checked the Linux `acl(5)`, `getfacl(1)`, and `inode(7)` manuals and the GNU Coreutils `chmod` documentation. The `0640` mapping was verified arithmetically, and article structure, links, metadata, and original SVG XML were checked locally. No permission-changing command or live filesystem access test was performed. Independent review remains open.

## What's Next?

Take one file that an application cannot access and trace the request from the process identity through every parent directory to the target ACL. Write down which entry grants or blocks the needed operation. Test a narrow correction as the real service account and confirm that unrelated users remain denied.

For shared directories, test new-file creation and backup restoration before relying on default ACLs or setgid. Permission work is complete only when the intended process can perform its task and adjacent identities cannot do more than policy allows.

## Related Articles

- [Least privilege](least-privilege.md)
- [Windows access control lists](windows-access-control-lists.md)
- [Secrets management](secrets-management.md)

## Sources and References

GNU Project. (n.d.). *chmod invocation*. GNU Coreutils Manual, version 9.11. Retrieved December 3, 2026, from https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html

Linux man-pages project. (n.d.-a). *acl(5): Access control lists*. Retrieved December 3, 2026, from https://man7.org/linux/man-pages/man5/acl.5.html

Linux man-pages project. (n.d.-b). *getfacl(1): Get file access control lists*. Retrieved December 3, 2026, from https://man7.org/linux/man-pages/man1/getfacl.1.html

Linux man-pages project. (n.d.-c). *inode(7): Index node*. Retrieved December 3, 2026, from https://man7.org/linux/man-pages/man7/inode.7.html

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
