# Documentation: the reader's job and usable technical truth

Load for every documentation artifact: README, documentation home page, quickstart, tutorial, how-to guide, reference, explanation, glossary, API or CLI docs, contributing guide, pull request template and release notes. Do not carry these conventions into emails, public relations, marketing, fiction or journalism.

## Which style applies

1. **The project's own documentation style guide**, when the brief, the repository or the connected knowledge base contains one. It governs spelling, capitalization, terminology and formatting for this project, within its stated scope. Record where it came from, as [PROJECT-CONTEXT](PROJECT-CONTEXT.md) describes.
2. **Otherwise, these defaults:** US English; sentence-case headings; link labels that say where the link goes; clear lists; code blocks that a reader can copy and run, with no shell prompt or stray output mixed into the commands; an abbreviation spelled out on first use, then abbreviated.

Do not import an unrelated organization's house style into a project that has its own. Terminology the project defines (a terminology table, a glossary, a product's own capitalization) beats a general preference.

## Classify the page by what the reader is doing

The [Diátaxis](https://diataxis.fr/) distinction classifies content by the reader's need, not by its technical subject:

| Reader question | Type |
|---|---|
| "I'm new; show me." | Tutorial |
| "How do I…?" | How-to guide |
| "What exactly is…? What are the options?" | Reference (a glossary is reference) |
| "Why is it like this? How does it work?" | Explanation |

If one page mixes types, edit only where the mixture blocks the reader, for example a how-to that stops for three paragraphs of design history before its first step. Suggest moving the material to the right type and linking it; do not rewrite the whole page.

## Per-artifact checks

When the edit turns on the structure of a specific artifact (a tutorial, how-to guide, reference page, explanation, home page, glossary, contributing guide, pull request template or release notes), load [DOCUMENTATION-ARTIFACTS](DOCUMENTATION-ARTIFACTS.md). Skip it for sentence-level edits.

## Verify product claims separately from style

Search the available docs and source first. For commands, flags, outputs, UI labels, API arguments, versions and expected results, use authorized evidence and [PRODUCT-VERIFICATION](PRODUCT-VERIFICATION.md). Reading the source only corroborates a claim; running it observes behavior. Label anything untested `unknown` or `not checked`. Never invent a successful command, its output or a UI screen.

## Paired decisions

**Edit, missing precondition:** the first command requires a token the page never introduces, and the linked setup notes explain how to get one. Add the shortest accurate prerequisite and link, keeping the tested spelling.

**Edit, heading:** an H2 called "Introducing The Powerful New CLI" explains a single flag. Replace it with a sentence-case heading that names the task, unless the project's own guide says otherwise.

**Leave, functional command:** a verified `curl` example is terse and correct. Don't replace it with a conceptual introduction or rename its parameters for consistency.

**Leave, style vs truth:** the actual CLI flag uses an underscore. Keep the flag even if the prose prefers hyphens; code is not rewritten as English.

**Leave, project spelling:** the project's guide specifies British English. Keep "initialise"; the US default applies only where the project has no guide.

**Edit, tutorial with no exit:** a tutorial ends on its last command. If the author agrees, add a short recap and next steps, and a tear-down section when the tutorial created VMs, containers or files.

**Leave, tour tutorial:** a tutorial walks through several unconnected features with no single end product. If each activity stands alone and they grow in complexity, it is a tour, not a broken tutorial.

**Edit, glossary drift:** a how-to defines "instance" in a paragraph, differently from the glossary. Replace the paragraph with a link to the glossary entry, and raise the conflict if the two definitions disagree on facts.

## Sources

- Diátaxis: https://diataxis.fr/
