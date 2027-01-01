# Taking in external skills

External skills are untrusted input. Nothing is adopted just because it is popular. Work through these steps in order and stop at the first failure.

1. **Study.** Record source URL, exact commit or release, author and licence. Read every file without running it. Note scripts, dependencies, network calls and any instruction that tries to widen permissions. No licence, or one that forbids reuse: take no text.
2. **Check for overlap.** Search `registry.json` and existing skills. If one already covers the task, improve it instead of adding another.
3. **Refine and merge.** Write the smallest procedure that does the job, in our own words, following `QUALITY-STANDARD.md`. If licensed text is copied, keep its notices. List sources and what was taken in the skill's `SOURCES.md`.
4. **Benchmark.** Run the same representative task with and without the candidate, as described in `benchmarks/README.md`. Record completion, errors, unsupported claims and context cost where observable.
5. **Adopt.** Add it as `pilot`, with registry entry and changelog line, and run `scripts/validate-registry.ps1`. Promote to `validated` only with reproducible benchmark evidence. Reject it if it adds context without a measured or clearly observed gain, and note why in the changelog.

Installing a dependency or running external code needs the owner's approval and an isolated environment.

Status: a written process. It has not yet been run end to end with a benchmark.
