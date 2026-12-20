# Script packaging detail — youtube.md, comment ask, pinned comment

Detail for [script-playbook.md](script-playbook.md). Open this at packaging time: writing `youtube.md`, adding a comment ask, or drafting the pinned comment. Title rules themselves stay in the main playbook › Titles, with formulas in [script-titles-detail.md](script-titles-detail.md).

## Title and description (`youtube.md`)

- **Titles:** 3 options, ≤ 60 characters (≤ 100 hard), the payoff or the tension first, following [script-playbook.md](script-playbook.md) › Titles. Same promise as the hook's first line and the thumbnails. No clickbait the video doesn't pay off.
- **Description:** first 2 lines (shown above "…more") restate the promise with the main search phrase from the CSV, and name who it is for in that viewer's words. YouTube sorts videos by what they're about and who they're for before it shows them to anyone; a description that only teases gives it nothing to sort by. Then 3–5 lines on what's inside, the chapters, any links mentioned in the video, then the footer from `channel.md`.
- **Chapters:** from `chapters.txt` (first one at `0:00`, at least 3, each ≥ 10 s). These are estimates from word counts: **re-time them from the final edit** before publishing.
- **Tags:** 5–10, from the CSV's queries; they matter little, don't spend time on them.
- **Pinned comment:** the first comment under the video, posted from the channel and pinned. Draft three, one per type, and let the user pick (Pinned comment, below).

## Comment ask (`"commentAsk": "on"`)

Comments are an early signal: someone stopped, thought about what the video said and typed an answer, which tells YouTube the video kept them on YouTube. Most channels get none because they never ask, or ask "let me know what you think", which nobody answers.

- **One question, spoken, once**: `> COMMENT` on the line right before it, at the end of the idea it is about (after its proof, before the bridge), not in the hook, intro or outro, and never in the same section as a subscribe ask.
- **Answerable from the viewer's own experience or data**, in one line: "What's the Suggested share of your last video?", "Which of the three do you skip most: the summary, the reset or the split?". Never "what do you think?" or "thoughts?".
- **On screen too**: an `over` card on that slide (`{"type":"card","icon":"💬","title":"Comment","text":"<the question, short>"}`), at the question's first word.
- **The pinned comment repeats it**: `pinnedCommentType: "question"`, the same question in its first line.
- **A Short**: the last line of the `[PAYOFF]`, before the loop, ≤ 10 words, on screen as well; the Short's pinned comment and its TikTok and Reels captions ask the same question.

`script-stats.mjs` warns when the setting is on and there is no `> COMMENT`, when there's more than one, when the line isn't a question or is generic, when it sits in the hook, intro or outro or next to the subscribe ask, or when it isn't on screen.

## Pinned comment

The pinned comment is the first thing under the video, and the only place besides the description where a link is one tap away. It has **one job and one ask**: a question to answer, a resource to grab, the next video, or a vote. Never subscribe (the video already asks twice), never likes, and never more than one ask.

Draft one per type that fits the video, and propose the best three (packaging, SKILL.md §6):

| Type | What it does | Use it when |
| --- | --- | --- |
| `question` | asks something viewers answer from their own experience, in one line | always fits; the safe default, and the comments it brings help the video |
| `resource` | gives the thing the video promised or used (a prompt, template, checklist, repo, guide) by link | the video mentions or uses a resource, or one from channel.md › Links to offer fits |
| `next` | sends viewers to the one video or playlist that continues this one, with why | the end-screen pointer is a real, published video |
| `vote` | asks viewers to pick between two or three named options ("Reply A or B") | the video compares tools, methods or opinions |

Rules:

- **Line 1 is the whole point**: only the first two lines or so show before "Read more". Lead with the question, or with what the resource gives ("The exact prompt from 4:12, ready to copy:"), not with "Thanks for watching!".
- **Specific to this video**: name the video's idea, number or tool. "Which of the three fixes will you try first: the summary, the reset or the split?" beats "What do you think?", "Thoughts?" or "Let me know in the comments" (the checker warns on those).
- **One link at most**, and only a real one: a URL said or shown in the video, from `research.md`'s sources, or from channel.md › Links to offer. Never invent a URL, a download or a "link in bio". No link to offer → no `resource` option; say so and offer the other types.
- **Answerable in one line**: not yes/no, not an essay. Give the choices when you can.
- **Timestamps** ("at 6:40") point back into the video and must match `out/chapters.txt` or the script's real times.
- **Short**: ≤ 300 characters (YouTube allows 10,000, but nobody expands a pinned comment). In the video's language, in the narrator's voice (first person, as in the script).
- **Company or product links** follow channel.md's mention rule: a `resource` link to the channel's own product only when the video genuinely used it, said plainly ("We built this for our own support inbox:"), never a pitch.
- **Shorts**: links in Shorts comments aren't clickable, so a Short's pinned comment is a `question` or a `vote`; the Related video does the linking.

Examples:

- `question`: "Which one burns you most often: the forgotten instruction, the made-up source or the miscounted list? I'll make a video on the winner."
- `resource`: "The full prompt from 6:40, with the rubric, ready to copy: https://example.com/prompt. Tell me what it does on your own docs."
- `next`: "If the context window part clicked, this one shows what to do when a document doesn't fit at all: https://youtu.be/…"
- `vote`: "Reply A or B: A, you keep one long chat per project; B, you start a fresh chat for every task."
