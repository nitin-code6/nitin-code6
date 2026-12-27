<div align="center">

<picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/nitin-code6/nitin-code6/main/assets/hero-mobile.svg?v=8"><img src="./assets/hero.svg?v=8" width="804" alt="Nitin Kumar: Backend Engineer, AI Engineer, Full-Stack Developer. I build apps and AI that keep working, even when something goes wrong." /></picture>

<a href="https://nitincode.vercel.app/"><img src="./assets/btn-portfolio.svg?v=1" width="172" alt="Portfolio" /></a>
<a href="https://linkedin.com/in/nitbit07"><img src="./assets/btn-linkedin.svg?v=1" width="172" alt="LinkedIn" /></a>
<a href="mailto:nitbit710@gmail.com?subject=Hello%20Nitin"><img src="./assets/btn-email.svg?v=1" width="172" alt="Email" /></a>
<a href="https://x.com/Nitin_5432"><img src="./assets/btn-x.svg?v=1" width="172" alt="X" /></a>

</div>

I am a backend and AI engineer. I build the server side of products, add AI that is checked by clear rules, and plan for the day something breaks. **I am open to full-stack and applied AI roles.**

<div align="center">

<picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/nitin-code6/nitin-code6/main/assets/dashboard-mobile.svg?v=8"><img src="./assets/dashboard.svg?v=8" width="804" alt="282x API ingestion throughput gain (CodeArena), 108+ automated tests across SupportDesk and ReelFinder AI, 4 live applications, 700+ DSA problems solved. The ID badge has a QR code that opens nitincode.vercel.app" /></picture>

</div>

## Featured projects

