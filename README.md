<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg"><img src="assets/header-light.svg" width="100%" alt="Kwitonda Sam Divin. Senior full-stack and mobile engineer in Kigali, Rwanda. From the first screen to the database behind it. Lead Frontend and Mobile at Integospaces, COO at Qerious Labs LTD. Building since 2022. Open to work."></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/band-dark.svg"><img src="assets/band-light.svg" width="100%" alt="Tools in daily use: TypeScript, Next.js, React, NestJS, PostgreSQL, Expo, Flutter, GSAP, Tailwind CSS, Node.js, Redis, Prisma, Docker, Three.js."></picture>
</p>

I'm **Sam**, a senior full-stack and mobile engineer in Kigali, Rwanda. I have been building software since 2022, and most of it has been software people trust with money and membership: cooperatives, savings groups, cross-border transfers and multi-store commerce. In products like these a wrong balance costs someone real money and costs the product its trust, so I build for the record to be right for everyone who reads it.

I take products from the first screen to the database behind it: interfaces people enjoy using, APIs that enforce the rules, mobile apps that ship, and the tests and documents that let a team keep going after I hand over.

I lead frontend and mobile engineering at **Integospaces** and I'm COO of **[Qerious Labs LTD](https://qeriouslabs.rw)**, an AI-first product studio in Kigali.

**Open to work:** senior full-stack or mobile roles, and contract projects through Upwork.

<p>
<a href="https://www.linkedin.com/in/kwitonda-sam-divin/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" width="24%" alt="LinkedIn"></picture></a>
<a href="https://www.upwork.com/freelancers/~01158a0f0d1ef0b192"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-upwork-dark.svg"><img src="assets/btn-upwork-light.svg" width="24%" alt="Upwork"></picture></a>
<a href="https://x.com/samdivink"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-x-dark.svg"><img src="assets/btn-x-light.svg" width="24%" alt="X"></picture></a>
<a href="https://www.instagram.com/samdivin_/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-instagram-dark.svg"><img src="assets/btn-instagram-light.svg" width="24%" alt="Instagram"></picture></a>
</p>

<p align="center">
<a href="#what-i-do">What I do</a> &nbsp;·&nbsp;
<a href="#selected-work">Selected work</a> &nbsp;·&nbsp;
<a href="#stack">Stack</a> &nbsp;·&nbsp;
<a href="#how-i-work">How I work</a> &nbsp;·&nbsp;
<a href="#from-first-call-to-hand-over">Process</a> &nbsp;·&nbsp;
<a href="#experience">Experience</a> &nbsp;·&nbsp;
<a href="#questions-people-ask">Questions</a> &nbsp;·&nbsp;
<a href="#contact">Contact</a>
</p>

<br>

## What I do

Nine disciplines, one engineer. Each can stand alone on a team; together they mean a feature does not wait on three people.

### Product engineering, end to end

I can carry a feature from a rough idea to something running in production: the screen, the endpoint behind it, the table behind that, the test that keeps it honest and the note that explains it.

- Scoping a feature into steps that can ship separately, each leaving the product working
- Web, mobile and API built against one shared contract, so the clients never disagree
- Moving a live product onto a new architecture piece by piece, with every existing test still passing at each step

### Frontend engineering

Next.js and React, with TypeScript throughout. I care about the parts people feel but rarely name: how soon the first screen appears, whether a form forgives a mistake, whether the page still works on a small phone, in a second language, with a keyboard.

- Next.js App Router, server components and server-side data fetching
- Design systems on Tailwind CSS, Radix UI and shadcn/ui
- Internationalisation: I have shipped one product in English, Kinyarwanda and French, including display headings that still fit when a word is twice as long
- Accessibility as a default: keyboard paths, contrast, real labels, reduced motion
- Image pipelines and lean bundles, so pages stay fast on ordinary phones and connections

### Interface motion

Motion is part of how an interface explains itself. I use GSAP with ScrollTrigger, Framer Motion and Three.js for pinned scroll sequences, staggered type, shape morphs and 3D scenes.

- Scroll-driven storytelling that still reads as a plain page when motion is off
- Animation that explains what changed, never decoration that delays the content
- Every sequence built to switch off cleanly for people who ask for less motion

### Mobile engineering

React Native with Expo, and Flutter. The mobile app is a first-class client of the same API as the website, with its own navigation patterns, not a shrunken web page.

- Expo Router and Reanimated on React Native; Flutter where a project calls for it
- Session tokens in the device's secure storage, never in plain app storage
- Shared contracts and validation between web and mobile
- Android and iOS builds from one codebase

### Backend and API engineering

NestJS and Node.js. I design APIs so the rules live on the server: who may do what, what counts as confirmed, and what can never be changed.

