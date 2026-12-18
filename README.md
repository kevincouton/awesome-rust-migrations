# Awesome Rust Migrations [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Migrating existing codebases to Rust — and eliminating memory-safety vulnerabilities at the source.

Rewriting C, C++, and other legacy code in Rust is now a serious, funded, engineering discipline: Google is rewriting dependencies with AI assistance, CISA and the NSA tell vendors to publish memory-safe roadmaps, and DARPA is paying to translate all of C. This list tracks the evidence, the rewrites, the tools, and the research.

**Browse with search and filters: [kevincouton.github.io/awesome-rust-migrations](https://kevincouton.github.io/awesome-rust-migrations/)**

## Contents

- [The Evidence](#the-evidence)
- [AI-Assisted Rewrites](#ai-assisted-rewrites)
- [Automated Translation and C2Rust Case Studies](#automated-translation-and-c2rust-case-studies)
- [Production Adoptions at Scale](#production-adoptions-at-scale)
- [Language Toolchains Rewritten in Rust](#language-toolchains-rewritten-in-rust)
- [Tools and Interop](#tools-and-interop)
- [Research](#research)
- [Guides, Articles, and Talks](#guides-articles-and-talks)
- [Choosing Crates](#choosing-crates)
- [Adjacent Lists](#adjacent-lists)
- [FAQ](#faq)

## The Evidence

The data and policy behind the migration movement. Memory safety bugs are the majority of serious vulnerabilities in C and C++ codebases, and Rust measurably eliminates them.

- [Scaling Memory Safety: AI-Assisted Rewrites of C/C++ Dependencies to Rust](https://bughunters.google.com/blog/scaling-memory-safety) - Google's pilot using Gemini to rewrite C/C++ dependencies such as giflib into Rust, with the process, verification, and lessons from scaling AI-assisted translation.
- [Gemini 4 Argon: our next era of frontier intelligence](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) - Google's September 2026 announcement scaling the giflib pilot to company-wide migration: Argon agents port C/C++ codebases to Rust from tens of thousands of lines in re2 and libgav1 up to 800K+ lines for the Fuchsia Zircon kernel, under automated and manual auditing and emulation testing; for libgav1, agents replaced 32K lines of hand-written SIMD with auto-vectorizing safe Rust, 2.7x faster than the previous Rust port with identical video output.
- [Rust in Android: move fast and fix things](https://blog.google/security/rust-in-android-move-fast-fix-things/) - 2025 update: Android memory-safety vulnerabilities fell below 20% of the total for the first time, with Rust code showing roughly 1000x lower memory-safety vulnerability density than C and C++ code.
- [Eliminating memory safety vulnerabilities at the source](https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html) - Google Security Blog analysis of why new safe code beats rewriting old code, and how Android's strategy turns off the tap of new memory-unsafe code.
- [Chromium: Memory safety](https://www.chromium.org/Home/chromium-security/memory-safety/) - The Chromium project's canonical page: roughly 70% of serious security bugs are memory safety issues, and the plan to address them, including Rust.
- [The Case for Memory Safe Roadmaps](https://www.cisa.gov/resources-tools/resources/case-memory-safe-roadmaps) - Joint guidance from CISA, NSA, FBI, and international partners urging every technology manufacturer to publish a memory-safe roadmap and describe how memory-unsafe dependencies will be eliminated.
- [Software Memory Safety Is Cybersecurity](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-352a) - CISA advisory AA23-352A on memory safety as a national cybersecurity concern, with language-by-language migration recommendations.
- [Memory Safe Languages: Reducing Vulnerabilities in Modern Software Development](https://www.cisa.gov/resources-tools/resources/memory-safe-languages-reducing-vulnerabilities-modern-software-development) - Joint NSA and CISA Cybersecurity Information Sheet (2024) on adopting memory-safe languages, expanding on NSA's original Software Memory Safety guidance and the White House ONCD "Back to the Building Blocks" report.
- [Prossimo: Memory Safety](https://www.memorysafety.org/) - Internet Security Research Group initiative funding memory-safe rewrites and foundations, including `rav1d`, `rustls`, `zlib-rs`, and Rust support in the Linux kernel.
- [Sovereign Tech Agency Resilience Program, with Tweedegolf](https://tweedegolf.nl/en/blog/243/supporting-foss-projects-to-transition-to-memory-safe-tech/) - A multi-year funded program contracting the sudo-rs/zlib-rs team to assess, plan, and execute C/C++-to-Rust transitions for critical FOSS projects free of charge, with maintainers staying in the lead.
- [Rust Is Tier-1 Language at Microsoft](https://rustfoundation.org/media/guest-post-rust-is-tier-1-language-at-microsoft/) - Rust Foundation guest post by Microsoft's Rust tooling lead: Rust now sits alongside C++, C#, and TypeScript as a Tier-1 internal language at Microsoft, backed by `rustc_codegen_utc`, an MSVC-native code-generation backend already building 100+ internal projects and enabling deep Rust/C++ interop.
- [Rust in the Linux kernel, by the numbers](https://rust-trends.com/linux-rust/) - Living dataset counting Rust lines of code, share of `unsafe`, and calls into C for every kernel release from v6.1 through v7.4-rc2, tracking the migration's actual footprint in the kernel tree.
- [DRM maintainer signals Rust-only future for new drivers](https://lwn.net/Articles/1055590/) - Dave Airlie's announcement at the 2025 Maintainers Summit, reported alongside the Tyr Rust GPU driver roadmap: the DRM graphics subsystem is "about a year away" from disallowing new drivers written in C, with a plan to "require Rust and prohibit the use of C for new controllers" - a policy signal that would make graphics the first kernel subsystem to mandate Rust for new code.
- [Introducing CUDA Rust: Two Tracks for Writing GPU Kernels](https://developer.nvidia.com/blog/introducing-cuda-rust-two-tracks-for-writing-gpu-kernels/) - NVIDIA's September 2026 announcement of native Rust GPU kernels compiled to PTX (cuda-oxide for SIMT, cutile-rs for tiles), where aliasing and out-of-bounds errors fail at compile time; the Nova Linux driver is already written in Rust.
- [systemd ❤️ Rust](https://amutable.com/blog/systemd-loves-rust) - Maintainers Christian Brauner and Lennart Poettering announce merged support for Rust in systemd: leaf binaries first (no-std Rust, fallible allocations, uniform meson build) while the shared library stays C, explicitly aiming at Rust in core components once first-class shared-library support lands.
- [DARPA TRACTOR](https://www.darpa.mil/research/programs/translating-all-c-to-rust) - DARPA program to automate translation of legacy C code to Rust using software analysis and machine learning.
- [TRACTOR Benchmarks](https://www.ll.mit.edu/r-d/projects/translating-all-c-rust-tractor-benchmarks) - MIT Lincoln Laboratory benchmarks and evaluation work for DARPA's C-to-Rust translation program.

## AI-Assisted Rewrites

Projects pushing the limits of AI-assisted rewrites into Rust, where behavior compatibility and test suites are the bar.

- [Anthropic Messages API Python-to-Rust rewrite](https://www.anthropic.com/research/migrating-api-to-rust) - Claude-assisted port of the production Messages API, using the evolving Python service as a behavioral oracle, privacy-preserving diff checkpoints and fingerprints, replayed model outputs, and human-reviewed shadow-traffic repair loops; Anthropic reports about 70% less CPU per request and about 20% lower median time to first token for Claude Code, without downtime or a feature freeze.
- [arXiv/NIST LaTeXML Perl-to-Rust port](https://arxiv.org/abs/2605.16562) - Ongoing reimplementation with approaching 100K agent-added lines on top of roughly 50K handwritten Rust lines, all core tests passing and engineering parity on the first few hundred arXiv articles; early matched-input benchmarks report 10-30x speedups, while production remains on Perl pending confidence in a switchover.
- [Bun Zig-to-Rust rewrite](https://github.com/oven-sh/bun/pull/30412) - Bun merged "Rewrite Bun in Rust" on May 14, 2026 from the `claude/phase-a-port` branch, adding a Rust workspace across thousands of files; Bun canary builds are released from every `main` commit via `bun upgrade --canary`.
- [GitHub Copilot agent runtime TypeScript-to-Rust rewrite](https://blog.github.com/ai-and-ml/generative-ai/migrating-the-github-copilot-runtime-to-rust-using-copilot/) - Copilot agents ported the runtime to 832,378 lines of production Rust across 128 pull requests, retaining 174,675 lines of TypeScript end-to-end tests plus cross-language SDK suites; incremental releases, candid regression analysis, and an approximately $120K token bill document both validation and cost.
- [Advancing science and engineering with Antigravity /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/) - Google Research's November 2026 account of the dependency-scheduled agent rewrite pattern, where each module lands only after its dependencies compile and every leaf links against the original, unmodified test suite: the remaining Zircon C++ became about 800K lines of safe Rust passing all kernel unit tests and booting on arm64, and libgav1's roughly 170K-line Rust port reached 100% bit-exact conformance and, after profiling-driven optimization, runs 20-30% faster than the C++ and hand-optimized assembly on both x86_64 and ARM.
- [Grit](https://github.com/gitbutlerapp/grit) - GitButler's AI-authored Git reimplementation in Rust, targeting close behavior compatibility with upstream Git by porting and running the Git test suite against `grit-git`.
- [HEY mail server Ruby-to-Rust rewrite](https://www.youtube.com/watch?v=vDjW_dRyKXY) - DHH's Rails World 2026 opening keynote: 37signals has gone pencils-down on hand-written code and is rebuilding HEY as six native apps on an agent-written Rust mail-server core, claiming roughly 99% less CPU and 95% less memory than the Ruby service and a fleet cut from 100+ hosts to about 10 — keynote figures, with no published benchmark yet.
- [Ladybird's Rust adoption](https://ladybird.org/posts/adopting-rust/) - Browser project adopting Rust after dropping a Swift experiment over C++ interop and cross-platform tooling; starting with LibJS's lexer, parser, AST, and bytecode generator, human-steered Claude Code and Codex translated about 25,000 lines of Rust in two weeks with byte-for-byte identical output and zero regressions across 52,898 `test262` and 12,461 Ladybird tests.
- [Microsoft — Cheap code, precious trust](https://commandline.microsoft.com/agentic-software-engineering-large-scale-code-migration-language-modernization-spec-driven-development/) - Microsoft's October 2026 account of agent-driven C/C++-to-Rust modernization: feature-by-feature migration, differential and held-out tests, and formal specifications checked with Verus.
- [pacquet](https://github.com/pnpm/pacquet) - Official pnpm rewrite in Rust, matching pnpm behavior, flags, defaults, error codes, file formats, and directory layout; shipped as [pnpm 12](https://pnpm.io/blog/releases/12.0), stable since August 2026 with the documentation defaulting to it and project benchmarks showing warm repeat installs down from 472 ms to 15 ms.
- [pgrust](https://pgrust.com/) - PostgreSQL rewrite in Rust using AI-assisted engineering, with PostgreSQL behavior and compatibility tests as the bar.
- [OpenAI Habitat Python-to-Rust rewrite](https://openai.com/index/scaling-storage-one-billion-users-part-one/) - OpenAI rewrote its Habitat storage service from Python to Rust in Q2 2026 with two engineers plus Codex and GPT-5.5; the Rust service now handles 95% of production requests (over 20M requests per second at the Python version's peak), with 6x CPU and 15x memory efficiency.
- [tsz](https://github.com/tsz-org/tsz) - AI-assisted Rust implementation of a TypeScript checker targeting drop-in `tsc` compatibility, with conformance progress reported against the official TypeScript test suite.
- [OpenCode Browse Node-to-Rust rewrite](https://thenewstack.io/opencode-browse-rust-rewrite/) - OpenCode's browser-automation relay rewritten from Node and Playwright to Rust for $60 in model credits: a 4.3 MB binary versus 53-64 MB, per-connector memory down about 97% (190 MB to 5.6 MB), validated with two rounds of regression testing across roughly ten agents, at the cost of owning browser-compatibility maintenance.
- [Shopify Storefront Renderer Ruby-to-Rust rewrite](https://shopify.engineering/rust) - Shopify rebuilt its Liquid storefront renderer behind an agent fleet in twelve weeks using a "closed-loop software factory": 34,000+ ratcheting JSON parity specs mined from Ruby tests and differential shadowing, byte-identical HTML parity, and 50M+ mirrored requests before a Strangler-Fig cutover serving 80B requests on Black Friday at half the CPU and memory, 48% lower median response time, and up to 3x faster storefront loads.

## Automated Translation and C2Rust Case Studies

These are mostly not AI-assisted, but they are the prior art for automated translation, cleanup, safety work, and compatibility.

- [libbzip2-rs](https://github.com/trifectatechfoundation/libbzip2-rs) - Drop-in compatible Rust implementation of bzip2 created with C2Rust and later used by the `bzip2` crate.
- [libyaml-safer](https://github.com/simonask/libyaml-safer) - Fully safe Rust fork of `unsafe-libyaml`, originally translated from libyaml with C2Rust.
- [rav1d](https://github.com/memorysafety/rav1d) - Fully safe Rust port of the `dav1d` AV1 decoder, created with C2Rust and then refactored toward safer, more idiomatic Rust.
- [rexpat](https://github.com/immunant/rexpat) - Rust port of Expat used as a C2Rust case study.
- [sapp-kms](https://docs.rs/sapp-kms/latest/sapp_kms/) - C2Rust-derived port of sokol's KMS backend, cleaned up but still unsafe.
- [spiro.rlib](https://github.com/MFEK/spiro.rlib) - Fully safe C2Rust-derived port of the `spiro` spline interpolation library.
- [tsuki](https://github.com/ultimaweapon/tsuki) - Fully safe C2Rust-derived port of the Lua interpreter.
- [unsafe-libyaml](https://github.com/dtolnay/unsafe-libyaml) - Mostly direct C2Rust-derived port of libyaml, kept fully unsafe with minor cleanup.
- [zlib-rs](https://github.com/trifectatechfoundation/zlib-rs) - Rust implementation of zlib exposed as both a C dynamic library and a Rust crate.

## Production Adoptions at Scale

Not necessarily AI-assisted — these show large production systems replacing services and infrastructure with Rust implementations.

- [Cloudflare FL2 front line](https://blog.cloudflare.com/20-percent-internet-upgrade/) - Cloudflare rebuilt the 15-year-old Front Line proxy in front of roughly 20% of the internet from NGINX/OpenResty and Lua (FL1) into Rust (FL2), using an adapter layer to run Rust modules inside the old system first and the Flamingo automated test framework to prove parity during the cutover.
- [Android Binder C driver removal](https://lwn.net/Articles/1102982/) - The C implementation of Android's Binder IPC driver was deleted from the kernel in the 7.4 merge window, announced at Kangrejos 2026 after five years replacing it with Alice Ryhl's Rust implementation; Google's red team deemed Binder the most vulnerability-dense component in Android and the C version kept producing new vulnerabilities with every new feature, while the port serves 3+ billion devices at hundreds of billions of transactions per second, and Ryhl's tail-latency work (a 20 ms priority-inversion mutex hold against a 16 ms frame budget, fixed with a spinlock against "eighteen years of accumulated quirks") left the Rust version faster than the C it replaced; Greg Kroah-Hartman: "Just delete it. I take patches for subsystems that have been deleted. It's fine." — while noting slow vendor kernel updates mean the field verdict will take months or years.
- [Proton mobile apps Rust core](https://proton.me/blog/new-mail-apps) - Proton rewrote the mobile tech stack of Proton Mail v7 around a shared Rust core, so Android and iOS now share roughly 80% of their code; ProtonPass and ProtonAuthenticator are also built on common Rust cores published on GitHub.
- [bcachefs C-to-Rust conversion](https://www.phoronix.com/news/Bcachefs-100p-Rust) - Kent Overstreet's copy-on-write Linux filesystem completed its conversion from C in the 1.40 release: no C remains beyond vendored kernel shims, with follow-up refactoring from C continuation-passing style to Rust async and major unsafety removal; conversion torture testing shook out many bugs, none of them live memory-safety bugs, and Kent's AI translation agent documented subtle behavior-preserving pitfalls like [dropped branch hints](https://poc.bcachefs.org/blog/what-unlikely-said.html) that passing tests did not catch.
- [Discord Read States Go-to-Rust rewrite](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) - Discord's writeup of rewriting the Read States service from Go to Rust after garbage-collector spikes caused latency problems; the canonical account of what problems Rust actually solves and what it costs in ecosystem maturity.
- [Discord Phoenix client rewrite](https://www.windowscentral.com/microsoft/microsoft-teams/discord-is-ditching-electron-and-the-result-is-a-faster-app-that-uses-less-ram) - Discord's CTO confirmed the desktop client is being rebuilt in Rust on Zed's GPUI framework, replacing Electron, with mobile following off React Native onto native UI plus a shared Rust core; an early Windows build idles at 290 MB of RAM (two accounts signed in) against the Electron client's typical 1-4 GB.
- [Shipping JPEG XL in Chrome](https://developer.chrome.com/blog/jpeg-xl-in-chrome) - Chrome 155 ships JPEG XL decoding via `jxl-rs`, a safety-first Rust reimplementation replacing the roughly 100,000-line multithreaded C++ reference decoder; Mozilla made a Rust decoder its condition for Firefox adoption, so every major engine gets the memory-safe path.
- [Rust for CPython (Python Language Summit 2026)](https://blog.python.org/2026/09/language-summit-2026-rust-for-cpython/) - Official status update on bringing Rust into the CPython interpreter itself: incremental integration targeting Python 3.16, the build system already compiling CPython with Rust across platforms in CI, a ~60-contributor team led by core developers, and open discussion of sanitizer compatibility and acceptance criteria.
- [Three years migrating latency-sensitive services to Rust](https://www.reddit.com/r/rust/comments/1wuask9/three_years_migrating_latencysensitive_services/) - Stephen Blum's writeup of a three-year migration of latency-sensitive services from Python, Go, JVM, and C, measured against fifteen dashboard panels that predated the migration: replacing an nginx balancer with Pingora took average balancer time from 600ms to 101ms on identical hardware and traffic, hottest-path publish latency fell from ~350µs to ~50µs, and a candid post-mortem covers a Tokio failure where unbounded task-per-request spawns grew a 100 MiB pod to 3.7 GiB until backpressure at the ingest edge fixed it.
- [gRPC Rust](https://grpc.io/blog/grpc-welcomes-tonic/) - Tonic officially moved into the gRPC project under the CNCF, with Google building a new production-grade `grpc-rust` implementation alongside it.
- [InfluxDB Rust monolith](https://www.influxdata.com/blog/rust-monolith-migration-influxdb/) - InfluxData rewrote core account and resource management APIs from Go microservices into a single Rust monolith, using the strangler pattern for a zero-downtime migration.
- [Grab's Counter Service](https://engineering.grab.com/counter-service-how-we-rewrote-it-in-rust) - Grab deliberately rewrote a Go service in idiomatic Rust rather than translating it line by line, migrating traffic incrementally.
- [rustls](https://github.com/rustls/rustls) - Memory-safe TLS library in Rust, Prossimo-funded and available as an officially supported TLS backend in curl, giving the incumbent C TLS ecosystem a production Rust alternative.
- [Rustwright](https://github.com/Skyvern-AI/rustwright) - Alpha Rust reimplementation of Playwright's browser-control engine under Playwright-shaped Python and Node APIs; reports 515 shared parity cases and 1,046 Docker-gate tests, plus local diagnostic speed and client-memory gains, while explicitly saying full behavioral parity is not yet proven.
- [Turso](https://github.com/tursodatabase/turso) - Rust rewrite of SQLite evolving into a pluggable database core; its new [PostgreSQL frontend](https://turso.tech/blog/a-new-modern-version-of-postgres-in-rust) compiles PostgreSQL syntax and types to Turso bytecode, targets common-application compatibility rather than 100% PostgreSQL parity, and documents simulation, oracle, fuzz, and formal-method testing.
- [WhatsApp wamedia rewrite](https://engineering.fb.com/2026/01/27/security/rust-at-scale-security-whatsapp/) - Meta's writeup of rewriting WhatsApp's media validation library from 160,000 lines of C++ to 90,000 lines of Rust, validated with differential fuzzing and a parallel rollout with rollback, with performance and memory improvements.
- [libsignal](https://github.com/signalapp/libsignal) - Signal's Rust cryptography and protocol library, migrated from libsignal-protocol-c and shipped to billions of devices behind FFI bridges to Swift, Java, and TypeScript.
- [OpenAI Codex CLI TypeScript-to-Rust rewrite](https://github.com/openai/codex/discussions/1174) - OpenAI's announcement and tracking thread for taking the Codex CLI native: zero-dependency single-binary installs, native sandbox bindings (Seatbelt on macOS, Landlock on Linux), no garbage-collection pauses in long agent sessions, and an MCP-capable wire protocol; the TypeScript version was kept on bugfixes until the Rust build reached parity, and the repository is now almost entirely Rust.
- [Ubuntu 26.04 LTS memory-safe defaults](https://canonical.com/blog/canonical-releases-ubuntu-26-04-lts-resolute-raccoon) - First Ubuntu LTS shipping Rust reimplementations as defaults: uutils coreutils, sudo-rs as the default privilege tool, and new kernel drivers and subsystems in Rust; the coreutils cutover was gated on two commissioned Zellic audit rounds that raised 113 issues, 44 of them assigned CVEs. The last GNU holdouts cp, mv, and rm initially stayed behind over open TOCTOU issues ([Ubuntu's own update](https://discourse.ubuntu.com/t/an-update-on-rust-coreutils/)); Ubuntu 26.10 (October 2026) then completed the transition, leaving the default core utilities 100% Rust ([Canonical's release](https://canonical.com/blog/canonical-releases-ubuntu-26-10-stonking-stingray)), and Canonical is now funding ntpd-rs toward becoming the next memory-safe default ([26.10 security notes](https://ubuntu.com/blog/ubuntu-26-10-security)).
- [Polymarket Nex exchange rewrite](https://crypto.news/polymarket-nex-sandbox-trading-capacity/) - Polymarket rebuilt its central limit order book from scratch in Rust after judging the old engine unfixable in August 2026; Nex ran in shadow mode mirroring every production order to verify matching accuracy, reporting pre-cutover internal p99 order placement of 3.76 ms versus 1.55 s and 100K commands per second sustained against the incumbent's 10K (company figures, explicitly not end-to-end) across 450 stress-testing market makers, and [cut over to production](https://lo.tech/news/polymarket-nex-engine-bitcoin-spreads) on December 14, 2026 — independent post-launch measurements showed 5-minute Bitcoin spreads narrowing from 1.53c to 1.01c, near-mid depth tripling ($1,033 to $3,096), and order-book updates rising from ~470/s to ~1,360/s on flat order volume.

## Language Toolchains Rewritten in Rust

The loudest mass migration of all: other languages' compilers, package managers, linters, type checkers, and bundlers rebuilt in Rust, usually 10-100x faster than the tools they replace. AI-authored toolchain rewrites such as `pacquet` and `tsz` are listed under AI-Assisted Rewrites.

### Python

- [ty](https://github.com/astral-sh/ty) - Astral's Python type checker and language server in Rust, an alternative to mypy and pyright that shipped [1.0](https://astral.sh/blog/ty-1.0) in December 2026; deployed as OpenAI's default type checker with a median 24x speedup and 73% lower peak memory, fastest on 16 of 18 ecosystem projects, and down to 14 false positives and 13 false negatives on Python's typing conformance suite (from 224 and 405 at beta).
- [uv](https://github.com/astral-sh/uv) - Rust Python package and project manager designed as a fast replacement for tools such as `pip`, `pip-tools`, `pipx`, `poetry`, and `virtualenv`.
- [Ruff](https://github.com/astral-sh/ruff) - Rust Python linter and formatter that replaces or consolidates tools such as Flake8, isort, and Black.
- [Pyrefly](https://pyrefly.org) - Meta's Rust rewrite of its OCaml-based Pyre type checker, built on a custom incremental computation engine and validated on Instagram's codebase before its 1.0 release in 2026.
- [pixi](https://github.com/prefix-dev/pixi) - Prefix.dev's Rust package manager for the conda ecosystem, built on the rattler crates — a full Rust reimplementation of conda metadata, SAT solving, downloading, and installing that has since moved into the conda organization itself.
- [tar-codec](https://astral.sh/blog/tar-codec) - Astral's from-scratch Rust tar encoder/decoder that replaced uv's previous tar library from 0.13, roughly 2x faster and written against the parser-differential and TARmageddon (CVE-2025-62518) lessons so uv and pip see the same files.

### JavaScript and TypeScript

- [Astro 7](https://astro.build/blog/astro-7/) - Astro rewrote its `.astro` compiler in Rust, made its Rust-powered Markdown and MDX pipeline the default, and reports 15-61% faster builds across benchmark sites.
- [Biome](https://biomejs.dev/) - Rust web toolchain for formatting, linting, and code analysis, positioned as a faster alternative to common JavaScript tooling.
- [Deno 2.0](https://deno.com/blog/v2.0) - Rust-based JavaScript and TypeScript runtime with Node.js and npm compatibility, plus built-in formatter, linter, test runner, and task runner.
- [Lightning CSS](https://github.com/parcel-bundler/lightningcss) - Rust CSS parser, transformer, bundler, and minifier used by Parcel and other tools.
- [Next.js Compiler](https://nextjs.org/docs/architecture/nextjs-compiler) - Rust/SWC-based compiler that replaces Babel for individual files and Terser for minification in Next.js.
- [Oxc](https://oxc.rs/) - Rust JavaScript tooling stack covering parser, linter (`oxlint`), formatter, transformer, resolver, and minifier.
- [Rolldown](https://rolldown.rs/) - Rust Rollup-compatible bundler that shipped as Vite's single unified bundler in [Vite 8](https://vite.dev/blog/announcing-vite8), replacing its previous esbuild/Rollup split with 10-30x faster production builds while preserving Rollup plugin compatibility.
- [Rspack](https://rspack.rs/blog/announcing-1-0) - Rust Webpack-compatible bundler designed for progressive migration from Webpack.
- [SWC](https://swc.rs) - Rust platform for JavaScript and TypeScript compilation that replaces Babel; the base layer under the Next.js Compiler and many other tools.
- [Tailwind CSS v4](https://tailwindcss.com/blog/tailwindcss-v4) - New high-performance Tailwind engine using Rust-powered pieces and Lightning CSS, with substantially faster full and incremental builds.
- [Turbopack](https://nextjs.org/blog/next-13) - Vercel's Rust-based successor to Webpack, introduced through Next.js.
- [tsrs](https://blog.cloudflare.com/typescript-rust-port/) - Cloudflare, VoidZero, and Owner.com's agent-written Rust port of the TypeScript 7 compiler, incubated in Oxc: up to 8x faster type-checking than TypeScript 7.0 with about 70% less memory at equal checker workers, tracking the Go implementation as the spec, with optimizations already upstreamed into the TypeScript 7.1 beta.

### Ruby

- [Porting the YJIT Ruby Compiler to Rust](https://shopify.engineering/porting-yjit-ruby-compiler-to-rust) - Shopify ported Ruby's YJIT JIT compiler from C to Rust, shipping as the default in Ruby 3.2; the write-up covers fighting the borrow checker over cyclic compiler data structures and why Rust still won on development velocity and safety.

### PHP

- [Mago](https://github.com/carthage-software/mago) - Unified Rust PHP toolchain combining formatting, linting, static analysis, and architectural boundary checks to replace PHP-CS-Fixer, PHPStan, Psalm, and Deptrac; tracked against real codebases in continuous [PHP Toolchain Benchmarks](https://github.com/carthage-software/php-toolchain-benchmarks), reporting roughly 3.5x lower static-analysis memory than Psalm while deliberately trading higher memory via per-thread arena allocators for lint and format speed.
- [Laravel Rust](https://laravel.com/blog/introducing-laravel-for-rust) - Laravel's own beta port of the full-stack PHP framework to idiomatic Rust (Axum/Tokio, compile-time checked routes, validation, and queries), claiming near feature parity with Laravel PHP and 18x faster runs with lower CPU and memory in internal Laravel Cloud benchmarks.

### Cross-Ecosystem

- [mise](https://mise.jdx.dev) - Polyglot tool version manager and task runner in Rust (formerly rtx), a drop-in replacement for asdf, nvm, pyenv, rbenv, and direnv, with native backends steadily replacing asdf's shell-script plugins.
- [proto](https://github.com/moonrepo/proto) - Moonrepo's Rust-based multi-language toolchain manager, using WebAssembly plugins instead of shell scripts to version Node.js, Bun, Deno, Python, and other runtimes.

## Tools and Interop

Translators, migration platforms, and the FFI/interop machinery that makes incremental migration practical.

- [C2Rust](https://github.com/immunant/c2rust) - C-to-Rust translator and refactoring toolkit for migrating C code to Rust.
- [Corrode](https://github.com/jameysharp/corrode) - Older C-to-Rust translator, useful historical context for deterministic translation.
- [Crustify](https://arxiv.org/abs/2611.10394) - Repository-level generation of safe Rust bindings for C, ordered by dependencies and checked with coverage-guided equivalence and undefined-behavior tests, sanitizers, and Miri; one developer covered 41.9% of libgit2's and 42.8% of FFmpeg's public APIs.
- [ShiftCodex](https://shiftcodex.com/) - AI code migration platform built around translate, test, fix, and re-run loops.
- [behave](https://github.com/emirmrkaljevic/behave) - Black-box CLI compatibility tester that generates replayable YAML cases from `--help` and man pages and diffs stdout, stderr, and exit codes between an original binary and a rewrite; tested against `uutils` (`coreutils`, `findutils`, `sed`, `procps`), uncovering [49 upstream bug reports and 41 merged fixes](https://github.com/emirmrkaljevic/behave/blob/main/docs/upstream-findings.md).
- [Rust Anything](https://github.com/erkamyaman/rust-anything) - Open-source record-and-replay verification harness and MCP server for incremental Rust ports across 12 languages: it captures production inputs, outputs, and side effects, scaffolds FFI bindings (napi-rs, PyO3), and gates every ported unit on 100% behavioral parity — stdout, stderr, exit codes, and error types — alongside `cargo fmt`/`clippy`/`test` and anti-cheating scans that reject unverified `unsafe`, stubs, or hardcoded recorded answers. Documented runs include Prettier byte-for-byte on 17,224 of 17,224 recorded cases (CLI 3.63 s -> 0.20 s), json-server passing all 514 recorded HTTP cases at 115,000 vs 19,700 requests per second, and FFmpeg's libavutil matching 225,980 of 226,447 recorded C calls (467 skipped for undefined behavior), with candid regressions where single-call FFI crossings run slower (Maskito phone patterns at 0.52x); [InfoQ's write-up](https://www.infoq.com/news/2026/12/automated-rust-transcoding) rounds up the community debate on agent-driven migration trade-offs.
- [autocxx](https://github.com/google/autocxx) - Google's tool for calling C++ from Rust with a safe, generated binding layer, designed for incrementally introducing Rust into large C++ codebases such as Chromium.
- [crubit](https://github.com/google/crubit) - Google's bidirectional C++ and Rust interoperability tooling.
- [cxx](https://github.com/dtolnay/cxx) - Safe interop between Rust and C++ with a shared bridge definition and static analysis of the boundary.
- [bindgen](https://github.com/rust-lang/rust-bindgen) - Generates Rust FFI bindings from C and C++ headers, the first tool most migrations touch.
- [uniffi](https://github.com/mozilla/uniffi-rs) - Mozilla's toolkit for generating foreign-language bindings from Rust, used to ship Rust cores behind Kotlin, Swift, and Python APIs.
- [corrosion](https://github.com/corrosion-rs/corrosion) - CMake integration for Cargo, for adding Rust targets to existing C and C++ builds.
- [Rust/C++ Interop Initiative](https://github.com/rustfoundation/interop-initiative) - Rust Foundation initiative mapping and closing Rust/C++ interoperability gaps, the practical prerequisite for incremental C++ to Rust migration in large codebases.
- [CO3: Toward the Optimal FFI](https://mversic.github.io/co3/) - Design exploration of a bidirectional Rust/C FFI model: pure-Rust declarations for imports and exports of functions, statics, methods, and opaque types, with ownership transfer across the boundary and static monomorphization or runtime tag dispatch where C has no generics.
- [neon](https://github.com/neon-bindings/neon) - Safe Rust to Node.js bindings, the standard way to put a Rust core behind Electron desktop apps.
- [wasm-bindgen](https://github.com/wasm-bindgen/wasm-bindgen) - Rust to WebAssembly bindings, used to ship shared Rust cores into web apps and browser extensions such as Proton Pass.
- [MorphProof](https://github.com/nazeeh111/MorphProof) - Compares Python code with its Rust transformation using tests and minimized counterexamples.

## Research

Academic work on C-to-Rust translation, from LLM-assisted pipelines to program-analysis-guided migration.

- [C2RustXW](https://arxiv.org/abs/2603.28686) - C-to-Rust translation that combines program analysis, LLM translation, dependency-aware ordering, and execution-based validation.
- [EvoC2Rust](https://arxiv.org/abs/2508.04295) - Skeleton-guided framework for project-level C-to-Rust translation.
- [Rustine](https://arxiv.org/abs/2511.20617) - Repository-level C-to-Rust translation system targeting compilable, idiomatic, safer Rust with test-verified functional equivalence.
- [&inator](https://arxiv.org/abs/2604.17261) - Correct and precise C-to-Rust interface translation.
- [SafeTrans](https://arxiv.org/abs/2505.10708) - LLM-assisted C-to-Rust transpilation with iterative repair.
- [Automatically Translating C to Rust (CACM, November 2026 cover story)](https://cacm.acm.org/research/automatically-translating-c-to-rust/) - KAIST survey of the refinement-pass approach to C2Rust output: static analyses that replace scalar pointers, locks, tagged unions, and output parameters with safe idiomatic Rust, the remaining unsafe-feature checklist, and a measured look at LLM split-translate-check-fix workflows.
- [SACTOR](https://arxiv.org/abs/2503.12511) - LLM-driven multi-step C-to-Rust translation using static analysis.
- [RustMap](https://arxiv.org/abs/2503.17741) - Project-scale C-to-Rust migration using program analysis, LLMs, dependency guidance, and test feedback.
- [Re-Testing LLM-Based C-to-Rust Translations Against Their Original C](https://arxiv.org/abs/2611.23839) - Independent November 2026 evaluation of 34 translators, re-testing all 11 with runnable source and output: 160 defects, including 93 errors on ordinary inputs, while project-supplied checks accepted 86 defective translations.
- [LLM4C2Rust](https://arxiv.org/abs/2604.15485) - Retrieval-augmented C/C++ to Rust transpilation framework focused on memory safety.
- [Scylla](https://arxiv.org/abs/2412.15042) - Formalized translation of an applicative subset of C to safe Rust, targeting memory safety by construction rather than after-the-fact cleanup.
- [CNnotator](https://arxiv.org/abs/2606.21822) - LLM-guided synthesis of CN memory-safety annotations for C code, cutting the manual annotation effort needed to verify legacy C during migration.
- [MISRust](https://arxiv.org/abs/2605.23490) - Mapping of MISRA-C++ safety-critical coding guidelines to Rust, supporting qualification arguments for Rust in safety-critical migrations.

## Guides, Articles, and Talks

Practical write-ups on how teams actually run these migrations.

- [Memory-Unsafe Code Is a Liability](https://corrode.dev/blog/memory-safety/) - Corrode's 2026 essay on why memory safety is the lowest-hanging fruit in software security and where Rust fits in migration plans.
- [C++ to Rust Migration](https://blog.jetbrains.com/rust/2026/07/27/cpp-to-rust-migration/) - Luca Palmieri's guide to incremental C++ to Rust migration for large, active, customer-deployed systems.
- [Rewriting in Rust: Performance, Failures, 2026 Reality Check](https://blog.jetbrains.com/rust/2026/08/10/rewriting-in-rust/) - JetBrains survey of Rewrite It In Rust attempts, separating the projects where rewrites delivered measurable performance and safety wins from those that stalled or were abandoned.
- [A Year of Rust in ClickHouse](https://clickhouse.com/blog/rust) - Alexey Milovidov's account of integrating Rust into the 1.5M-line C++ ClickHouse codebase without a rewrite: the BLAKE3 beachhead, skim and PRQL experiments, and replacing the C++ Delta Lake reader with delta-kernel-rs — including hermetic builds, vendoring, MSan-instrumented Rust, and fuzzers catching panics in Rust libraries.
- [How to use Rust in ClickHouse: avoiding a full rewrite](https://clickhouse.com/blog/alexey-p99-2025-rust-in-clickhouse) - Annotated P99 CONF 2025 talk on why a large C++ codebase should adopt Rust incrementally: pick a rip-out-able component first, and expect 672 transitive dependencies, FFI ownership bugs, and sanitizer friction along the way.
- [Porting C to Rust for a Fast and Safe AV1 Media Decoder](https://www.memorysafety.org/blog/porting-c-to-rust-for-av1/) - Prossimo write-up on the goals and approach behind `rav1d`.
- [Making the rav1d Video Decoder 1% Faster](https://ohadravid.github.io/posts/2025-05-rav1d-faster/) - Performance case study on a C2Rust-derived port.
- [Translating bzip2 with C2Rust](https://trifectatech.org/blog/translating-bzip2-with-c2rust/) - Trifecta Tech Foundation write-up on translating bzip2 with C2Rust.
- [Rust Is Eating JavaScript](https://leerob.com/rust) - Lee Robinson's evolving survey of Rust replacing JavaScript tooling, updated in 2026 with Turbopack, Rolldown, Oxc, Biome, Rspack, Tailwind CSS v4, Deno, uv, and Ruff.
- [Using GPT-4 to Assist in C to Rust Translation](https://www.galois.com/articles/using-gpt-4-to-assist-in-c-to-rust-translation) - Galois experiment using GPT-4 for behavior-preserving refactoring in C2Rust output.
- [Function Argument Nullability Using an LLM](https://www.galois.com/articles/function-argument-nullability-using-an-llm) - Galois article on augmenting C2Rust migration analysis with an LLM.
- [Canonical Funded a PhD to Translate C to Rust. Ask Why.](https://www.beri.net/article/ai-c-to-rust-translation-residual-unsafe-code-canonical-phd) - Critical analysis of what AI C-to-Rust translation leaves behind, the residual-unsafe-code problem, and how Google's data argues for writing new safe code rather than translating the old corpus.
- [Ghosts in the Silicon: Fixing Memory Safety and Surviving Hardware Decay](https://josephhall.org/blog/wallach-mem-safety-sw-independence/) - Discussion with computer scientist Dan Wallach covering DARPA TRACTOR, the correctness-safety-idiomaticity trilemma of automated translation, and why manual rewrites cannot scale to the legacy C corpus.
- [How Turborepo is porting from Go to Rust](https://vercel.com/blog/how-turborepo-is-porting-from-go-to-rust) - Vercel's account of incrementally porting Turborepo from Go to Rust instead of a full rewrite: the Rust shim wrapping Go compiled as a C static library, JSON-over-FFI to shrink the interop surface, and the musl static-linking pitfalls that forced a two-binary design.
- [How Signal and WhatsApp deploy Rust to billions of Android and iOS devices](https://kerkour.com/rust-ios-android-signal-whatsapp) - Analysis of the two production architectures for shared Rust cores (whole-core vs targeted libraries), code-level walkthroughs of Signal's raw FFI bridge layers versus Proton's UniFFI, neon and Tauri for desktop, WebAssembly for browser extensions, and WhatsApp's differential-fuzzing, parallel-rollout migration playbook.
- [Cloudflare is rewriting everything in Rust](https://kerkour.com/rust-at-cloudflare) - Reconstruction of Cloudflare's decade-long proxy-stack migration from C and NGINX modules through Pingora to FL2, mapping which services are already Rust, which are in flight, and what remains C.
- [Rust in Peace: replacing vulnerable C++ components with Rust, one binding at a time](https://calif.io/research/rust-in-peace) - Calif's guide to incremental C++-to-Rust migration through memory-safe bindings: calling Rust from C++ via Crubit-generated bridges, a worked ICU4C example, where to draw the safety boundary, and the measured performance cost.

## Choosing Crates

A migration is not finished when the code compiles — the next question is which crates to build on. These are curated, opinionated answers from people who have spent serious time in the ecosystem.

- [blessed.rs](https://blessed.rs/crates) - Community-curated guide to the crates most often reached for per task, organized by domain; the standard answer to "which crate should I use".
- [stdx](https://github.com/rust-stdx/stdx) - Kerkour's extended-standard-library project: a curated, supply-chain-conscious set of crates designed to work from 2 KiB embedded targets up to large servers.
- [Lessons learned building stdx](https://kerkour.com/lessons-learned-building-stdx) - The design rationale behind stdx: why an extended standard library, heap-allocation discipline, and runtime-agnostic APIs.
- [Rust Cookbook](https://rust-lang-nursery.github.io/rust-cookbook/) - Practical recipes for common tasks using the best crate for each job, from the Rust Nursery.

## Adjacent Lists

- [Awesome Rust](https://github.com/rust-unofficial/awesome-rust) - Rust code and resources.
- [Awesome AI Rust Rewrites](https://github.com/malisper/awesome-ai-rust-rewrites) - The AI-assisted-rewrite-focused ancestor of this list.
- [Awesome Alternatives in Rust](https://github.com/TaKO8Ki/awesome-alternatives-in-rust) - Reimplementations and alternatives written in Rust.
- [Awesome Transpilers](https://github.com/milahu/awesome-transpilers) - Transpilers and source-to-source compilers.

## FAQ

Short answers grounded in the entries above; follow the links there for the full evidence.

**Should I rewrite my service in Rust?**
Wholesale rewrites are the exception, not the rule. The pattern this list keeps rewarding is incremental migration: Cloudflare ran Rust modules inside the old proxy through an adapter layer before cutover, Vercel wrapped the Go binary in a Rust shim rather than porting everything, and Calif's guide replaces only vulnerable C++ components, one binding at a time. Full rewrites appear when the incumbent is judged unfixable (Polymarket) or when a cheap, exact behavioral oracle exists (Anthropic replayed production traffic to a 99.6% match).

**Does migrating to Rust actually reduce vulnerabilities?**
Where it is measured, yes: Android memory-safety vulnerabilities fell below 20% of the total as Rust share grew, with roughly 1000x lower vulnerability density in Rust code than in C and C++. The caveat is translation quality: C2Rust-style output keeps large residual unsafe blocks, so translated code is not automatically safe — both Google analysis above and the beri.net critique of Canonical's funded PhD make that point.

**Can AI agents do the rewrite?**
They can write the code; verification is the bottleneck. Anthropic passed roughly 98% of its integration tests while initially matching only about a quarter of production inputs, and shadow-traffic replay closed the gap. The entries that succeed share one trait: an executable oracle (Ladybird's 52,898 test262 plus 12,461 native tests, pgrust's full PostgreSQL regression suite, WhatsApp's differential fuzzing) plus candid regression tracking.

**What does a rewrite cost?**
Published figures span orders of magnitude: Bun merged its Zig-to-Rust rewrite in about 11 days, GitHub's Copilot runtime port took 128 pull requests and roughly a $120K token bill, and Google's Zircon kernel effort ran to about 800K lines of safe Rust. Budget for the verification loop, not just the translation.

**How do I prove the rewrite behaves identically?**
The recurring toolbox: upstream test-suite parity (Grit, uutils), differential fuzzing (WhatsApp), shadow traffic with replayed outputs (Anthropic, Polymarket Nex), conversion torture testing (bcachefs), and byte-for-byte output checks (Ladybird, libgav1).

## Footnotes

This list is intentionally narrow. It is not a general Rust list, a general AI coding list, or a list of greenfield Rust projects. Scale and ambition matter: entries should replace a meaningful surface of an established system or demonstrate unusual migration scope. Small wrappers, plugins, and accelerators are out of scope even when they are useful and well built.

Good entries should show at least one serious validation signal: test results, compatibility target, benchmark data, migration log, source and target code links, or discussion of unsafe code and semantic gaps.

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). To steer the list's direction, join the [standing direction discussion](https://github.com/kevincouton/awesome-rust-migrations/issues/2); to propose content without opening a PR, use the [suggest-an-entry thread](https://github.com/kevincouton/awesome-rust-migrations/issues/3).

This list started as an expansion of malisper's Awesome AI Rust Rewrites (CC0), which is linked in Adjacent Lists above.
