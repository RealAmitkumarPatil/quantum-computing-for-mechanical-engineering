# Licensing

This repository is under **two licenses**: one for software, one for educational content.

| What | License | Full text |
| :--- | :--- | :--- |
| **Code** | [MIT](https://opensource.org/license/mit) | [LICENSE-CODE.txt](LICENSE-CODE.txt) |
| **Content** | [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) | [LICENSE-CONTENT.txt](LICENSE-CONTENT.txt) |

## Which license covers what

**Code (MIT)**
- Python source and Jupyter notebooks in [`projects/`](projects/) (simulations, tests, notebook code).
- The HTML, CSS, and JavaScript source of the course site in [`web/`](web/): page markup, styles, and scripts, including the interactive canvas labs, the lesson players, and the browser-side course tutor.

**Content (CC BY 4.0)**
- Lecture notes, study notes, slide decks, quizzes, syllabus, and video prompt scripts in [`curriculum/`](curriculum/).
- The lesson text, figures and plots, narration audio, and video clips shown on the course site.
- Written documents such as the README and the hosting guide.

Lesson pages in `web/` combine both: the page's code is MIT, and its lesson text and media are CC BY 4.0.

## Using this material

You may copy, adapt, translate, and redistribute it, including for commercial purposes, as long as you follow each license's conditions. In short:

- **Code (MIT):** keep the copyright and license notice with any copy of the code.
- **Content (CC BY 4.0):** give credit, link to the license, and indicate if you made changes.

Suggested attribution:

> "Quantum Computing for Mechanical Engineering" by RealAmitkumarPatil, https://github.com/RealAmitkumarPatil/quantum-computing-for-mechanical-engineering, licensed under CC BY 4.0.

## Notes

- **AI-generated media.** The video clips were generated with Google Flow (Veo) and the narration audio with the Kokoro-82M text-to-speech model. The clips are conceptual illustrations, not simulations; exact results come from the code in `projects/`.
- **Third-party software.** Libraries used by the projects (NumPy, SciPy, Qiskit, Matplotlib, and others) are installed separately through `requirements.txt` and remain under their own licenses. They are not redistributed here.