- Authentication, sessions, roles and permission guards
- Validation with Zod, plus size and shape limits on every request
- Rate limiting, cross-site forgery protection and error messages that reveal nothing internal
- Background jobs and queues with BullMQ; realtime features with Socket.IO
- Integrations: payments, email, SMS, messaging and social sign-in, including signed webhooks

### Data and integrity

PostgreSQL first. For financial products I design the schema so history is append-only: a confirmed entry is never edited, a correction is a new linked entry, and the database itself refuses anything else.

- Schema design, migrations, constraints and triggers
- Idempotent writes, so a request that is retried never posts twice
- Prisma and Drizzle ORM where they help, plain SQL where it is clearer
- Redis for caching and queues; Firebase where a project calls for it

### Security-minded engineering

I treat every client as untrusted input, write down who might attack a system and how, and then test it that way.

- Threat models kept next to the code and updated with it
- Test suites that attack the API: forged sessions, cross-site requests, hostile payloads, attempts to dodge limits
- No secrets in repositories, and audit trails that cannot be edited or deleted
- Each protection is removed on purpose once, to prove its test fails

### Technical leadership

At Integospaces I lead the frontend and mobile work. To me, leading means the team ships small reviewed changes, the conventions are written down, and nobody has to ask how something works because the document already says.

- Pull-request workflow, review checklists and CI that runs the same checks everyone runs locally
- Architecture notes, API catalogues and setup guides that stay current
- Large rewrites broken into steps that each leave the product working

### Operations and delivery

As COO of Qerious Labs I also run the delivery side of a studio: scoping work, planning it into steps a client can see, and being straight about what is finished and what is not.

<br>

## Selected work

Seven products. Open any case study for the problem, my part and the engineering behind it.

<a href="https://integospaces.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-integospaces-dark.svg"><img src="assets/work-integospaces-light.svg" width="100%" alt="Integospaces. Digital infrastructure for modern cooperatives: members, savings, loans and governance in one place. Role: Lead Frontend and Mobile Engineer. Live at integospaces.com. Stack: Next.js, NestJS, PostgreSQL."></picture></a>

<details>
<summary><b>Case study: Integospaces</b></summary>
<br>

**The problem.** A cooperative runs on its members, their savings, their loans and the decisions they take together. Too often that lives in spreadsheets and paper that only one person can read.

**The product.** Digital infrastructure for modern cooperatives: members, savings, loans and governance in one place.

**My part.** I lead frontend and mobile engineering: the web application that members and administrators use, and the mobile app.

**Stack.** Next.js, NestJS, PostgreSQL.

