# Documentation artifacts: what each one needs

Loaded from [DOCUMENTATION](DOCUMENTATION.md) when an edit depends on the structure of a particular artifact. Style and product verification rules stay in that file.

## The four Diátaxis types

Use these as checks against the draft in front of you. Flag a missing element only when its absence would hurt this reader.

**Tutorial.** A guided lesson with one working result that marks a learning milestone.
- Says at the start what the learner will achieve, and lists prerequisites there, so nobody fails halfway through.
- Follows one path. Alternatives, options and configurations belong in how-to guides.
- Uses small steps, keeps explanation to what the learner needs now, and links the rest.
- Uses a setup the reader can reproduce, such as a local VM or a mock service in place of an unknown one.
- Lets the reader see the expected result at each step, so they know they are on track. When a state looks like a failure but is expected, the tutorial says so.
- Ends with a tear-down section: the quick way to delete the environment and the manual way to clean up what the tutorial created.
- Ends with a recap of what the learner did, then next steps organized by the questions readers are likely to have next ("How do I…?", "How do I debug?", "Where do I get help?", "What is…?"), each pointing to a page.
- A tour of a product's main features is a legitimate tutorial with no single end product, provided each activity stands alone and they grow slowly in complexity.

**How-to guide.** Directions for a reader who already has a goal.
- One page per task or common question. An index of how-to guides commonly starts with installation, then groups tasks in the order a user meets them across the product's lifecycle.
- States prerequisites and, where useful, how long the task takes.
- Names any alternative methods at the start and says when to choose each.
- Writes each step as goal, then imperative action, then the exact command ("To register, run: …").
- Handles subcases explicitly ("If your project has …:").
- Says how to confirm success.
- A troubleshooting guide can drop the fixed path: it starts with gathering information, offers specific actions, and leaves the choice to the reader without assuming what went wrong.

**Reference.** Facts for lookup, not for reading end to end.
- Opens with a short introduction and links to the concepts it depends on.
- Groups entries to mirror the product's architecture or the interface where the user meets them (commands, files, configuration keys, API endpoints). Orders items alphabetically within a group, so readers can scan.
- Uses one term and one format for each thing throughout.
- Prefers compact tables: name, type, default, allowed values. Shows related facts side by side, such as each supported version next to the versions it works with.
- Links each option to a how-to guide or example where one exists.
- Generated reference (API docs from code) stays faithful to the code. Edit the prose around it, never the names.

**Explanation.** Background, concepts and the reasons behind the design.
- Sets the topic in context, then builds from the general case to the product's own case, starting from something the reader already knows.
- Answers "why" questions, compares the product with alternatives, and may take a position, as long as the position is marked as one.
- Ties abstract ideas back to the product's own concepts and commands.
- Leaves out steps and reference tables, and links to them instead.
- A product pitch inside an explanation is a defect: move it out, and check each claim it makes.

## Documentation home pages

A home page (or the docs section of a README) should route a reader to the right next page fast. A common, effective order:

1. **Introduction:** what the product is, what it does, what problem it solves, who it's for.
2. **In this documentation:** a map of the whole documentation set, not a list of everything that exists. Group it by the reader's concerns, roughly: getting started (installation, first tutorial); key concepts; features; the resources and interfaces the product works with (compute, networking, storage, databases, UI); quality expectations (security, performance, accessibility); lifecycle (deployment, scaling, upgrades, maintenance); and use cases. The group names are a thinking aid and need not appear as headings.
3. **How this documentation is organized:** one line per documentation type, written for this product rather than copied as a generic definition.
4. **Project and community:** where to get help, how to contribute, governance and policies, releases.

Each section index (Tutorials, How-to guides, Reference, Explanation) opens with one or two sentences saying what that type offers in this project. A tutorials index for several parallel tutorials says why there are several (one per language or framework, say) so readers can pick theirs.

What belongs in "In this documentation" is a decision for engineering and product owners too. When the map has an obvious gap, an edit may not be enough: suggest the author raise it with them.

## Glossaries

- One glossary for the documentation set, under Reference. Definitions elsewhere link to it and are not repeated.
- Each entry is a short, factual definition. Longer conceptual material belongs in an explanation, which the entry can link.
- Entries are sorted alphabetically (in Sphinx, the `:sorted:` option of the `glossary` directive).
- Other pages link terms to their entry rather than to the glossary page (in Sphinx, `` :term:`Host` `` or `` :term:`physical machine <Host>` `` for different link text).
- Tutorials and how-to guides introduce an unfamiliar term where the reader first meets it and link the entry.
- The glossary complements the CLI, API and configuration reference; it does not replace them.

## Contributing guides and pull request templates

These are public documents that set the tone of a project for new contributors.

- Avoid hostile, defensive or punitive wording, such as ban threats or a blocking "not AI-generated" checkbox. The project wants as many people as possible to try contributing. Handling low-quality submissions is a maintainer process, documented internally.
- Prefer "by hand or with AI or other tools" over "assistive tools". Readers can take "assistive" to mean accessibility technology, which misses the AI case and seems aimed at contributors with disabilities.
- A pull request (PR) description says what was wrong or missing, why the contributor chose this approach, and how they verified it (test output, a local docs build). The template asks for the same three things.
- Ask for an issue first only for substantial changes (new features, architectural changes, major documentation updates) if the guide elsewhere welcomes contributions of every size.
- A new section added to an existing guide often repeats or contradicts its older overview (one says "always open an issue first", the other "only for major changes"). Find both and resolve them in one place.
- Fix only the part of the guide the change is about. Untouched sections with rough wording deserve their own change.

## Release notes

- List the changes that matter to users, not every commit.
- Lead each item with its impact on the reader: what they can now do, or what they must change.
- Credit the people behind a change where the project does so.
- A release note that reads like a commit log is a structural problem. Suggest grouping and cutting; do not just polish the sentences.

## Sources

- Diátaxis: https://diataxis.fr/
- Sphinx `glossary` directive: https://www.sphinx-doc.org/en/master/usage/restructuredtext/directives.html#glossary
