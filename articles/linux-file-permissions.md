# Linux file permissions

> **Last updated:** 2026-12-02 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Discretionary access decisions using Linux mode bits and POSIX-style access control lists · **Sources checked:** 2026-12-02 · **Technical review:** pending

**Linux file permissions** control ordinary discretionary access to files and directories through ownership, mode bits, and, where supported, access control lists (ACLs). They answer questions such as who may read a file, change its contents, or traverse a directory. They do not by themselves describe every access decision: capabilities, mandatory access controls, mount options, namespaces, and privileged processes can change the practical result. This article focuses on interpreting and administering the familiar Unix mode and ACL model (Linux man-pages project, n.d.-a).

## Background and terminology

Every file has an owner user ID, a group ID, and permission bits for owner, group, and other. The three basic permissions are read (`r`), write (`w`), and execute or search (`x`). For a regular file, read permits reading contents, write permits changing contents, and execute permits attempting to run it. For a directory, read permits listing names, write participates in creating or removing entries, and execute permits searching or traversing by name. Directory operations often require combinations of permissions on the directory and path components; the target file's bits alone are insufficient to predict the result (Linux man-pages project, n.d.-a).

A mode such as `0640` means owner read and write, group read, and no permissions for others. The leading zero denotes octal notation. Symbolic forms such as `u=rw,g=r,o=` express the same basic intention without mental octal conversion. The `chmod` utility changes mode bits, subject to ownership and privilege rules. Its `X` symbolic permission is conditional execute/search, which can be useful when changing a directory tree without making every regular file executable (GNU Project, n.d.).

## Mechanism

The kernel evaluates the calling process's credentials against the file's owner, group, and relevant ACL entries. With only basic mode entries, an owner match uses the owner permissions; otherwise a matching group uses group permissions; otherwise the other permissions apply. ACLs add named users and groups plus an effective-rights mask. The mask limits permissions granted by named user and group entries and the owning group, but it does not limit the file owner's own entry or the other entry. This is why an ACL line may display `rw-` yet show an effective right of only `r--` (Linux man-pages project, n.d.-a, n.d.-b).

```mermaid
flowchart TD
  A["Process credentials"] --> B["Owner or ACL match"]
  B --> C["Apply relevant mask"]
  C --> D["Check requested operation"]
  D --> E["Allow or deny"]
```

*Figure 1. Original editorial summary of the discretionary access decision. Alt text: process credentials are matched to ownership or ACL entries, mask restrictions are applied, and the requested operation is allowed or denied. Provenance: created from the Linux ACL manual; this omits other Linux security mechanisms.*

An access ACL applies to the file or directory itself. A directory may also have a **default ACL**, which influences ACLs inherited by newly created child objects. A regular file cannot have a default ACL. Creation permissions are also shaped by the creating program's requested mode and the process's `umask`, so a parent directory's default ACL is not a guarantee that every child will have an identical effective mode. The correct approach is to inspect the actual result after creation (Linux man-pages project, n.d.-a, n.d.-b).

Special mode bits add important behavior. On a directory, the sticky bit restricts deletion or renaming of entries in a shared writable directory, as commonly used for temporary directories. Setgid on a directory can make new entries inherit the directory's group. Setuid and setgid on executable files affect the credentials under which a program runs and require careful review. Those bits do not change the basic meaning of `rwx`, but they can alter the security consequences of an apparently ordinary permission setting (Linux man-pages project, n.d.-c).

## Applications and worked example

For a **hypothetical** shared project directory, suppose `team` members need to list files and create new ones, while unrelated users need no access. An administrator might set the directory owner and group, apply group `rwx`, remove other permissions, and set the directory's setgid bit so new entries keep the project group. If new files need consistent group access, a default ACL may also be appropriate. The administrator should then create a test file as an ordinary group member and inspect `stat` and `getfacl` output. This is a design example, not a claim that commands were run in the wiki environment.

The `ls -l` display is a quick view, but it can conceal ACL detail. `getfacl` shows owner, group, access entries, default ACLs, and effective-rights annotations. When troubleshooting an access denial, examine each ancestor directory's search permission, the target's ACL, the process's actual user and supplementary groups, and the filesystem mount context. A person may be able to list a name without opening the file, or open a known path without being able to list its parent, because directory read and search are separate permissions (Linux man-pages project, n.d.-b).

Changing a directory tree recursively can have surprising effects. `chmod -R 777` grants every local user broad access and is rarely an appropriate repair. A more precise operation distinguishes directories from regular files, preserves required execute bits, and tests under the service account. Group membership changes may not be reflected in an already-running process's credentials. Similarly, a container process's displayed user name may not match the host kernel's effective numeric IDs. Record the numeric ownership and process context before changing permissions.

## Failure modes, tradeoffs, and open questions

Mode bits and ACLs are discretionary: an owner may be able to change them, and privileged processes can bypass ordinary checks. They are not substitutes for least privilege at the service, network, or application layer. A world-readable secret remains exposed even if the directory is obscure. Conversely, a strict file mode can still leave an application vulnerable if it copies the secret into a log or sends it to an unauthorized endpoint. Security reviews should follow the data as well as the filesystem permission.

ACL masks are a frequent source of error. An administrator may add a named-user entry and then run `chmod`, changing the mask and reducing effective access. The reverse can expand access more than expected. Backup and restore tooling may preserve data but drop ACLs or ownership unless configured to retain them. Test restoration of both contents and permission metadata. Finally, filesystem types and mount options vary; the article describes the Linux ACL and mode model, not a promise that every storage backend implements it identically (Linux man-pages project, n.d.-a).

## Related articles

- [Least privilege](least-privilege.md)
- [Windows service security](windows-service-security.md)
- [Linux and operating-system topics](../reference/topic-index.md)

## References

GNU Project. (n.d.). *chmod invocation*. GNU Coreutils Manual. https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html

Linux man-pages project. (n.d.-a). *acl(5): Access control lists*. https://man7.org/linux/man-pages/man5/acl.5.html

Linux man-pages project. (n.d.-b). *getfacl(1): Get file access control lists*. https://man7.org/linux/man-pages/man1/getfacl.1.html

Linux man-pages project. (n.d.-c). *inode(7): Index node*. https://man7.org/linux/man-pages/man7/inode.7.html

## Editorial and verification record

The Linux manual pages and GNU Coreutils manual were checked on 2026-12-02. The mode example was checked arithmetically: octal 6 is read plus write, 4 is read, and 0 grants none. No permission-changing command was run against a live system. The figure is original and intentionally leaves out mandatory access controls and privilege overrides. Independent technical review is pending.