**Code.** Private company repository. Live at [integospaces.com](https://integospaces.com).

</details>

<br>

<a href="https://ibimina.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-ibimina-dark.svg"><img src="assets/work-ibimina-light.svg" width="100%" alt="Ibimina. Shared, trustworthy records for Rwandan savings groups. One person writes, another confirms. Built: website, web app, API, mobile app. Live at ibimina.com. Stack: Next.js, NestJS, PostgreSQL, Expo."></picture></a>

<details>
<summary><b>Case study: Ibimina</b></summary>
<br>

**The problem.** A Rwandan savings group (an *ikimina*) keeps its money record in one notebook, held by one person. When a page goes missing or a number is disputed, the group's trust goes with it.

**The product.** One record every member can read. Contributions, loans, payouts and meetings are written by one person and confirmed by another. Pending entries never count towards a balance, and confirmed history cannot be quietly changed. Loans follow rules the group publishes, with independent approvals. It works in English, Kinyarwanda and French.

**What I built.**

- The public website in three languages, with scroll-driven motion and display headings that resize themselves to fit a 360-pixel phone in every language
- The web app for members and community officers, and a super-admin console for the platform
- The API in NestJS: one authoritative server for the website and the mobile app
- The PostgreSQL schema, where confirmed financial history is append-only and enforced by database triggers
- The mobile app in Expo, on the same API, with session tokens in secure storage
- Transactional emails, with a shared layout that holds up in dark mode and older mail clients

**Engineering notes.**

- Every financial write carries a unique request ID with a stored receipt, so a retried request never posts twice
- Web pages never read the database; they ask the API as the signed-in member, so every client obeys the same rules
- Rate limits, cross-site forgery checks and request-shape limits run before any endpoint does
- A security test suite attacks the API the way a hostile client would, and runs in CI with the acceptance tests on every pull request
- The threat model, API catalogue and architecture notes live in the repository

**Stack.** Next.js, React, NestJS, PostgreSQL, Expo, GSAP, Zod.

**Code.** Private repository. Public website at [ibimina.com](https://ibimina.com).

</details>

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-tapgura-dark.svg"><img src="assets/work-tapgura-light.svg" width="100%" alt="TapGura. Multi-tenant commerce: anyone can open a store, and shoppers browse every store in one place. Built: storefronts, admin, mobile app. Private repository. Stack: NestJS, Expo, Redis."></picture>

<details>
<summary><b>Case study: TapGura</b></summary>
<br>

**The problem.** A small seller wants a shop online without building one, and a shopper wants to browse many shops without visiting each. Multi-tenant commerce has to give both, while keeping every store's products, staff and orders its own.

**The product.** Anyone can open a store, and shoppers browse every store in one place.

**What I built.** Storefronts, the admin for store owners and the mobile app.

**Stack.** NestJS, Expo, Redis.

**Code.** Private repository.

</details>

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-mojoo-dark.svg"><img src="assets/work-mojoo-light.svg" width="100%" alt="Mojoo. Cross-border transfers: send money home and know it arrived. Built: web app, API, mobile app. Private repository. Stack: Next.js, NestJS, Flutter."></picture>

<details>
<summary><b>Case study: Mojoo</b></summary>
<br>

**The problem.** Sending money across a border is only half the job. The sender also needs to know it arrived.

**The product.** Cross-border transfers: send money home and know it arrived.

**What I built.** The web app, the API and the mobile app.

**Stack.** Next.js, NestJS, Flutter.

**Code.** Private repository.

</details>

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-sawa-dark.svg"><img src="assets/work-sawa-light.svg" width="100%" alt="Sawa Trust Network. A consent-based trust passport with verifiable credentials and selective disclosure. Built: API and web app. Private repository. Stack: NestJS, Next.js, PostgreSQL."></picture>

<details>
<summary><b>Case study: Sawa Trust Network</b></summary>
<br>

**The problem.** Proving something about yourself usually means handing over far more than the question asked for.

**The product.** A consent-based trust passport. Credentials can be verified, and their holder chooses what to disclose and to whom.

**What I built.** The API and the web app.

**Stack.** NestJS, Next.js, PostgreSQL.

**Code.** Private repository.

</details>

<br>

<a href="https://github.com/CareBraids/Braids"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-carebraids-dark.svg"><img src="assets/work-carebraids-light.svg" width="100%" alt="CareBraids. Brand website for braiding fibres made for healthier hair, with editorial layout and motion. Public repository. Stack: Next.js, Framer Motion."></picture></a>

<details>
<summary><b>Case study: CareBraids</b></summary>
<br>

**The brief.** A brand website for braiding fibres made for healthier hair.

**What I built.** The website, with an editorial layout and motion.

**Stack.** Next.js, Framer Motion.

**Code.** Public: [CareBraids/Braids](https://github.com/CareBraids/Braids).

</details>

<br>

<a href="https://qeriouslabs.rw"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/work-qeriouslabs-dark.svg"><img src="assets/work-qeriouslabs-light.svg" width="100%" alt="Qerious Labs. Website for the AI-first product studio I help run. Live at qeriouslabs.rw. Stack: Next.js, GSAP, Three.js."></picture></a>

<details>
<summary><b>Case study: Qerious Labs</b></summary>
<br>

**The brief.** The website for the AI-first product studio I help run.

**What I built.** The studio website, with scroll motion and 3D scenes.

**Stack.** Next.js, GSAP, Three.js.

**Live.** [qeriouslabs.rw](https://qeriouslabs.rw)

</details>

<br>

<sub>Most client and company code is private. I'm happy to walk through architecture and code in an interview.</sub>

<br>

## Stack

The tools I reach for, by the job they do.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" width="100%" alt="Languages: TypeScript, JavaScript, Dart, SQL. Web: Next.js, React, Tailwind CSS, Radix UI, shadcn/ui, Vite. Motion: GSAP, Framer Motion, Three.js. Mobile: React Native, Expo, Flutter. Backend: NestJS, Node.js, Express, Socket.IO, BullMQ. Data: PostgreSQL, Prisma, Drizzle ORM, Redis, Firebase. Quality: Jest, Vitest, Zod. Delivery: Git, GitHub, GitHub Actions, Docker.">
</picture>

<details>
<summary><b>The same list as text</b></summary>
<br>

| Area | Tools |
| --- | --- |
| **Languages** | TypeScript, JavaScript, Dart, SQL |
| **Web** | Next.js, React, Tailwind CSS, Radix UI, shadcn/ui, Vite |
| **Motion** | GSAP and ScrollTrigger, Framer Motion, Three.js |
| **Mobile** | React Native, Expo, Expo Router, Reanimated, Flutter |
| **Backend** | NestJS, Node.js, Express, Socket.IO, BullMQ |
| **Data** | PostgreSQL, Prisma, Drizzle ORM, Redis, Firebase |
| **Quality** | Jest, Vitest, Zod |
| **Delivery** | Git, GitHub, GitHub Actions, Docker |

</details>

<br>

## How I work

**The server is the source of truth.** Permissions, money and balances are enforced by the API, never only by the screen. A client can be wrong or hostile; the record cannot.

**One API for every client.** Web and mobile run on the same backend and the same contracts, so they never disagree about what is true.

**History is not edited.** In financial software a confirmed entry stays as it was written. A correction is a new entry that points at the old one, and the database enforces it.

**Small steps that each work.** I break large changes into steps that can be reviewed alone and that leave the product running after every one.

**Design with real content, in every language.** A layout is only finished when the longest real word fits on the smallest real phone.

**Motion with a purpose.** Animation explains what changed, and it respects reduced-motion settings, keyboards and contrast.

**Tested the way it will be attacked.** Beyond checking that features work, I write tests that try to break the rules, and I prove each one can fail.

**Plain words.** Error messages, interface text and documentation are written for the person reading them, not for the person who wrote the code.

**Done means documented.** Tests, threat notes and setup steps ship with the feature. If I left tomorrow, the next engineer could carry on from the repository alone.

<br>

## From first call to hand-over

1. **Understand.** I read what exists (the code, the documents, the complaints) and ask who uses the product and what must never go wrong. We agree in writing what "done" means.
2. **Plan in steps that ship.** The work is cut into steps you can see and review, each leaving the product working. You know what comes first and why.
3. **Build with the rules on the server.** Interfaces, API and data are built against one contract. Anything about money or permissions is decided in one place.
4. **Prove it.** Automated tests, including ones that attack the system. Then by hand: a small phone, a second language, a keyboard, a slow connection.
5. **Hand over.** A setup guide, an architecture note, the list of what is finished and an honest list of what is not.

<br>

## Experience

| Role | Where | Focus |
| --- | --- | --- |
| **Lead Frontend & Mobile Engineer** | Integospaces | The web application and mobile app for cooperative management |
| **Chief Operating Officer** | Qerious Labs LTD, Kigali | Delivery and operations for an AI-first product studio, and product engineering on studio products such as Ibimina |

Building software since 2022.

<br>

## Questions people ask

<details>
<summary><b>Can I see your code?</b></summary>
<br>

Most of what I build belongs to companies and clients, so the repositories are private. [CareBraids/Braids](https://github.com/CareBraids/Braids) is public, and in an interview I'm happy to walk through the architecture and code of the private work, screen by screen and file by file.

</details>

<details>
<summary><b>Why does this GitHub account look new?</b></summary>
<br>

The account dates from 2025; my work dates from 2022. Nearly all of it lives in private company repositories, which a public profile cannot show.

</details>

<details>
<summary><b>What roles are you open to?</b></summary>
<br>

Senior full-stack or mobile engineering roles, and roles that lead frontend or mobile work. I'm strongest where one person needs to own a feature across the interface, the API and the data.

</details>

<details>
<summary><b>Do you take contract work?</b></summary>
<br>

Yes, through [Upwork](https://www.upwork.com/freelancers/~01158a0f0d1ef0b192): full builds, or a defined piece such as a mobile app on an existing API, a marketing site with motion, or an API that needs to be made safe.

</details>

<details>
<summary><b>Where are you, and when do you work?</b></summary>
<br>

Kigali, Rwanda: Central Africa Time, UTC+2. That is the same working day as most of Africa and Europe, with the afternoon overlapping the morning on the east coast of the Americas.

</details>

<details>
<summary><b>Can one person really cover web, mobile and backend?</b></summary>
<br>

On the same product, yes, and it removes a whole class of problems: the screen, the endpoint and the table are designed together, against one contract, by someone who has to live with all three. On larger teams I take one layer and keep the others in view.

</details>

<details>
<summary><b>Do you work on existing codebases?</b></summary>
<br>

Yes. I have moved a live product's API onto a new architecture one module at a time, with every existing test passing at each step and the clients unchanged. I would rather improve a working system in place than restart it.

</details>

<br>

## Contact

The fastest way to reach me is LinkedIn. For contract work, Upwork.

<p>
<a href="https://www.linkedin.com/in/kwitonda-sam-divin/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" width="24%" alt="LinkedIn"></picture></a>
<a href="https://www.upwork.com/freelancers/~01158a0f0d1ef0b192"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-upwork-dark.svg"><img src="assets/btn-upwork-light.svg" width="24%" alt="Upwork"></picture></a>
<a href="https://x.com/samdivink"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-x-dark.svg"><img src="assets/btn-x-light.svg" width="24%" alt="X"></picture></a>
<a href="https://www.instagram.com/samdivin_/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-instagram-dark.svg"><img src="assets/btn-instagram-light.svg" width="24%" alt="Instagram"></picture></a>
</p>

<br>

<p align="center"><sub>Kigali, Rwanda · UTC+2 · Building since 2022 · Open to work</sub></p>
<p align="center"><sub>Brand icons from Simple Icons. Every logo belongs to its owner.</sub></p>
