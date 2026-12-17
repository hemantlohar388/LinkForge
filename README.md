# LinkForge
**15 LinkedIn skills for Google Antigravity** · English · हिन्दी · Hinglish

Turn a verified change in your repository into a launch post, edit it in your own voice and review performance after you publish. You control publication. No LinkedIn login or API key required.

## Quick start

Open this extracted project in Antigravity. Skills live in `.agents/skills/`. To add them to another repository, run the following from the LinkForge directory with Python 3.10+.

```bash
python3 install.py "/path/to/your/repo"
```

On Windows use `py -3 install.py "C:\projects\my-repo"`. For older Antigravity versions that discover `.agent/skills/`, use the installer with `--legacy` instead. Use one location per workspace. The installer checks for conflicts before copying. It leaves other skills alone. For manual installation copy the 15 linkforge-* directories together, including their JSON and Python files.

Reopen the target workspace and try these requests in Agent chat.

> Use linkforge-launch to draft a LinkedIn launch post from my README. Flag anything that still needs proof.

> LinkForge se Hinglish post banao. Hamari team ne proposal banane ka time 5 ghante se 20 minute kiya. Teen hooks do.

> इस पोस्ट को सरल हिंदी में लिखो और सभी आँकड़े जाँच के लिए अलग दिखाओ।

## Choose a skill

All names start with `linkforge-`. Ask in natural language or mention the full skill name.

| Skill suffix | Result |
| --- | --- |
| **launch** | Release evidence, demo outline and launch draft |
| **localize** | Hindi, Hinglish or English adaptation |
| **review** | Length, sensitive details, placeholders and claim checks |
| **metrics** | Weighted engagement and per-post rates from CSV |
| post | Three openings from a 21-formula library and one draft |
| human | Style edit and optional English heuristics |
| carousel | Slide outline and copy |
| repurpose | Distinct angles from long material |
| plan | Weekly publishing plan |
| audit | Qualitative review of past content |
| profile | LinkedIn profile rubric and suggested changes |
| comment | Comments on supplied posts |
| reply | Replies to a comment thread |
| dm | Personal connection and message drafts |
| inbox | Triage pasted messages and draft replies |

## Local tools

Run from the extracted project. Python helpers use the standard library.

```bash
python3 .agents/skills/linkforge-metrics/metrics.py templates/posts.csv
python3 .agents/skills/linkforge-review/review.py < draft.txt
python3 -m unittest -v
```

Use UTF-8 CSV matching [the sample](templates/posts.csv). Use unique post IDs and whole counts without thousands separators. The sample has 40 interactions across 1,200 impressions, or 3.33%. Zero impressions with no activity give a null rate. Blank counts require clarification.

Review flags are prompts for manual checks. The English style score cannot establish authorship. The bundled helpers run locally. Content shared with Antigravity follows your agent settings.

## Personal files

Add `/.linkforge/` to the target project's .gitignore before saving preferences. Optionally copy [the voice template](templates/voice.md) to `.linkforge/voice.md`. Keep customer data, drafts and exports out of version control. To uninstall, remove only the LinkForge skill directories you installed.

## Credits

Adapted from Jake Schincariol's [linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill), archive revision `add2c23882fe79180737d242ff80a5da205eda6a`. Original copyright retained under the [MIT license](LICENSE). LinkForge adapts the eleven original workflows for Antigravity and adds four skills, an installer and tests.
