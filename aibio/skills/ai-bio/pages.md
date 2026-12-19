# AI Bio pages

How an AI Bio’s pages are arranged and written. Read this before you suggest, write or change a page.

## Two sizes of AI Bio
- **A free AI Bio** is one page at aibio.site/[name]. It is sent by email and replaced whole on each update (“The free AI Bio page”, below).
- **A paid AI Bio is a small knowledge base**, and so is an Ownbox. Its pages live in the owner’s AI Brain, in the **Public** folder, one folder per profile (for example `Public/Jane Doe/`). Every page the owner approves is served to AI apps: each at its own address, and together in an index AI apps read (llms.txt), a list of the questions the pages answer, and an FAQ. The folder’s **Start here** page says who the profile is about, and the profile page people see is drawn from it.

Through a connector, look at what the folder already holds before you suggest anything. Write into that folder; never create a second Start here or a new top-level folder.

## Start here, one per profile
File name `Start here.md`. AI apps read it first. It holds who the subject is, the bio, the key facts and three tables.

```
---
entity_type: Person
description: The bio in one sentence, at most 160 characters.
---
# Start here: Jane Doe

The bio paragraph, in full. Always prose: never a list, a table or a heading.

- **Name:** Jane Doe
- **Role:** Founder of Glow Lab
- **Website:** https://glowlab.com
- **Based in:** Austin, Texas

## Links
| id | label | url | kind | relation | summary | order |
|---|---|---|---|---|---|---|
| glowlab | Glow Lab | https://glowlab.com | link | company | The skincare studio Jane runs. | 1 |
| linkedin | LinkedIn | https://www.linkedin.com/in/janedoe | social | profile | Jane’s professional profile. | 2 |

## Actions
| id | label | kind | link | offer | price |
|---|---|---|---|---|---|
| book | Book a consultation | book | glowlab | | |

## Support
| id | kind | label | text | source | offer | price |
|---|---|---|---|---|---|---|
| press | publication | Featured in Austin Monthly | Named one of Austin’s studios to watch. | [Austin Monthly](https://example.com/article) | | |
```

- `entity_type` is Person, Organization or LocalBusiness.
- `description` is the line shown under the name and in search results: the bio in one sentence, 20 to 160 characters, standing on its own.
- Key facts are one per line, `- **Label:** value`. **Name** is the one fact it must give. Only facts the user confirmed.
- **Links**: every official place to find the subject. `kind` is `social` for an official profile on a social site, otherwise `link`. `order` is a number, lowest first.
- **Actions**: what a visitor can do. `kind` is one of book, contact, hire, subscribe, join, follow, buy, shop, enroll, trial, quote or demo. `link` is the id of a Links row.
- **Support**: reasons to trust or choose them. `kind` is proof, publication, offer or fit. `source` is a link to where it can be checked.
- Each row needs its own id: letters, digits, dots, hyphens or underscores, no spaces. A row may add `from` and `until` columns (dates such as 2026-12-19). Leave `offer` and `price` empty unless the user’s AI Bio already uses them. Leave any cell empty rather than guess, and leave out a row with nothing true to say.
- The page shows a few rows of each table, so put the strongest first.

## Every other page: one topic, one answer
AI apps quote these pages when someone asks about the subject, so each page answers one thing well.

- **The title says what it answers** (“Pricing for small teams”, “How Glow Lab’s facials work”), at most 70 characters. It is also the file name, `[Title].md`.
- **The first sentence is the page’s summary.** AI apps show it on its own, so it must stand alone, name the subject, and say the answer, in 20 to 160 characters. Never open with “This page”, a greeting or a heading.
- Then the detail, in plain Markdown: short paragraphs, `##` headings, lists where they help. Concrete facts only: what it is, who it is for, how it works, what it costs if public, where it is offered, how to start.
- Only facts the user gave or confirmed. No invented number, client, result, award or quote. A plan, a roadmap or a brainstorm is not a live capability; leave it out, or say plainly that it is planned when the user wants that said.
- Nothing private: no internal numbers, unannounced work, confidential clients or personal details.
- Link to the other pages and to the Links it relies on by their addresses where it helps.

## Which pages to suggest
The ones that answer what buyers and AI apps ask about this subject, from the evidence, best first. Usually:
- **Services or products**, one page each that matters: what it is, who it is for, how it works.
- **Questions customers ask**, as a page of short answers, when the user has told you the questions.
- **Proof**: a case study or result the user can stand behind, with its source.
- **Expertise**: a topic the person is known for, explained in their own words.
- **Latest work**: a launch, a talk, an article, a new offer, dated.
- For a company: **who it serves**, **where it works**, **how to buy or start**.

Skip a page the evidence cannot fill. Five strong pages beat fifteen thin ones.

## Keeping it current
The bio and the pages go stale as the work moves on. When you review them:
- Lead with what changed: new work, a new offer, a correction the user made. Suggest the smallest set of edits that makes the AI Bio true again.
- Update the page that already covers a topic rather than adding a second one on it.
- A page that no longer holds is flagged for the owner, never deleted.
- Date what is dated (“In December 2026, …”), so a reader can tell how fresh it is.

## The free AI Bio page
One email is one whole page. It opens with a few lines, each `Key: value`, then a blank line, then the page in plain Markdown.

```
Type: Person
Name: Jane Doe
Business: Glow Lab
Website: https://janedoe.com
Business website: https://glowlab.com
URL: janedoe
Role: Founder
City: Austin

## Who I am
The bio paragraph.

## What I know best
...

## Companies and products
...

## Content and latest initiatives
...

## Links
- [LinkedIn](https://www.linkedin.com/in/janedoe)
```

- **Type** is Person or Company. A person gives their full name, first and last, and their **Business**. A company puts its own name on **Name**, leaves out Business and Role, and its first heading is `## Who we are`.
- Website, Business website, URL, Role and City are optional; leave out any line you do not know. URL is the name the page lives at (aibio.site/janedoe) and only matters the first time.
- Field limits: Name 80 characters, Business 120, Website and Business website 200, URL 120, Role 80, City 80. The page after the opening lines is at most 20,000 characters.
- Use the five sections, and leave out a section with nothing true in it. Under Links, list each official profile as a link.
- It is sent from the owner’s email address to publish@aibio.site. Only that address can change the page. Ten updates a day at most.
