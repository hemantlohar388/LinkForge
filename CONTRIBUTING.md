# Contributing to LinkForge

For a [bug report](https://github.com/hemantlohar388/LinkForge/issues/new/choose), use fictional inputs and remove identifiers. Keep credentials, client data and private conversations out of issues and commits.

Fork the project and make a focused branch. Include an example of the behavior you changed. For a new skill, use a unique linkforge-prefixed directory, match its SKILL.md name, update the installer inventory, tests and README. Keep publishing under the user's control.

Run these checks from the repository root before opening a pull request.

```sh
python3 install.py . --check
python3 -m unittest -v
```

On Windows use `py -3` in place of `python3`. Mention which operating system and Antigravity version you tested, and distinguish local checks from in-app checks.
