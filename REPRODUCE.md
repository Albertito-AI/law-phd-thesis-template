# Law thesis template · Reproducibility exercise

**A quotation appears twice with different pinpoints. Which location supports each claim?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/law-phd-thesis-template/tree/d58dad4375dd2d72d18bdaa4c7232bc3179e1269). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Follow the claim register to each edition and passage. Compare the source order with the footnote order and check a compiled sample when available.

**Boundary of the conclusion**
A compiling document can still cite the wrong authority.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/law-phd-thesis-template/blob/d58dad4375dd2d72d18bdaa4c7232bc3179e1269/README.md)
- [docs/citations.md](https://github.com/Albertito-AI/law-phd-thesis-template/blob/d58dad4375dd2d72d18bdaa4c7232bc3179e1269/docs/citations.md)
- [docs/source-review.md](https://github.com/Albertito-AI/law-phd-thesis-template/blob/d58dad4375dd2d72d18bdaa4c7232bc3179e1269/docs/source-review.md)
- [docs/submission-checklist.md](https://github.com/Albertito-AI/law-phd-thesis-template/blob/d58dad4375dd2d72d18bdaa4c7232bc3179e1269/docs/submission-checklist.md)

## Compare the workflow

Rebuild the same two-chapter example locally after adding a cross-reference, a repeated citation and one missing key.

Use [Overleaf biblatex workflow](https://www.overleaf.com/learn/latex/Bibliography_management_with_biblatex) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Resolved references, useful diagnostics and clean rebuild time.
- **Scope** Pin one TeX distribution and identical bibliography data in both builds.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
e7d44c2e4e531bf5df8675424f92592971693bee85b1d81593f183a9f10e3cda  README.md
c059104b531b1f043200c7e9ef96d245c0afac24e54f36977de2c2d984df4557  docs/citations.md
a1dd20279ea570ca0eb97907d89777927bb45e9522dc021ccd013cf64b2cb65d  docs/source-review.md
c41930e0ec1d393634c3b7df8537451a88ab4342ecbe3745b7843e78b34d93bb  docs/submission-checklist.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
