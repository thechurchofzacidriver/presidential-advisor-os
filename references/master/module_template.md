# Adding a module or library (normative; SKILL.md §11)

After adding: run `python3 scripts/build_manifest.py --write-hashes --write-index --readme` and `python3 scripts/validate_manifest.py --strict`. A new entry also needs `user_description` (M13).

## Template

1. Folder `modules/<name>/` containing `MODULE.md` and `references.md`.
2. `description` starts with exactly: `INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os.`
3. `MODULE.md` body holds only: role, controlled vocabulary, step-by-step procedure, linkage rules, YAML output contract (including `epistemic_priors`), strict rules, and the short "Epistemic additions" section (causal-claim falsifiers, conditional recommendations, `concept_provenance` response). Theory goes to `references.md`.
4. Every owned tag is unique across the manifest and appears in the module's vocabulary table.
5. Add one manifest entry (name, path, references, triggers, owned_tags, digest, optional required_fields / optional_fields).
6. A benchmark library follows the same registration but lives in `libraries/<name>/`, owns no tags, and returns `library_output` rows (see an existing library for the format).
