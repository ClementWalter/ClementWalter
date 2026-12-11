<div align="center">

# hey, I'm Clément

<a href="https://github.com/ClementWalter">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=18&duration=2800&pause=900&color=0969DA&center=true&vCenter=true&width=620&lines=PhD+in+maths+%E2%86%92+engineer+%E2%86%92+founder;doing+deep+learning+since+2019;scaling+confidential+DeFi+%40+Zama;prev+cofounder+%40+Kakarot+zkEVM;own+your+connectors.;all+your+agents%2C+one+shared+history." alt="typing intro" />
</a>

<p>
  <a href="https://x.com/ClementWalter"><img src="https://img.shields.io/badge/-@ClementWalter-000?style=flat&logo=x&logoColor=white" alt="X" /></a>
  <a href="https://www.linkedin.com/in/clementwalter/"><img src="https://img.shields.io/badge/-LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://www.zama.org"><img src="https://img.shields.io/badge/-Zama-FFD208?style=flat&logoColor=black" alt="Zama" /></a>
  <img src="https://komarev.com/ghpvc/?username=ClementWalter&style=flat&color=555555&label=visits" alt="profile visits" />
</p>

</div>

### ⚡ now

- **Confidential DeFi at [Zama](https://www.zama.org).** FHE-powered vaults and tokens where every depositor's position stays confidential onchain, yet composable with the rest of DeFi. Try it at [app.zama.org](https://app.zama.org).
- **Agent-native tooling.** I give my agents the same accounts I use, through small CLIs I own, so I can switch harnesses and still keep my setup. **Own your connectors.**
- **One history across agents.** [one-conv](https://github.com/ClementWalter/one-conv-cli) puts Claude Code, Codex, Cursor, ChatGPT and the rest in one searchable history, with live messaging between running sessions.
- **On my mind:** the post-quantum migration of crypto, keeping your own brain switched on as AI takes over the typing ([test-me](https://github.com/ClementWalter/test-me)), and what AI builds next once it moves from code to atoms.

### 🛠 featured

<table>
<tr>
<td width="50%" valign="top">

**[one-conv-cli](https://github.com/ClementWalter/one-conv-cli)** &nbsp;![stars](https://img.shields.io/github/stars/ClementWalter/one-conv-cli?style=flat&label=%E2%98%85&color=555)<br/>
All your LLM providers, one shared history. Search, pack and port threads across harnesses, and message live sessions on this machine or any other.

</td>
<td width="50%" valign="top">

**[test-me](https://github.com/ClementWalter/test-me)** &nbsp;![stars](https://img.shields.io/github/stars/ClementWalter/test-me?style=flat&label=%E2%98%85&color=555)<br/>
A Claude Code plugin that makes you prove you understand a plan before Claude runs it. It works against the "slopacalypse": approving plans without reading them.

</td>
</tr>
<tr>
<td valign="top">

**[keras-fsl](https://github.com/few-shot-learning/Keras-FewShotLearning)** &nbsp;![stars](https://img.shields.io/github/stars/few-shot-learning/Keras-FewShotLearning?style=flat&label=%E2%98%85&color=555) <sub>2019</sub><br/>
State-of-the-art few-shot and metric learning in TensorFlow 2, designed for production use, not only papers. 200+ stars and 40 forks, years before "AI" meant LLMs.

</td>
<td valign="top">

**[mermoz](https://github.com/ClementWalter/mermoz)** &nbsp;![stars](https://img.shields.io/github/stars/ClementWalter/mermoz?style=flat&label=%E2%98%85&color=555)<br/>
A fast, local-first, agent-native email client for macOS that treats email as issues.

</td>
</tr>
<tr>
<td valign="top">

**[thread-gpt](https://github.com/ClementWalter/thread-gpt)**<br/>
A local chat UI for Claude Code where any line of an answer can start a nested, foldable thread.

</td>
<td valign="top">

**[worktree-cli](https://github.com/ClementWalter/worktree-cli)**<br/>
Git worktrees in one place, plus a garbage collector for what they leave behind. It once freed 400 GB of anvil caches.

</td>
</tr>
</table>

### 🔐 zk: client-side proving

Three provers I wrote or co-wrote on [Stwo](https://github.com/starkware-libs/stwo) (Circle STARKs over M31) are on the [ethproofs client-side proving benchmarks](https://ethproofs.org/csp-benchmarks). **cairo-m and stark-v are the fastest general-purpose zkVMs there**, ahead of Jolt, Miden and RISC Zero.

| | what | SHA-256, 128 B | SHA-256, 2 KB |
|---|---|---|---|
| **[cairo-m](https://github.com/kkrt-labs/cairo-m)** | mobile-first Cairo zkVM, co-built at Kakarot | **1.3 s** prove · 10 ms verify | 2.5 s |
| **[stark-v](https://github.com/ClementWalter/stark-v)** | general-purpose RISC-V rv32im zkVM | 1.8 s prove · 17 ms verify | **2.1 s** |
| **[rookie-numbers](https://github.com/ClementWalter/rookie-numbers)** | hand-written Stwo AIRs and prover configs, chasing 10 MHz | 4.8 s prove | 4.8 s |

<sub>Figures from ethproofs.org, Nov 2026. For comparison, Jolt takes 1.5 s / 3.4 s and RISC Zero 18.5 s.</sub>

### 🔌 the connector fleet

Small, read-first CLIs, each with an agent skill, that turn my real accounts into tools. Most also ship as Claude Desktop extensions through [mcp-bridge](https://github.com/ClementWalter/mcp-bridge).

| | |
|---|---|
| **messaging** | [slack-user](https://github.com/ClementWalter/slack-user-cli) · [whatsapp](https://github.com/ClementWalter/whatsapp-cli) · [tg](https://github.com/ClementWalter/tg-cli) · [imessage](https://github.com/ClementWalter/imessage-cli) · [email](https://github.com/ClementWalter/email-cli) |
| **work** | [notion](https://github.com/ClementWalter/notion-cli) · [gdrive](https://github.com/ClementWalter/gdrive-cli) · [merkl](https://github.com/ClementWalter/merkl-cli) · [batchers](https://github.com/ClementWalter/batchers-cli) · [oz-audits](https://github.com/ClementWalter/oz-audits-cli) |
| **reading** | [x](https://github.com/ClementWalter/x-cli) · [cafeyn](https://github.com/ClementWalter/cafeyn-cli) · [milibris](https://github.com/ClementWalter/milibris-cli) · [franc-tireur](https://github.com/ClementWalter/franc-tireur-cli) · [deezer](https://github.com/ClementWalter/deezer-cli) |
| **French admin** | [impots](https://github.com/ClementWalter/impots-cli) · [caf](https://github.com/ClementWalter/caf-cli) · [pajemploi](https://github.com/ClementWalter/pajemploi-cli) · [laposte](https://github.com/ClementWalter/laposte-cli) · [ecoledirecte](https://github.com/ClementWalter/ecoledirecte-cli) · [doctolib](https://github.com/ClementWalter/doctolib-cli) · [monoprix](https://github.com/ClementWalter/monoprix-cli) |
| **plumbing** | [mcp-bridge](https://github.com/ClementWalter/mcp-bridge) · [privacy-guard](https://github.com/ClementWalter/privacy-guard) · [transcribe](https://github.com/ClementWalter/transcribe-cli) · [osascript](https://github.com/ClementWalter/macos-osascript-cli) |

### 🚢 recently shipped

<!-- RECENT:START -->
- [**one-conv-cli**](https://github.com/ClementWalter/one-conv-cli) — All your LLM providers, one shared history <sub>Dec 11 · ★22</sub>
- [**ecoledirecte-cli**](https://github.com/ClementWalter/ecoledirecte-cli) — Terminal CLI for EcoleDirecte: grades, homework, timetable and messages via the private API (uv single-file, macOS Keychain auth, handles 2FA) <sub>Dec 11 · ★1</sub>
- [**slack-user-cli**](https://github.com/ClementWalter/slack-user-cli) — Slack User CLI — terminal access to Slack using browser session credentials <sub>Dec 11 · ★3</sub>
- [**merkl-cli**](https://github.com/ClementWalter/merkl-cli) — Read Merkl incentive campaigns, cancellations and their confidential airdrops from the terminal <sub>Dec 10</sub>
- [**worktree-cli**](https://github.com/ClementWalter/worktree-cli) — Create git worktrees in one place and garbage-collect what they leave behind (build output, trunk caches, anvil state) <sub>Dec 04</sub>
- [**gdrive-cli**](https://github.com/ClementWalter/gdrive-cli) — Google Drive gateway CLI — docs, sheets, search, multi-account OAuth <sub>Dec 02</sub>
<!-- RECENT:END -->

### 🧭 previously

- **Co-founder of [Kakarot zkEVM](https://github.com/kkrt-labs).** We built an EVM in Cairo, then [keth](https://github.com/kkrt-labs/keth), an Ethereum execution client in Cairo Zero, written almost entirely by AI and checked with hypothesis-based differential testing back in 2024.
- **More ZK tooling:** [cairo-vm-df](https://github.com/ClementWalter/cairo-vm-df) and [gas-benchmark](https://github.com/ClementWalter/gas-benchmark).
- **Deep learning since 2019:** few-shot and metric learning, open-sourced as [keras-fsl](https://github.com/few-shot-learning/Keras-FewShotLearning).

### 🎓 research

**PhD in applied mathematics**, Université Paris Diderot (Sorbonne Paris Cité), 2016, advised by Josselin Garnier.
Thesis: [*Using Poisson processes for rare event simulation*](https://theses.fr/2016USPCC304).

- [Moving Particles: a parallel optimal multilevel splitting method](https://arxiv.org/abs/1405.2800) (2014)
- [Point process-based Monte Carlo estimation](https://arxiv.org/abs/1412.6368) (2014)
- [Rare event simulation and splitting for discontinuous random variables](https://arxiv.org/abs/1507.00919) (2015)

### 📊 activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg" />
  <img src="assets/stats-light.svg" alt="GitHub stats" />
</picture>
&nbsp;
<a href="https://git.io/streak-stats"><img src="https://streak-stats.demolab.com?user=ClementWalter&hide_border=true&background=00000000&ring=0969DA&fire=0969DA&currStreakLabel=0969DA" alt="GitHub streak" height="150" /></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ClementWalter/ClementWalter/output/github-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/ClementWalter/ClementWalter/output/github-snake.svg" alt="contribution snake" />
</picture>

<sub>A daily Action refreshes the stats card and the shipped list. Neither is edited by hand.</sub>

</div>
