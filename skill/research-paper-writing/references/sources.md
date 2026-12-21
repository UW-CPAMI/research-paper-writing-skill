# Sources and source tags

Every rule in this skill carries a `source:` tag that names where the rule comes
from. Use the tag when you give advice, so the author can look the rule up.
All rules are written in this project's own words. Full bibliographic entries
are in `references.bib` at the repository root.

## Tag key

| Tag | Source | License or status |
|---|---|---|
| `PW <id>` | Zhuang Liu, *Writing Guide*, Zhuang Liu Lab, Princeton University. Rule IDs as in the original (G, S, L, F, LA, C, AP, P, LLM, SUB, CR, D). https://github.com/zlab-princeton-internal/writing-guide | CC BY 4.0; adapted |
| `PF <section>` | Zhuang Liu, *Figure & Table Guide*, Zhuang Liu Lab, Princeton University. Section names as in the original (Font, Content, Diagrams, Plots, Tables, Captions, Layout, Variety, Export). https://github.com/zlab-princeton-internal/figure-guide | CC BY 4.0; adapted |
| `MI-C` | Md. Milon Islam, *Conference Paper Writing Guideline*, v1.0, October 2026 | Used with the author's permission; adapted |
| `MI-J` | Md. Milon Islam, *Journal Paper Writing Guideline* (original research article), v1.0, October 2026 | Same |
| `MI-D` | Md. Milon Islam, *Dataset Paper Writing Guideline*, v1.0, October 2026 | Same |
| `MI-S` | Md. Milon Islam, *Survey Paper Writing Guideline*, v1.0, October 2026 | Same |
| `MI-PS` | Md. Milon Islam, prompt sheets for writing conference, journal, dataset and survey papers with an AI tool, v1.0, October 2026 | Same |
| `Mensh2017 R<n>` | B. Mensh and K. Kording, "Ten simple rules for structuring papers," *PLOS Computational Biology* 13(9):e1005619, 2017. doi:10.1371/journal.pcbi.1005619 | Cited |
| `Drake2025 S<n>` | J. M. Drake and B. A. Han, "How to write a scientific paper in fifteen steps," *PLOS Computational Biology* 21(9):e1013505, 2025. doi:10.1371/journal.pcbi.1013505 | Cited |
| `Kallestinova2011 R<n>` | E. D. Kallestinova, "How to write your first research paper," *Yale Journal of Biology and Medicine* 84(3):181-190, 2011. PMCID PMC3178846 | Cited |
| `Ecarnot2015 §<n>` | F. Ecarnot, M.-F. Seronde, R. Chopard, F. Schiele, N. Meneveau, "Writing a scientific article: A step-by-step guide for beginners," *European Geriatric Medicine* 6(6):573-579, 2015. doi:10.1016/j.eurger.2015.08.005 | Cited |
| `NRBioeng2024` | Editorial, "How to write an excellent Review article," *Nature Reviews Bioengineering* 2:907, 2024. doi:10.1038/s44222-024-00256-4 | Cited |
| `Gulpinar2013` | Ö. Gülpınar and A. G. Güçlü, "How to write a review article?," *Turkish Journal of Urology* 39(Suppl 1):44-48, 2013. doi:10.5152/tud.2013.054 | Cited |
| `RPWS` | This repository (research-paper-writing-skill): rules added by its maintainers | CC BY 4.0 |
| `FORMAL` | The optional *formal* style profile in `writing-rules.md`, contributed by Md Rezwanul Haque | CC BY 4.0 |

Section references such as `MI-C Abstract` or `MI-J Final Checklist` name the
section of the guideline that the rule comes from.

## How sources combine

1. **Integrity rules** (section IN in `writing-rules.md`) are never overridden,
   whoever asks.
2. **The venue's current official rules** (call for papers, author guide,
   template, AI-use policy) beat every guide, including this one.
3. **The author's explicit choices**, including the optional `FORMAL` style
   profile when the author turns it on.
4. **The guidance in this skill.** Where two sources disagree, section CH in
   `writing-rules.md` gives a default for each paper type and says when the
   other option fits better. Neither source silently overrides the other.

The reference papers come from several fields (computational biology,
medicine, ecology). Their advice is used here only where it applies to
computer science and engineering papers, and a rule never claims more than the
paper says.
