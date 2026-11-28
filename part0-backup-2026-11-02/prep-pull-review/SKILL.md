---
name: prep-pull-review
description: Generate a Planview PR description body from a GitHub PR URL. Use this skill whenever the user pastes a github.com PR link and wants to write or fill in the PR description, generate PR body content, write steps to test, create the reviewer checklist, or says "fill in the PR template", "write the PR description", "generate the PR body", "fill this PR", or similar. Always invoke this skill when a GitHub PR URL appears alongside a request to write or generate content — do not write PR descriptions without it.
---

# PR Fill Template

Given a GitHub PR URL, read the changes and generate a PR description body matching the Planview template.

## Steps

1. Extract the PR URL from the user's message.
2. Run: `gh pr view <url> --json title,body,files,headRefName,baseRefName,commits`
3. Run: `gh pr diff <url>` to read the actual code diff.
4. Read both outputs carefully before writing anything.
5. Generate the body following the **Template format** section below.
6. Output the result as a single fenced code block the user can paste.

## Template format

The output must follow this exact structure — bold headers, no markdown `##`:

```
**Short description of the work completed**
- [bullet 1]
- [bullet 2]
...

**Steps to test (if not obvious)**

--- SCREEN NAME ---
1. [step]
2. [step]

--- ANOTHER SCREEN (if needed) ---
1. [step]
...

**For Reviewer Use Only**

- [ ] Code Reviewed
- [ ] Tests Passed
- [ ] Coverage Reviewed
- [ ] Feature worked as expected
- [ ] No new React Prop type warnings or console output in browser
- [ ] Additional event tracking added, if needed (e.g. - Segment, etc.)
- [ ] If tracking events changed, update Amplitude Govern
- [ ] Is the version upgrade path clear for this change? (breaking vs minor vs patch)
- [ ] Follow up work tracked in a card if needed
- [ ] Verify PR is being merged into an upstream feature branch. (NOT DEVELOP)
```

## Writing guidance

**Short description bullets:**
- 3–8 bullets. Each one is a complete thought.
- Focus on *what changed and why* — not file names.
- Good: "Converted CardScoringTab, TemplateEdit, and TemplateList from JavaScript to TypeScript"
- Bad: "Updated TemplateEdit.tsx and styles.ts"

**Steps to test:**
- Group steps by screen/area using `--- SCREEN NAME ---` headers (e.g. `--- LIST SCREEN ---`, `--- EDIT SCREEN ---`).
- Write steps a QA tester who has never seen this code could follow.
- Cover the main user flow and any edge cases visible in the diff (empty states, disabled states, validation, modals).
- Number each step sequentially within its section.
- Steps should be imperative: "Navigate to...", "Click...", "Confirm that..."

**For Reviewer Use Only:**
- Copy the checklist verbatim. Do not add, remove, or reorder any item.

## Output

Wrap the entire body in a fenced block:

\`\`\`
[generated body here]
\`\`\`

Then stop. Do not open, edit, or comment on the PR.

## Example output shape

```
**Short description of the work completed**
- Converted CardScoringTab, TemplateEdit, and TemplateList from JavaScript to TypeScript
- Deleted CardScoringTab.less and EmptyList.js, migrating styles into a new styles.ts
- Extracted shared logic into helpers.ts, reducer.ts, constants.ts, and types.ts
- Created new typed hooks (useGetScoringTemplates, useSaveScoringTemplate, useDeleteScoringTemplate)
- TemplateList and TemplateEdit refactored to use PVDS ListGrid and Grid
- Updated action button labels and updated empty state message

**Steps to test (if not obvious)**

--- LIST SCREEN ---
1. Navigate to Board → Board Settings → Card Scoring tab
2. Confirm the template list renders and existing templates are visible
3. For system templates, confirm the lock icon is shown and hover text is "This is a System Template"
4. For custom templates, confirm "Edit" and "Delete" icons are shown with the correct tooltip labels

--- EDIT SCREEN ---
1. Click "Add Template" and confirm the edit view opens with an untitled template and total weight 100
2. Confirm Template Name is required and "Save" stays disabled until a name is entered
3. Set weights so they do not total 100 and confirm values show in red and "Save" is disabled

**For Reviewer Use Only**

- [ ] Code Reviewed
- [ ] Tests Passed
- [ ] Coverage Reviewed
- [ ] Feature worked as expected
- [ ] No new React Prop type warnings or console output in browser
- [ ] Additional event tracking added, if needed (e.g. - Segment, etc.)
- [ ] If tracking events changed, update Amplitude Govern
- [ ] Is the version upgrade path clear for this change? (breaking vs minor vs patch)
- [ ] Follow up work tracked in a card if needed
- [ ] Verify PR is being merged into an upstream feature branch. (NOT DEVELOP)
```
