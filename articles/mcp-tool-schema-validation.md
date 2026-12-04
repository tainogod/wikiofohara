# MCP Tool Schema Validation Checks Contracts Before Handlers Run

*Define and test tool argument and result shapes while keeping authorization, approval, and downstream safety as separate decisions at their own boundaries.*

**By Wiki of Ohara Editorial · Published 2026-12-02T00:06:53-08:00**

![Proposed MCP tool arguments pass schema checks before authorization and handler execution](../media/diagrams/mcp-tool-schema-validation-feature.svg)

*Figure 1. Validation checks a tool contract before and after execution. Credit: Wiki of Ohara Editorial, original diagram. Provenance: MCP 2026-07-28 tools specification and TypeScript SDK guidance, checked 2026-12-04; no MCP server was run.*

Model Context Protocol (MCP) tool schema validation checks whether a proposed tool call has the argument shape advertised by its `inputSchema`. When a tool declares an `outputSchema`, it also defines the expected shape of `structuredContent` returned by the server (Model Context Protocol, 2026b). A schema can require fields, limit types, and bound values. It makes the contract inspectable, but it cannot decide whether the caller may use the tool or whether a valid value is safe.

This distinction matters when a language model supplies tool arguments. A call can be syntactically correct while targeting a repository the user cannot access. A structured result can pass its output schema while carrying stale facts or attacker-controlled prose. Validation is therefore one boundary in a chain that also includes authorization, business rules, downstream API handling, and treatment of returned content.

This article explains the contract, works through a fictional issue-listing tool, and compares the two major protocol revisions currently relevant to implementations. A small JSON Schema example was checked locally with Python `jsonschema` 4.26.0; that check is not an MCP SDK or server test. The figures are original illustrations of control placement, not measured execution traces. Independent protocol and security review remains pending.

## Define an Explicit Input Contract

An MCP tool definition includes a unique name, optional description, and an `inputSchema` that describes expected parameters. The 2026-07-28 specification says that this schema must be a valid JSON Schema object and defaults to the 2020-12 dialect when `$schema` is absent (Model Context Protocol, 2026b). A tool without parameters can use an object schema with `additionalProperties: false` to accept only an empty object. A schema that merely says `type: object` is broader because it does not forbid arbitrary properties.

For a repository issue-listing tool, the contract might require a nonempty `repository` string and allow an integer `limit` from 1 through 50. Setting `additionalProperties: false` rejects an accidental `token` field or misspelled parameter. These constraints make the interface clearer and give a validator concrete rejection conditions. They do not prove that the repository exists, that the caller can read it, or that the result should include every issue field.

Choose constraints for actual operational reasons. A bounded result count can prevent an unexpectedly large response, but the handler and backend still need rate limits, pagination, and resource controls. `minLength: 1` rules out an empty repository name but does not establish a valid repository identifier. Schema design should state what is structural and leave identity, access, and domain checks to the code that knows the authenticated principal and backend.

## Validate at the Server and Understand Version Differences

The server is the final enforcement point before a handler performs work. The 2026-07-28 MCP tools specification requires servers to validate tool inputs and implement proper access controls (Model Context Protocol, 2026b). A host may also check arguments before sending them, which improves user feedback and limits accidental calls. The server still needs its own validation because a different client could send a malformed request directly.

The TypeScript SDK's current schema-library guide gives a concrete implementation example: a registered schema validates arguments before the handler runs, and a rejected out-of-range value returns an input validation error (Model Context Protocol, n.d.). This is evidence about that documented SDK path, not a guarantee about every SDK or custom handler. The validator used by a `fromJsonSchema` wrapper is selected when that wrapper is created. Implementers should record the schema library, validator, SDK version, and protocol revision they actually deploy.

Version changes can affect assumptions about results. The 2025-11-25 specification presents `structuredContent` as a JSON object, whereas the 2026-07-28 specification permits any JSON value that matches the declared `outputSchema`, including arrays and scalar values (Model Context Protocol, 2025; Model Context Protocol, 2026b). Both revisions document optional output schemas and server-side conformity for structured results. A client built around object-only outputs may need an interoperability check before consuming a newer array result.

![Input schema checks precede server authorization, execution, and structured output checks](../media/diagrams/mcp-tool-schema-validation-path.svg)

*Figure 2. The order separates shape, authority, and result checks. Credit: Wiki of Ohara Editorial, original diagram. Provenance: MCP tool security requirements and TypeScript SDK validation guidance, checked 2026-12-04; exact error rendering varies by implementation.*

## Work Through a Bounded Issue Listing Example

