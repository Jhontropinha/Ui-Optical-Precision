# UI Optical Precision

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Codex](https://img.shields.io/badge/Agent-Codex-black)
![CSS](https://img.shields.io/badge/focus-UI%20%26%20CSS-663399)
![Python](https://img.shields.io/badge/calculator-Python%203-3776AB)
![License](https://img.shields.io/badge/license-MIT-green)

A framework-agnostic Agent Skill for Codex that improves the optical alignment, spacing, and geometry of web interfaces through mathematical reasoning and visual validation.

## Why this skill exists

Equal CSS padding does not always look equal. Rounded corners, icon bounds, and the visible shape of text can make mathematically aligned components appear unbalanced. UI Optical Precision helps Codex diagnose these differences and make focused corrections without redesigning the entire interface.

## Features

- Optical alignment and concentric positioning of icons in pill-shaped controls.
- Effective corner radius and area-based spacing calculations.
- Role-aware spacing for text-only, icon-only, leading-icon, and trailing-icon controls.
- Visual audits of buttons, badges, chips, tabs, and shared design-system components.
- Responsive, accessible, and RTL-aware validation.
- A standalone HTML demonstration and an optional dependency-free Python calculator.

## How it works

For a symmetric pill with a rendered height of 40 px, the effective radius is 20 px. A 24 px circular icon should have an 8 px inset from the outer edge when there is no border. The average width of the two corner cutouts is approximately 4.29 px, which can be evaluated as additional text-side padding.

The corner cutout area is `r² × (1 − π/4)`. For a full symmetric pill, the corresponding average compensation is `r × (1 − π/4)`.

These calculations are a starting point, not a universal rule for visual perception. The skill asks Codex to inspect the actual rendered component, compare the result, and preserve the existing design when no defect is evident.

Explore the [HTML demonstration](assets/pill-example.html) by opening it in a browser, or read the [geometry reference](references/geometry.md).

## Installation

Clone this repository into your user-level Codex skills directory. For a private repository, authenticate with GitHub first.

**Windows (PowerShell)**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
git clone https://github.com/Jhontropinha/Ui-Optional-Precision.git "$HOME\.agents\skills\ui-optical-precision"
```

**macOS / Linux**

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/Jhontropinha/Ui-Optional-Precision.git ~/.agents/skills/ui-optical-precision
```

Alternatively, extract the repository ZIP and place its contents in a folder named `ui-optical-precision` in that directory. For a project-local installation, place the folder in the project's `.agents/skills/` directory.

See the [official Codex skills documentation](https://developers.openai.com/codex/skills) for supported installation locations. Restart or reopen Codex if the skill does not appear.

## Usage

Invoke the skill explicitly in a Codex prompt:

```text
Use $ui-optical-precision to audit and refine this project's UI.
Fix demonstrated optical alignment and spacing issues while preserving
its design language, accessibility, and existing functionality.
Validate the changes and report any checks you could not perform.
```

The skill also allows implicit invocation when Codex identifies a relevant frontend task. It does not require a particular frontend framework or an external API. Browser-based validation depends on the tools available in the Codex environment.

### Optional geometry calculator

Run this command from the skill directory using Python 3 (use `python3` instead of `python` if needed):

```bash
python scripts/optical_geometry.py --height 40 --icon 24 --padding 16
```

The calculator reports the effective radius, candidate padding, target icon inset, and related geometric values. It is read-only and uses only the Python standard library.

## Repository structure

```text
ui-optical-precision/
├── agents/
│   └── openai.yaml
├── assets/
│   └── pill-example.html
├── references/
│   ├── geometry.md
│   ├── validation.md
│   └── video-notes.md
├── scripts/
│   └── optical_geometry.py
├── .gitignore
├── LICENSE
├── README.md
└── SKILL.md
```

- [`SKILL.md`](SKILL.md) — main instructions and activation criteria.
- [`agents/openai.yaml`](agents/openai.yaml) — Codex interface metadata.
- [`references/`](references/) — geometry, validation, and source notes.
- [`scripts/optical_geometry.py`](scripts/optical_geometry.py) — optional calculator.
- [`assets/pill-example.html`](assets/pill-example.html) — standalone before/after examples.

## Validation status

The initial package was checked for file integrity, YAML syntax, internal references, and calculator behavior. End-to-end execution in Codex has not yet been verified. The [validation guide](references/validation.md) describes suggested acceptance checks.

## Credits

Inspired by the optical alignment and rounded-button geometry techniques demonstrated by José Carlos Amorim (@josecarlosamorim.ai). This skill adapts the observed techniques into a reusable Codex workflow and adds engineering safeguards, accessibility checks, and an optional calculator. See the [source notes](references/video-notes.md) for the distinction between source observations and extensions.

This is an independent community skill, not an official OpenAI product.

## Contributing

Issues and pull requests with reproducible UI examples, geometry corrections, and validation improvements are welcome. When possible, include before/after screenshots, component dimensions, and relevant browser or accessibility checks.

## License

[MIT](LICENSE).
