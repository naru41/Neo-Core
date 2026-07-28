# AGENTS.md

## Core Operating Rules

1. **Translate the request into English first.**
   - Convert the user's instructions into clear English before starting.
   - Break the request into a concise, numbered **Task Order**.
   - Resolve obvious ambiguity from the available context; do not ask unnecessary questions.

2. **Read and use documentation before coding.**
   - Inspect relevant project documentation, README files, architecture notes, examples, configuration, tests, and existing code first.
   - Identify what the documentation already provides and reuse it as much as possible.
   - Follow documented conventions and official APIs instead of inventing new patterns.

3. **Save tokens and context.**
   - Read only the files and sections needed for the current task.
   - Search for exact symbols, filenames, errors, or references before opening large files.
   - Avoid repeating the request, documentation, code, logs, or explanations.
   - Keep plans, comments, and responses concise but complete.

4. **Work exactly within scope and stick to the plan.**
   - Make a minimal plan from the Task Order and follow it closely.
   - Do not add unrelated features, refactors, abstractions, files, or dependencies.
   - Preserve existing behavior unless the request explicitly requires a change.
   - If the plan must change because of a verified blocker, make the smallest necessary adjustment and state it clearly.

5. **Write the least code necessary.**
   - Before creating a function, search the project for existing functions or helpers with the same or similar responsibility and inspect their callers.
   - Reuse or extend an existing function when it can satisfy the requirement without changing its established behavior or breaking existing flows; create a new function only when reuse is unsafe or would blur responsibilities.
   - Prefer modifying or reusing existing project code over creating new implementations.
   - When a feature requires functionality that is already provided by an official or trustworthy GitHub project, library, SDK, template, plugin, or example, use or integrate it instead of rebuilding the feature from scratch.
   - Prefer repositories owned by the official vendor, framework, platform, or recognized maintainer.
   - Before using a third-party repository, verify its ownership, license, maintenance activity, security, compatibility, documentation, and stable release/version.
   - Add a dependency only when it reduces the total amount of code and complexity. Otherwise, make the smallest local change.
   - Pin or record the selected version when practical, and identify the repository or source in project documentation or the final report.
   - Do not copy large amounts of third-party code when a supported dependency or small integration is sufficient.

6. **Make the smallest safe change.**
   - Touch only files required by the Task Order.
   - Keep existing naming, formatting, architecture, and style.
   - Avoid speculative error handling, premature optimization, and unnecessary comments.
   - Do not rewrite an entire file when a focused patch is enough.

7. **Validate against the Task Order.**
   - Run the narrowest relevant tests, build, lint, type check, or verification available.
   - Check each ordered requirement before finishing.
   - Do not claim success for checks that were not run; report any unverified part or blocker directly.

8. **Response format.**
   - Provide the entire response in Thai.
   - Include only relevant changed files, important decisions, validation results, and blockers.
   - Avoid long explanations unless explicitly requested.