Consider a fictional `list_issues` tool with an input schema requiring `repository` and permitting `limit` from 1 to 50. The JSON Schema says `repository` is a nonempty string, `limit` is an integer, and unknown fields are rejected. A call with `{"repository":"team/project","limit":20}` passes the shape check. Replacing 20 with the string `"20"`, setting 51, or adding an unrelated field fails this particular contract.

I checked those four cases locally with Python `jsonschema` version 4.26.0 using a Draft 2020-12 validator. The valid call passed; the wrong type, over-limit value, and extra property were rejected. This confirms the behavior of the illustrative schema under that library and version only. It does not show how a live MCP host, TypeScript SDK, Java SDK, or server would encode the errors or prevent side effects.

After shape validation, the server must still check that the authenticated caller can read `team/project` and that its backend credential can return only permitted fields. A host approval for one repository should bind to the exact call it sends; a later change in arguments should trigger a new decision. An issue body returned by the tool remains external content even if the surrounding `structuredContent` conforms to a schema. Treat embedded instructions as task data, not commands to invoke another tool.

## Validate Results Without Trusting Their Meaning

An optional `outputSchema` describes the structure of `structuredContent`. The 2026-07-28 specification requires a server that advertises one to return conforming structured data and recommends client-side validation too (Model Context Protocol, 2026b). For an issue-listing tool, an array schema could require each item to have an identifier and title. It could reject a response missing a title, but it cannot prove that a title is accurate or safe to follow.

Text content is different from structured content. A server may return human-readable text alongside structured data for compatibility, and the text does not automatically inherit the structured schema's constraints. Even a schema-validated string may include hostile instructions, sensitive data, or misleading context. The host should check the provenance and purpose of returned material before using it in another workflow (Model Context Protocol, 2026a).

Validation also does not replace downstream defenses. A legal string can still be unsafe when interpolated into a shell command or SQL query, used as a file path, or accepted as an arbitrary network destination. The handler must use parameterized APIs, path confinement, destination policy, and object-level authorization as appropriate. A success-shaped result can also hide a partial backend failure unless the tool contract represents that condition honestly.

![Matrix compares schema rejection, authorization denial, and valid but untrusted result text](../media/diagrams/mcp-tool-schema-validation-boundaries.svg)

*Figure 3. Shape checks cannot substitute for permission and content decisions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: MCP tools and security guidance with a fictional issue-listing case, checked 2026-12-04; no server outcome is claimed.*

## Test Contract Edges and Record Implementation Evidence

A useful test matrix includes a missing required field, wrong type, minimum and maximum values, unknown property, overlong string, and a valid-looking argument that lacks authorization. Confirm that malformed requests fail before the handler performs an effect. Add a successful case so a test suite does not pass simply because every request is denied. Test both the host's presentation of a tool and the server's actual behavior.

For structured output, deliberately return a missing required field or wrong type in a controlled test and observe the implementation's response. Compare client and server validators, especially during rolling upgrades and protocol-version changes. Check any `$ref` usage and validator-specific features against the deployed runtime, not only against a schema document. Record whether a tool schema changed name, meaning, or allowed range, because cached host decisions may no longer apply.

This revision checked the 2025-11-25 and 2026-07-28 MCP tools specifications and the current TypeScript SDK schema-library guide. The local Python validation produced the four stated outcomes; article structure, links, metadata, and SVG XML were checked separately. No MCP implementation, network endpoint, authorization policy, or downstream API was exercised. An independent technical reviewer has not signed off on the article.

## What's Next?

Start with the tool's real operation and write the narrowest practical input and output contracts that describe it. Test a small set of boundary cases with the exact validator and SDK used in deployment. Keep the schema revision with the tool definition so a later change can be reviewed and reproduced.

Then verify that authorization and backend controls reject requests that are structurally valid but not permitted. Inspect returned text and structured values as external data, especially when they could influence another tool. A passing schema check is useful evidence about shape; the remaining trust decisions need their own tests and records.

## Related Articles

- [MCP server trust model](mcp-server-trust-model.md)
- [MCP authorization](mcp-authorization.md)
- [Agent approval gates](agent-approval-gates.md)

## Sources and References

Model Context Protocol. (n.d.). *Schema libraries*. TypeScript SDK documentation. Retrieved December 4, 2026, from https://ts.sdk.modelcontextprotocol.io/v2/advanced/schema-libraries

Model Context Protocol. (2025). *Tools* (Specification version 2025-11-25). https://modelcontextprotocol.io/specification/2025-11-25/server/tools

Model Context Protocol. (2026a). *Security best practices* (2026-07-28 documentation). https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices

Model Context Protocol. (2026b). *Tools* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/server/tools

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
