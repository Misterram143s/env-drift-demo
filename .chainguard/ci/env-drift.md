# env-drift

Keeps the environment variables a project reads and the environment variables it
documents from drifting apart.

## What it checks

On every pull request the check reads the code files the pull request changes and
collects the environment variables they look up, then compares that list with the
variables the repository documents:

* an env template such as `.env.example`, `.env.sample`, `.env.template`,
  `.env.dist` or `.env.defaults`
* the `environment` blocks of `docker-compose*.yml` and `compose*.yml`
* the README and any Markdown page under `docs/`

A variable that the pull request starts reading, and that none of those files
mention, fails the check with an annotation on the line that reads it. A variable
that the pull request stops reading while the env template still lists it gets a
warning, so stale configuration does not pile up.

## Why only what the pull request changes

Adopting a check in an existing repository is the moment most checks become
useless, because they report every problem the repository already had. env-drift
compares the pull request with its base commit and stays quiet about everything
that was already there. A repository with forty undocumented variables can adopt
it today and only be asked about the forty-first.

The same rule keeps it quiet in a repository that has nothing to look at: no
changed code files, no environment lookups, or no documentation to compare
against all pass without an annotation.

## What it reads

`process.env.X`, `process.env["X"]`, `import.meta.env.X`, and
`const { A, B } = process.env` in JavaScript and TypeScript; `os.environ[...]`,
`os.environ.get`, `os.getenv` and `os.environ.setdefault` in Python; `os.Getenv`
and `os.LookupEnv` in Go; `ENV[...]` and `ENV.fetch` in Ruby; `env::var`,
`env::var_os`, `env!` and `option_env!` in Rust; `System.getenv` in Java, Kotlin
and Scala; `getenv` and `$_ENV` in PHP; `Environment.GetEnvironmentVariable` in
C#; `System.get_env` in Elixir; `Platform.environment` in Dart; and
`ProcessInfo.process.environment` in Swift.

Only names in capitals are considered, because that is the convention every
platform agrees on. Code under `node_modules`, `vendor`, `dist`, `build`,
`target`, `venv` and the other usual output and dependency directories is
skipped.

## Variables it does not ask about

`PATH`, `HOME`, `USER`, `TERM`, `CI` and the other variables the platform
provides are in a built-in allowlist, as is any name that starts with `GITHUB_`,
`CHAINGUARD_`, `CG_`, `RUNNER_`, `INPUT_`, `npm_`, `KUBERNETES_` or `LD_`.

For anything else the project does not want documented, list the name in a
`.env-drift-ignore` file at the root of the repository, one name per line, with
`#` for comments.

## Changing what counts as documentation

Add globs to the template list with a `vars` entry:

```yaml
checks:
  drift:
    vars:
      ENV_DRIFT_TEMPLATE: "config/env.example,.env.selfhosted"
```

The value is a comma-separated list of glob patterns, relative to the repository
root.

## What it needs

`git` and `python-3.13`, which the environment installs. It opens no network
connections, uses no credentials, and writes nothing.
