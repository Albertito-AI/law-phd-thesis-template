# Which number takes the reader back to the evidence?

A reader finds a reference to note 1, a pinpoint of 104 and an entry in the
table of cases on a different page. Each number can be correct. In this
lesson you will trace where each one comes from and decide what still needs
checking after a successful build.

## Follow one source through a chapter

The [LaTeX integration test](tests/run_latex_integration.py) uses invented
names and pinpoints. In its first numbered chapter, the author cites the same
source four times.

```latex
First citation.\lawcite[101]{alpha-case}
Ordinary repeat.\lawcite[102]{alpha-case}
Forced full citation.\lawfullcite[103]{alpha-case}
Repeat after forced full.\lawcite[104]{alpha-case}
```

Predict the fourth note before reading the test. Should it point to note 1 or
note 3?

The test looks for `ALPHA SHORT (n 1) 104.` in the extracted PDF. The author
asked for the full form again in note 3. The first citation in this chapter
remains note 1. The number 104 directs the reader to the relevant place in the
cited work. The table of cases records pages in the thesis where the case was
cited. Moving a paragraph to a later thesis page could change the table entry
without changing either the case or its pinpoint.

These four lines use a source declared inside the test fixture. To repeat the
experiment, run the fixture from the repository root with the toolchain in the
[verification record](docs/verification.md), including Poppler's `pdftotext`.

```sh
python3 tests/run_latex_integration.py
```

## Follow a source beyond the typeset page

Find `vellama2013` in the [authority declarations](references/authorities.tex).
Then find the same key in the [source register](references/source-register.csv).
The declaration supplies the citation text. The register describes the checks
on the judgment, including paragraph 16, and expressly leaves subsequent
treatment unaudited.

For a claim relying on that paragraph, record the exact proposition in your own
words, read the paragraph in context and explain which words support it. If
the argument depends on the position today, investigate later developments
separately. A mechanically sound reference can still lead to an unsupported
inference.

## Try it

1. In the fixture, two different sources first appear together in note 5. Which
   note should each later short form identify?
2. In the next numbered chapter the first `alpha-case` citation is at 106.
   What should the repeat at 107 say?
3. Write the citation command for paragraph 16 of `vellama2013` inside a
   footnote you have already opened. Would a successful compile establish
   that the paragraph supports your proposition?

## Answer key

1. Both point to note 5. Each source keeps its own pinpoint. The test expects
   202 for the first repeat and 302 for the second.
2. `ALPHA SHORT (n 1) 107.` The new numbered chapter restarts the citation
   context and note counter. Its note 1 is distinct from the earlier note 1.
3. Use `\lawref[{[16]}]{vellama2013}` inside the existing note. The braces
   protect the square brackets. The [citation guide](docs/citations.md)
   explains the syntax. The author must still justify the proposition, check
   the relevant version and follow the required citation style.
