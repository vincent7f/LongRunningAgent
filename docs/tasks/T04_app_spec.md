# T04: App spec template

## Goal

Provide a default `prompts/app_spec.txt` so the initializer agent has a spec to read. Single file (≤3).

## Design

- Template explains that the file defines the app to build; initializer reads it and creates feature_list.json, init.sh, etc.
- Example section gives a minimal full-stack description; "Your spec" section is an editable default (e.g. Simple Todo List) so the repo works out-of-the-box.

## Implementation

- prompts/app_spec.txt: Short template with example stack and a concrete default spec (todo app) listing core features. User can replace with their own spec.

## Review

- One file. Meets limit. copy_spec_to_project (T03) will copy this into new project dirs.
