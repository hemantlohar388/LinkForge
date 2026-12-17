# LinkForge
**15 LinkedIn skills for Google Antigravity** · English · हिन्दी · Hinglish

[![Share source notes, ask LinkForge for three openings and a draft, then review and publish the post yourself.](docs/images/workflow.png)](docs/images/workflow.png)

[First draft](#try-your-first-draft) · [Installation](#install-in-another-project) · [All 15 skills](#choose-a-skill)

Turn a verified change in your repository into a launch post, edit it in your own voice and review performance after you publish. You control publication. No LinkedIn login or API key required.

[**Download ZIP**](https://github.com/hemantlohar388/LinkForge/archive/refs/heads/main.zip) · [Releases](https://github.com/hemantlohar388/LinkForge/releases) · [Report a bug](https://github.com/hemantlohar388/LinkForge/issues/new/choose) · [Contribute](CONTRIBUTING.md)

[![GitHub stars](https://img.shields.io/github/stars/hemantlohar388/LinkForge?style=social)](https://github.com/hemantlohar388/LinkForge)
[![MIT licensed](https://img.shields.io/badge/license-MIT-237a57)](LICENSE)

If LinkForge helped you write a post, sign in to GitHub and click **Star** at the top of [this repository](https://github.com/hemantlohar388/LinkForge). Downloads are public.

## Try your first draft

1. Download and extract the ZIP. Open the folder containing README.md in [Google Antigravity](https://antigravity.google/docs/skills).
2. In Agent chat, try the example below. The figures are fictional.
3. Look for three openings and one draft. Check the facts before copying anything to LinkedIn.

> Use linkforge-post in Hinglish. Our team reduced proposal prep from 5 hours to 20 minutes with a template. Give me three hooks and a short draft for sales managers.

#### Example opening
Pehle ek proposal banane mein 5 ghante lagte the. Ab ek template ke saath wahi kaam 20 minute mein ho jaata hai.

#### हिंदी में शुरुआत
ZIP खोलें और README.md वाला फ़ोल्डर Antigravity में खोलें। Agent chat में लिखें “linkforge-localize से इस पोस्ट को आसान हिंदी में बदलो।” अपना टेक्स्ट साथ में दें।

## Install in another project

Use Python 3.10+ from the extracted LinkForge folder. Replace the example path with an existing project directory. The installer checks for conflicts before copying.

**macOS and Linux**

```bash
python3 install.py "/path/to/project"
python3 install.py "/path/to/project" --check
```

**Windows PowerShell**

```powershell
py -3 install.py "C:\projects\my-repo"
py -3 install.py "C:\projects\my-repo" --check
```

Reopen the target workspace. The read-only check verifies 15 skill headers and required files on disk. Confirm discovery separately in Agent chat.

<details>
<summary>Troubleshooting and updates</summary>

- **No Python?** Copy the 15 folders under `.agents/skills/` into the same path in your project. Enable hidden files to see `.agents`. Python is required for the local scripts.
- **No skills detected?** Open the project root and check for `.agents/skills/linkforge-post/SKILL.md`. For older versions using `.agent/skills/`, add `--legacy` to both installer commands. Use only one location.
- **Already installed?** Run the check first. To upgrade, back up your linkforge-* folders outside the skills directory, move the old versions out, install the new release and review your customizations before reapplying them.
- **Permissions error?** Use a writable project folder. Keep third-party skills and personal preferences separate.

</details>

## More prompts

> Use linkforge-launch to draft a LinkedIn launch post from my README. Flag anything that still needs proof.

> LinkForge se Hinglish post banao. Hamari team ne proposal banane ka time 5 ghante se 20 minute kiya. Teen hooks do.

> इस पोस्ट को सरल हिंदी में लिखो और सभी आँकड़े जाँच के लिए अलग दिखाओ।

## Choose a skill

[![The 15 skills cover planning, writing posts, editing drafts, handling conversations and measuring results. The table below describes each one.](docs/images/skills.png)](docs/images/skills.png)

**कौन सी skill चुनें?** नई पोस्ट के लिए `linkforge-post`, भाषा बदलने के लिए `linkforge-localize` और पोस्ट की जाँच के लिए `linkforge-review` इस्तेमाल करें।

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