Click a card to see the code, or open a live demo: [SupportDesk](https://supportdesk-frontend-ecgs.onrender.com/) · [ReelFinder AI](https://reelfinder-frontend.onrender.com/) · [FerryFlow](https://ferryflow.netlify.app/)

<div align="center">

<a href="https://github.com/nitin-code6/codearena"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/nitin-code6/nitin-code6/main/assets/project-codearena-mobile.svg?v=8"><img src="./assets/project-codearena.svg?v=8" width="804" alt="CodeArena: online judge and developer social platform. Latency 4,748 ms to 176 ms, throughput 0.2 to 56.4 req/s" /></picture></a>

<a href="https://github.com/nitin-code6/SupportDesk"><img src="./assets/project-supportdesk.svg?v=8" width="400" alt="SupportDesk: Support triage and escalation with AI that fails over safely" /></a>
<a href="https://github.com/nitin-code6/reelfinder-ai"><img src="./assets/project-reelfinder.svg?v=8" width="400" alt="ReelFinder AI: Finds and ranks promo clips in microdrama screenplays" /></a>
<a href="https://github.com/nitin-code6/ferryflow"><img src="./assets/project-ferryflow.svg?v=8" width="400" alt="FerryFlow: Real-time ferry booking with atomic seat locking" /></a>
<a href="https://github.com/nitin-code6/BatteryLife-AI"><img src="./assets/project-batterylife.svg?v=8" width="400" alt="BatteryLife AI: EV battery health and degradation modeling" /></a>
<a href="https://github.com/nitin-code6/AutoApply"><img src="./assets/project-autoapply.svg?v=8" width="400" alt="AutoApply: AI job search, Easy Apply and recruiter outreach with reply tracking" /></a>
<a href="https://github.com/nitin-code6/CiteFlow"><img src="./assets/project-citeflow.svg?v=8" width="400" alt="CiteFlow: Multi-tenant hybrid RAG that audits its own citations" /></a>

</div>

## Case studies

The problem, the approach and the engineering behind six projects. Click a name to open it.

<details>
<summary><b>CodeArena</b> &nbsp;Asynchronous online judge and developer platform</summary>
<br/>

**In plain words.** People send in code and the site runs it to check the answer. That used to make everyone wait. Now it says "got it" straight away and does the slow part in the background, like a restaurant taking your order before cooking it.

<div align="center">

<img src="./assets/case-codearena-1.svg?v=8" width="400" alt="CodeArena submission flow: validate, reply 202, queue, bounded workers, Judge0 with circuit breaker" />
<img src="./assets/case-codearena-2.svg?v=8" width="400" alt="CodeArena event flow: Kafka to feed and notification consumers" />

**[View the code](https://github.com/nitin-code6/codearena)**

</div>

**Built with** `Node.js` · `Express` · `MongoDB` · `Redis` · `Bull Queue` · `Kafka` · `SSE` · `Judge0` · `React` · `Redux` · `Gemini API`

**Problem.** Running user code through an external sandbox inside the HTTP request kept each submission open for several seconds, limiting throughput and slowing unrelated API traffic.

**Approach.** Separated request ingestion from execution. Submissions are validated, deduplicated, and queued, and the API returns `202 Accepted` while workers run the code. Social actions flow through Kafka to independent consumers, and a dedicated service delivers notifications over Server-Sent Events.

**Engineering highlights**
- Bull and Redis queue with idempotency keys, SHA-256 payload conflict detection, exponential backoff retries, and bounded worker concurrency
- Kafka pipeline with separate feed and notification consumer groups
- Atomic Redis Lua scripts for rate limiting and vote state, plus a Redis JWT revocation blocklist
- Circuit breakers around Judge0 and Gemini, with a resilience test suite
- Sandboxed execution for C++, Java, and JavaScript, and an AI assistant that gives hints without full solutions

**Measured result** (autocannon, submission endpoint)

| Metric | Synchronous baseline | Asynchronous design |
| :--- | ---: | ---: |
| Throughput | 0.2 req/s | **56.4 req/s** |
| Request latency | 4,748 ms | **175.93 ms** |

> [!NOTE]
> This is an API ingestion improvement (about 282x). Code execution still takes seconds in the background. The repository documents its own limits, including in-memory SSE state and a single Kafka partition.

</details>

<details>
<summary><b>SupportDesk</b> &nbsp;Support operations and diagnostic platform</summary>
<br/>

**In plain words.** When a customer has a problem, the first person to help often passes it on with details missing, and it bounces back. This tool makes sure everything needed is there first, and suggests what to do next.

<div align="center">

<img src="./assets/case-supportdesk-1.svg?v=8" width="400" alt="Ticket data: one third escalated, about 36% of those bounced, about 7x longer to resolve, satisfaction 4.01 to 2.43" />
<img src="./assets/case-supportdesk-2.svg?v=8" width="400" alt="PII scrub, then Gemini, Groq and a rule engine, plus the Escalation Quality Gate" />

**[View the code](https://github.com/nitin-code6/SupportDesk)** &nbsp;·&nbsp; **[Open the live app](https://supportdesk-frontend-ecgs.onrender.com/)** &nbsp;·&nbsp; **[Read the API docs](https://supportdesk-backend-ypdr.onrender.com/docs)**

</div>

**Built with** `Python` · `FastAPI` · `SQLAlchemy` · `PostgreSQL` · `React` · `TypeScript` · `Vite` · `Tailwind CSS` · `Docker` · `pytest` · `Gemini API` · `Groq`

**Problem.** In a case-study dataset of 1,444 tickets, one third were escalated to engineering and about 36% of those bounced back for configuration errors or missing information. Bounced tickets took roughly 7x longer to resolve, and customer satisfaction fell from 4.01 to 2.43 out of 5.

**Approach.** A diagnostic workbench for first-line agents: category-specific checklists, an Escalation Quality Gate that requires a complete handoff, a direct resolution workflow, and analytics on escalation variance across agents.

**Engineering highlights**
- AI triage copilot rotating between Gemini and Groq, with in-memory PII scrubbing before any request leaves the system
- Failover to the second provider and then to a deterministic rule engine, so the product works with no AI keys configured
- Optimistic concurrency locking, audit logs, and a documented PostgreSQL schema and indexing strategy
- 22 automated tests, including golden-dataset invariants and chaos tests for provider failure
- Deployed on Render with static site, Docker service, and managed PostgreSQL

</details>

<details>
<summary><b>ReelFinder AI</b> &nbsp;Promo discovery for microdrama screenplays</summary>
<br/>

**In plain words.** Short clips sell a show, but someone has to watch every episode to find them. Here AI picks the most gripping moments, and strict rules make sure each clip is real and the right length.

<div align="center">

<img src="./assets/case-reelfinder-1.svg?v=8" width="400" alt="Screenplay parser and LLM chain judging stakes, curiosity gaps and tension" />
<img src="./assets/case-reelfinder-2.svg?v=8" width="400" alt="Code-enforced limits, source timestamps, deduplication and a weighted score" />

**[View the code](https://github.com/nitin-code6/reelfinder-ai)** &nbsp;·&nbsp; **[Open the live app](https://reelfinder-frontend.onrender.com/)** &nbsp;·&nbsp; **[Read the API docs](https://reelfinder-backend.onrender.com/docs)**

</div>

**Built with** `Python` · `FastAPI` · `SQLAlchemy` · `PostgreSQL` · `React` · `Vite` · `Tailwind CSS` · `Groq` · `Gemini API` · `Docker`

**Problem.** Editors watch every episode to find 20 to 60 second moments that work as social ads. A good clip needs a strong hook, a cut at an unresolved peak, and enough context for a new viewer. Built for an AI generalist assignment.

**Approach.** Split responsibilities on purpose: the LLM judges narrative quality, and deterministic code enforces what LLMs are unreliable at.

| Task | LLM | Deterministic code |
| :--- | :--- | :--- |
| Narrative comprehension | Judges stakes, curiosity gaps, tension | None |
| Timecodes and bounds | Proposes candidate anchors | Enforces 20 to 60 second limits and source grounding; rejects invented timestamps |
| Deduplication | Identifies themes | Temporal overlap and similarity thresholds |
| Ranking | Scores raw qualitative factors | Weighted 0 to 100 composite of hook, cliffhanger, clarity, impact, continuity |

**Engineering highlights**
- Screenplay parser (regex state machine, PDF support) feeding a three-tier chain: Groq, then Gemini, then a heuristic fallback
- Human-in-the-loop review station with CSV and JSON export
- 86 automated tests, a reconciliation audit between database and exports, and a batch evaluation script
- Honest documentation of limitations and of where AI tools were used

</details>

<details>
<summary><b>BatteryLife AI</b> &nbsp;EV battery health and degradation modeling</summary>
<br/>

**In plain words.** Batteries wear out slowly, and it is hard to see from outside. This learns the pattern of ageing from past test data, then estimates how healthy a battery is and flags the odd ones.

<div align="center">

<img src="./assets/case-batterylife-1.svg?v=8" width="400" alt="LSTM-VAE learning a latent space from NASA and CALCE data" />
<img src="./assets/case-batterylife-2.svg?v=8" width="400" alt="Next.js, Express and FastAPI tiers" />

**[View the code](https://github.com/nitin-code6/BatteryLife-AI)**

</div>

**Built with** `PyTorch` · `Python` · `FastAPI` · `Next.js` · `React` · `TypeScript` · `Express` · `MongoDB` · `Docker`

**Problem.** Estimating battery State of Health and remaining life from raw cycling telemetry, and spotting abnormal cells early.

**Approach.** An LSTM Variational Autoencoder learns a latent representation of degradation. That latent space powers anomaly scoring, synthetic degradation generation, and health reports.

**Engineering highlights**
- Three tiers: Next.js dashboard, Express and TypeScript gateway with JWT and experiment tracking, and a FastAPI and PyTorch AI engine
- ETL for NASA (`.mat`) and CALCE (Excel) datasets, recovering missing capacity by numerically integrating current
- Hybrid anomaly score combining reconstruction error with latent distance (Mahalanobis and Euclidean)
- PCA and t-SNE latent views, drift analysis, and SOH, remaining-life, and maintenance reports
- One-command Docker Compose stack, CI workflow, and API and architecture docs

</details>

<details>
<summary><b>FerryFlow</b> &nbsp;Real-time ferry operations and booking</summary>
<br/>

**In plain words.** If two people tap the same seat at the same moment, only one gets it, and the other is told right away. Nobody arrives at the dock to find their seat double-booked.

<div align="center">

<img src="./assets/case-ferryflow-1.svg?v=8" width="400" alt="Atomic MongoDB booking: one buyer confirmed, one rejected" />
<img src="./assets/case-ferryflow-2.svg?v=8" width="400" alt="Token sessions and Razorpay signature checks" />

**[View the code](https://github.com/nitin-code6/ferryflow)** &nbsp;·&nbsp; **[Open the live app](https://ferryflow.netlify.app/)**

</div>

**Built with** `React` · `Vite` · `Tailwind CSS` · `Node.js` · `Express` · `MongoDB` · `Redis` · `Socket.IO` · `Razorpay` · `Playwright`

**Engineering highlights**
- Role-based access for admin, staff, and passengers
- Seat booking that prevents double reservation with atomic MongoDB operations, plus Socket.IO broadcasts to keep clients in sync
- Dual-token auth: short-lived access tokens and Redis-backed refresh tokens in HttpOnly cookies, with Google sign-in and email OTP
- Redis-backed rate limiting on auth routes and Zod validation on request bodies
- Razorpay payments with server-side signature verification and reconciliation when a user abandons checkout
- Playwright end-to-end tests for booking and authentication

</details>

<details>
<summary><b>CogniVault</b> &nbsp;Document question answering</summary>
<br/>

**In plain words.** Upload your PDFs, ask a question in normal language, and get an answer based on what they say.

<div align="center">

<img src="./assets/case-cognivault-1.svg?v=8" width="400" alt="PDF chunking, embedding and pgvector storage" />
<img src="./assets/case-cognivault-2.svg?v=8" width="400" alt="Guardrails and an LLM router choosing retrieval, tool call or direct answer" />

**[View the code](https://github.com/nitin-code6/cognivault)**

</div>

**Built with** `React` · `Node.js` · `Express` · `Python` · `FastAPI` · `PostgreSQL` · `pgvector` · `Gemini API` · `Docker`

**Approach.** PDFs are chunked (500 characters, 50 overlap), embedded, and stored in PostgreSQL with pgvector. An LLM router decides whether a query needs retrieval, a tool call, or a direct answer, and retrieved chunks ground the Gemini response.

**Engineering highlights**
- Node.js gateway with input guardrails, separated from a Python and FastAPI AI service
- Cosine-similarity retrieval (top 3 chunks) inside PostgreSQL, avoiding a separate vector database at this scale
- Automated evaluation script for relevance and faithfulness, pytest unit tests, and Docker Compose setup
- Documented limits: PDF only, fixed-size chunking, string-match injection guardrails. Source citations and streaming are in progress

</details>

## More projects

| Project | What it does |
| :--- | :--- |
| **[Rentora](https://github.com/nitin-code6/rentora)** ([live](https://rentora231.netlify.app/)) | Rent a home, book it and report repairs in one place<br/><sub>Bookings, live chat, repair tracking</sub> |
| **[EdgeMatch](https://github.com/nitin-code6/EdgeMatch-)** | Anonymous chat that only the two people can read<br/><sub>End-to-end encryption, on-device ML</sub> |
| **[RxGuard](https://github.com/nitin-code6/RxGuard)** | Spots medicines that should not be taken together<br/><sub>Rule-based checks, append-only history</sub> |
| **[CampusBaazar](https://github.com/nitin-code6/CampusBaazar)** | Marketplace for students of the same college<br/><sub>Seller approval, Redis cache</sub> |
| **[TruckHub](https://github.com/nitin-code6/TruckHub)** | Sends out trucks and follows them on the road<br/><sub>GPS tracking, routing</sub> |
| **[DevConnector](https://github.com/nitin-code6/devconnector)** | Social network for developers<br/><sub>Profiles, posts, JWT auth</sub> |
| **[OS Visualizer](https://github.com/nitin-code6/OS-VISUALIZER)** ([live](https://cpulab.vercel.app)) | Shows how a CPU schedules work<br/><sub>Round Robin, SJF, FCFS, Gantt charts</sub> |
| **[Dialysis Dashboard](https://github.com/nitin-code6/dialysis-session-dashboard)** | Tracks patient dialysis sessions<br/><sub>Anomaly detection</sub> |
| **[AlgoCore](https://github.com/nitin-code6/AlgoCore)** | Data structures and algorithms library<br/><sub>C++, interactive CLI</sub> |
| **[ParkingLotManager](https://github.com/nitin-code6/ParkingLotManager)** | Parking lot low-level design<br/><sub>C++, polymorphic pricing</sub> |
| **[DocumentEditor](https://github.com/nitin-code6/DocumentEditor)** | Editor built to practise design patterns<br/><sub>C++, SOLID</sub> |

## Skills

| Area | Tools |
| :--- | :--- |
| **Languages** | Python, TypeScript, JavaScript, C++, C, SQL |
| **Backend** | Node.js, Express, FastAPI, Socket.IO, GraphQL |
| **Frontend** | React, Next.js, Redux, Tailwind CSS, Vite |
| **Data and messaging** | PostgreSQL, MongoDB, Redis, Kafka, pgvector, MySQL, SQLite |
| **AI** | PyTorch, Gemini API, Groq, RAG, MCP |
| **DevOps and testing** | Docker, GitHub Actions, pytest, Playwright, Jest, Render, Vercel, Netlify |

<details>
<summary><b>See which case studies use which tools</b></summary>
<br/>

<div align="center">

<picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/nitin-code6/nitin-code6/main/assets/tech-usage-mobile.svg?v=8"><img src="./assets/tech-usage.svg?v=8" width="804" alt="Which case studies use which tools: React in 6 of 6; Express in 4 of 6; Gemini API in 4 of 6; Python in 4 of 6; FastAPI in 4 of 6; Docker in 4 of 6; Node.js in 3 of 6; MongoDB in 3 of 6; PostgreSQL in 3 of 6; Vite in 3 of 6; Tailwind CSS in 3 of 6; Redis in 2 of 6; SQLAlchemy in 2 of 6; TypeScript in 2 of 6; Groq in 2 of 6" /></picture>

</div>

</details>

## How I work

- **Design for failure.** Backup plans come first, so one broken part does not stop everything.
- **Let code do code's job.** In AI features, models handle judgment and fixed rules enforce the limits.
- **Measure, then claim.** I benchmark changes and write the limits next to the results.
- **Document decisions.** Projects ship with architecture notes and trade-offs.

## Activity

<div align="center">

<picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/nitin-code6/nitin-code6/main/assets/activity/city-mobile.svg?v=8"><img src="./assets/activity/city.svg?v=8" width="804" alt="Contribution city: one building per day of the past year, taller when busier" /></picture>

<img src="./assets/activity/streak.svg?v=8" width="400" alt="Current and longest contribution streak" />
<img src="./assets/activity/growth.svg?v=8" width="400" alt="Contributions month by month" />

<br/>
<sub>Redrawn every day from GitHub data.</sub>

</div>

<div align="center">

<picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/nitin-code6/nitin-code6/main/assets/hobbies-mobile.svg?v=8"><img src="./assets/hobbies.svg?v=8" width="804" alt="Off the keyboard, starring a cartoon of Nitin: cricket, chess against a robot, gym, badminton, learning to swim, movies with popcorn, and crime books." /></picture>

</div>

## Let's connect

<div align="center">

<picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/nitin-code6/nitin-code6/main/assets/connect-mobile.svg?v=8"><img src="./assets/connect.svg?v=8" width="804" alt="A cartoon of Nitin smiling and waving: Hi! Let's talk. Let's build something that holds up. Open to opportunities and collaborations in full-stack development and applied AI." /></picture>

<a href="mailto:nitbit710@gmail.com?subject=Hello%20Nitin"><img src="./assets/connect-email.svg?v=8" width="400" alt="Send me an email: nitbit710@gmail.com" /></a>
<a href="https://linkedin.com/in/nitbit07"><img src="./assets/connect-linkedin.svg?v=8" width="400" alt="Talk about a role on LinkedIn" /></a>

</div>
