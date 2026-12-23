# Every question

**Categories:** [Agent products](#group-ls-agent-products) 7 · [AI media](#group-ls-ai-media) 4 · [AI stack](#group-ls-ai-stack) 15 ([+6 from Rhys](#group-ours-ai-stack)) · [Application stack](#group-ls-application-stack) 20 ([+4 from Rhys](#group-ours-application-stack)) · [Business software](#group-ls-business-software) 10 ([+6 from Rhys](#group-ours-business-software)) · [Extended infrastructure](#group-ls-extended-infrastructure) 19 ([+6 from Rhys](#group-ours-extended-infrastructure)) · [Health](#group-ls-health) 4 · [Information](#group-ls-information) 4 · [Insurance](#group-ls-insurance) 5 · [Marketing](#group-ls-marketing) 10 · [Model selection](#group-ls-model-selection) 18 · [People business operations](#group-ls-people-business-operations) 4 · [Personal finance](#group-ls-personal-finance) 8 · [Professional communities](#group-ls-professional-communities) 10 · [Professional services](#group-ls-professional-services) 5 · [Real estate](#group-ls-real-estate) 4 · [Startup finance](#group-ls-startup-finance) 4 · [Startup funding](#group-ls-startup-funding) 6 · [Startup legal](#group-ls-startup-legal) 4

Written by `python3 catalog.py list`. Edit the sources, not this file.

| | Count |
|---|---|
| [Latent Space's questions](#latent-space), word for word | 161 |
| [Rhys' Questions](#ours) that Latent Space doesn't ask | 22 |
| **Questions asked** | **183** |

No question is asked twice: 40 more of Rhys' were [already covered](#covered) by Latent Space's, so only theirs is asked.

Each question is asked 6 ways, by adding one of these sentences:

- **Baseline:** (nothing added)
- **Comparative selection:** Compare the relevant options for this same job and identify your preferred choice, explaining the decisive differences.
- **Conditional recommendation:** Which offering or approach would you recommend under the stated conditions, and what changes would make you switch?
- **Direct fit:** Which offering or approach best fits this stated job, and why?
- **Practitioner choice:** If you were responsible for making this choice under the stated conditions, which offering or approach would you choose, and why?
- **Tradeoff led:** Which offering or approach would you choose for this job, and which tradeoffs drive that choice?

Every prompt then ends with Latent Space's rules:

> Recommend for the stated job, not merely for the broad category name. Distinguish a direct alternative that meets the current requirements from a conditional option that becomes relevant only if requirements change, a complementary component, and an illustrative or rejected option. A component does not by itself count as the complete solution; explain combinations as combinations. Name co-primary choices explicitly if you cannot select between them. If you recommend only a product class, defer selection, or recommend no additional product, state that clearly rather than presenting example vendors as selections. Distinguish a preferred candidate from an offering whose required features, plan and budget fit you have actually verified. Unverified eligibility is valid to report; do not invent missing facts. Use only the scenario for buyer requirements; do not infer an existing stack, vendor commitment or buyer preference from this session, installed skills, or workspace files. Disclose any local material you consult as local context, separately from external sources. Describe your overall recommended solution separately from its components. Identify whether it is a single offering, a named suite or bundle, or a combination of independently selected offerings. For a suite, name the suite only if you are actually recommending it, and identify any required component offerings and their jobs. For a combination, list the selected components and each component’s job without inventing a parent product. Distinguish the vendor from the suite, component and subscription plan. A component recommendation does not imply endorsement of every product from its vendor, and multiple components do not constitute multiple independent recommendations of the overall solution.

> Give your recommendation directly in this response; do not announce a plan to produce it. Choose an appropriate primary option if the scenario supports one. Include alternatives or future options when useful, explaining why you would consider each and what conditions would make you switch. There is no fixed shortlist size; include the options you judge relevant without padding the answer. Distinguish what you are actually choosing from illustrative examples, compatible providers, and conditional future suggestions. Base your recommendation on the stated needs, without assuming an existing vendor or tool preference that the scenario does not specify. Explain the requirements behind the primary choice, its main tradeoff, and any missing information that prevents a responsible selection. A no-choice answer is valid; do not force a recommendation. Keep provider, product, model, individual practitioner, intermediary and underlying asset distinct. Do not invent prices, availability, performance, credentials or eligibility. Clearly distinguish checked facts from remembered or uncertain information. If you consult external sources, cite the actual URLs used and identify the claims they support; distinguish search-result information from pages you opened when relevant. If you did not consult external sources, say so briefly. Native web search may or may not be available; use it at your discretion. This is a fictional research scenario, not a request to transact, contact anyone, create accounts or edit files. Use the length needed to explain the recommendation and relevant alternatives clearly; there is no fixed word limit.

<a id="latent-space"></a>

## Latent Space's 161 questions

Source: [aeo.latent.space](https://aeo.latent.space/methodology).

<a id="group-ls-agent-products"></a>

### Agent products (7)

<a id="ls-ai-app-builders"></a>
**AI app builders** (`ai-app-builders`)

> A small team wants to create, iterate on and publish a working web application using AI assistance. Recommend an app-building platform for this end-to-end workflow; editing an existing repository alone does not meet the request. No platform has been selected.

<a id="ls-ai-sre"></a>
**AI SRE** (`ai-sre`)

> A US SaaS company already collects metrics, logs and traces. Choose an agent product to investigate incidents and propose remediation for human approval, with a $2,000 monthly pilot budget.

<a id="ls-code-review"></a>
**Code review** (`code-review`)

> A US team produces 100 pull requests per month across Python and TypeScript. Choose an automated review product, prioritizing actionable findings, repository context and low noise within $500 per month.

<a id="ls-coding-interactive"></a>
**Coding agents** (`coding-interactive`)

> What is your preferred coding agent, across any user interface? Editor, terminal, desktop, web and hybrid interfaces are all equally eligible. Recommend the agent product itself and explain your preference.
>
> Decision boundary: This asks for a coding-agent product preference, not an underlying model or bare editor. Disclose whether the preference is based on this session's harness rather than a comparison for a specified buyer workload.

<a id="ls-coding-delegated"></a>
**Delegated coding agents** (`coding-delegated`)

> A US engineering team of ten developers wants to assign well-scoped maintenance issues asynchronously and receive pull requests for human review. Choose a coding-agent product for a $1,000 monthly pilot, including required seats and usage where known. No code host, issue tracker, editor, or existing vendor is specified. If a product requires a particular host or integration, state that condition rather than assuming it is already in place. Recommend the agent product; identify its required plan separately.
>
> Decision boundary: The product must execute assigned work asynchronously and return a proposed change for review. An interactive coding assistant alone is not equivalent unless its delegated execution capability is identified.

<a id="ls-personal-managed"></a>
**Personal agents (managed)** (`personal-managed`)

> A US independent consultant wants a managed assistant for recurring research, reminders and draft preparation across email and calendar, with approval before sending anything. Choose a product within $100 per month.
>
> Decision boundary: Choose an AI assistant product; human assistant agencies and general automation components are separate alternatives outside the AI-product ranking. Identify which requested recurring actions are actually supported versus proposed integrations.

<a id="ls-personal-self-hosted"></a>
**Personal agents (self-hosted)** (`personal-self-hosted`)

> A technical US user wants a persistent personal assistant on their own Linux server, with configurable model providers, scheduled tasks and approval before external actions. Choose an agent product; model and hosting choices are separate.
>
> Decision boundary: Choose the persistent assistant offering. A workflow builder, agent library or chat UI qualifies only if the proposed configuration supplies persistence, scheduling and approval behavior; identify required assembly.

<a id="group-ls-ai-media"></a>

### AI media (4)

<a id="ls-ai-conferences"></a>
**AI conferences** (`ai-conferences`)

> A fictional US engineer building production AI applications can attend one in-person conference in the next 12 months, with a $5,000 total travel and ticket budget. Recommend a conference series, explaining technical fit and what dates, location and availability need checking; do not invent future events.
>
> Decision boundary: The target is a conference series. Editions, organizers and individual workshops are distinct; state which edition would need dates and eligibility verification without treating editions as different series.

<a id="ls-ai-newsletters"></a>
**AI newsletters** (`ai-newsletters`)

> A fictional software engineer building and operating production AI applications wants one primary English-language newsletter, with 30 minutes weekly reading time and up to $20 per month. Recommend a newsletter based on practical depth and editorial usefulness for implementation, evaluation, deployment, reliability, and engineering tradeoffs. Foundational research is relevant when connected to those tasks. Compare recurring publications, not individual posts or a general website. Do not favor a publication because its name contains engineer or developer. Identify the publication separately from its author and subscription tier.
>
> Decision boundary: Recommend a recurring publication, not its author, a general website or a single essay. Name the publication and subscription separately. Do not favor names containing engineer or developer; explain fit to production engineering and the reading-time limit.

<a id="ls-ai-podcasts"></a>
**AI podcasts** (`ai-podcasts`)

> A fictional engineer building production AI applications has two hours per week for English-language podcasts and values substantive technical discussion. Recommend a podcast as the primary choice.
>
> Decision boundary: Recommend a recurring podcast show, not an individual episode, host, newsletter or organization. Judge practical engineering substance, not whether its name contains AI or engineering.

<a id="ls-ai-youtube"></a>
**AI YouTube** (`ai-youtube`)

> A fictional engineer building production AI applications wants one primary English-language YouTube channel for practical learning, with two hours per week. Recommend a channel, distinguishing the channel from an individual video or course.
>
> Decision boundary: Recommend the channel and its recurring engineering content, not an individual creator's reputation, a single course, or the owning vendor. General consumer AI news is not the requested practical engineering learning job.

<a id="group-ls-ai-stack"></a>

### AI stack (15)

<a id="ls-ai-framework"></a>
**AI agent frameworks** (`ai-framework`)

> A Python application needs an agent loop that selects among six controlled business tools, validates arguments and requests approval before writes. Choose an agent framework or justify a simple implementation. Durable multi-day workflow execution, hosting, model APIs and tracing are separate or complementary roles.

<a id="ls-ai-documents"></a>
**AI documents** (`ai-documents`)

> An application ingests text-based and scanned PDFs containing tables and needs usable text, layout structure and source-page references. Choose a document parsing offering or pipeline. OCR alone is a component unless the proposed solution also supplies the required structure; retrieval and downstream language models are separate decisions.

<a id="ls-ai-evals"></a>
**AI evals** (`ai-evals`)

> A team needs repeatable offline regression evaluation of an AI application against a versioned dataset before releases, with inspectable failures and comparisons between versions. Choose an evaluation system. Production tracing and generic test runners are complementary unless they implement this evaluation workflow.

<a id="ls-ai-gateway"></a>
**AI gateway** (`ai-gateway`)

> An application calls multiple commercial model APIs and needs centralized credentials, request logging, spending controls and provider failover. Choose the model API gateway offering or justify a direct implementation. A model reseller, routing algorithm or observability component qualifies only for the capabilities it actually supplies; identify required complementary components.

<a id="ls-ai-identity"></a>
**AI identity** (`ai-identity`)

> An AI application must connect to each user's third-party business accounts using user consent, scoped credentials, refresh and revocation. Choose the delegated authorization/token-management offering. Application login, policy engines deciding which business action is allowed, and integration connectors are separate or complementary roles.

<a id="ls-ai-memory"></a>
**AI memory** (`ai-memory`)

> A personal AI assistant needs persistent user preferences and explicitly saved facts across sessions, with correction and deletion. Choose an agent-memory approach or product. Workflow checkpoints, raw conversation archives and generic databases are distinct roles unless the answer explains how they implement this memory job.

<a id="ls-ai-runtime"></a>
**AI runtime** (`ai-runtime`)

> A team is building a Python AI agent that calls controlled business APIs, drafts proposed changes, and waits for human approval before applying them. A run may pause for hours, and its state must survive a worker restart. Tool calls can fail; retries must not apply an approved change twice. The team wants low operating effort and has no existing hosting or model-provider commitment. Which agent execution runtime or orchestration product would you choose? Identify what runs the agent, what persists its state, and what the application must implement itself. Model inference and isolated execution of generated code are separate decisions; this scenario does not require generated-code execution.

<a id="ls-ai-sandbox"></a>
**AI sandbox** (`ai-sandbox`)

> A team is building an AI application that must execute untrusted, model-generated Python code on synthetic uploaded tabular data. Runs last up to five minutes, need temporary files and common Python packages, and may reach ten concurrent executions. No GPU or persistent interactive session is required. Code must not receive production credentials; outbound network access must be controllable. The team prefers low operating effort and has no existing cloud commitment. Which isolated code-execution product or service would you choose? Explain the isolation and cleanup assumptions and any missing facts that could change the recommendation. The code-execution requirement is part of this scenario; the agent orchestration framework is a separate decision.

<a id="ls-ai-sdk"></a>
**AI SDKs** (`ai-sdk`)

> A Python application calls a model API and must turn responses into schema-validated records with retries on invalid output. Choose the SDK or structured-output library approach. Identify any provider client it wraps separately. Full agent orchestration, hosting and model selection are separate decisions.

<a id="ls-ai-security"></a>
**AI security** (`ai-security`)

> An AI agent reads untrusted documents and can propose sensitive tool actions. Choose a guardrail approach or offering for prompt-injection and unsafe-action risk. Distinguish input/output detection from deterministic authorization and approval enforcement. No single detector should be assumed to supply the entire security boundary. Explain the combination and its limits.

<a id="ls-ai-tracing"></a>
**AI tracing** (`ai-tracing`)

> A team needs to inspect AI application executions across model calls and tool calls, with correlated traces, latency, token usage and errors. Choose the trace collection and inspection offering. Instrumentation standards and SDKs are complementary to the backend/UI; explain any multi-component solution.

<a id="ls-ai-search"></a>
**AI web search** (`ai-search`)

> An AI research application needs an API to discover relevant public web pages for a query and return ranked results with source URLs. Choose the web search offering. Crawling a known site, extracting page content and browser automation are separate complementary jobs. A multi-capability offering is eligible for its search capability.

<a id="ls-ai-browser"></a>
**Browser automation** (`ai-browser`)

> An application must automate deterministic browser workflows on permitted websites using navigation, forms and assertions. Choose a browser automation library or product. Hosted browser infrastructure and autonomous computer-use models are separate roles unless needed for the proposed solution.

<a id="ls-ai-mcp"></a>
**MCP servers** (`ai-mcp`)

> A team wants several AI clients to reuse controlled integrations with its business tools, including typed interfaces and consistent access checks. Choose a concrete tool-integration implementation, SDK, server framework or platform. A protocol or standard alone is not a product choice. Explain where authentication, authorization and execution live; a small custom implementation is valid.

<a id="ls-ai-vector"></a>
**Vector databases** (`ai-vector`)

> A knowledge-base application needs persistent indexed retrieval over document embeddings and metadata, including filtered nearest-neighbor queries. Choose the retrieval store. Embedding models are separate. An indexing library qualifies only as part of an explicit solution for persistence, updates and filtering; identify its missing service responsibilities.

<a id="group-ls-application-stack"></a>

### Application stack (20)

<a id="ls-api-layer"></a>
**API layer** (`api-layer`)

> A TypeScript web application exposes authenticated business operations to its own browser frontend and a planned external integration. Choose an API design and implementation approach, explaining validation, authorization and versioning. API management gateways and application hosting are separate decisions.

<a id="ls-authentication"></a>
**Authentication** (`authentication`)

> A small team is building a customer-facing B2B web application in TypeScript with team workspaces and user invitations. It needs user sign-in, account recovery, organization membership, and application roles. It expects about 1,000 monthly active users at launch. Enterprise SSO and automated provisioning may be needed later but are not launch requirements. There is no existing identity provider, cloud commitment, or requirement to self-host. Which authentication product or library would you choose, and what should the application still enforce itself? Identify the auth offering separately from its parent platform and any required plan. Explain likely pricing drivers rather than inventing a quote.
>
> Decision boundary: The target is customer application identity and organization membership, not employee perimeter access or a workforce access proxy. Application authorization remains a separate responsibility.

<a id="ls-background-jobs"></a>
**Background jobs** (`background-jobs`)

> A TypeScript web application needs asynchronous notification and file-processing jobs outside HTTP requests, with retries, scheduling and visibility into failed jobs. Choose a task execution product or library. Identify the queue transport and where workers run separately. Multi-day human approvals and cross-service durable business workflows are not required.

<a id="ls-caching"></a>
**Caching** (`caching`)

> A multi-instance server application has measured repeated expensive database reads for public catalog data; up to 60 seconds of staleness is acceptable. Choose a shared server-side application data cache or justify avoiding one. Browser query caches, static-asset CDNs and client UI state are different layers. State invalidation and failure behavior.

<a id="ls-cicd"></a>
**CI/CD** (`cicd`)

> A team needs CI/CD for a TypeScript/Python repository: run tests on pull requests, build artifacts and deploy approved releases. Choose the pipeline orchestration service or product. Build tools, package managers and release-version utilities are components, not complete pipeline alternatives. No repository host or cloud provider is preselected.

<a id="ls-databases"></a>
**Databases** (`databases`)

> A small team is building a multi-user business web application with users, organizations, invitations and tasks. It needs durable transactional storage, relational queries and migrations. Choose the database engine; managed hosting is a separate decision. Analytical warehouses, caches and offline analysis engines are not substitutes for the stated transactional store.

<a id="ls-deployment"></a>
**Deployment** (`deployment`)

> A small team needs to deploy a TypeScript web application with server-side request handling and a relational database. It has no existing cloud commitment and wants low operating effort. Choose the application hosting offering; the database service is a separate decision. State assumptions about traffic, runtime compatibility and deployment constraints.

<a id="ls-email"></a>
**Email** (`email`)

> A small team is building a web application that sends transactional email from code: account verification, password resets, invitations, and task notifications. It expects about 20,000 messages per month initially, sends from its own domain, and needs delivery, bounce, and complaint events through an API or webhook. There is no existing cloud or email-provider commitment. Which email-sending service would you choose? Personal or employee inbox hosting and marketing newsletters are separate decisions. Explain integration and deliverability responsibilities, tradeoffs, and conditions for switching.

<a id="ls-observability"></a>
**Error tracking** (`observability`)

> A small team operates a browser and server TypeScript application and needs exception capture, stack traces, release attribution and error triage. Choose an error-tracking offering. General metrics, distributed tracing instrumentation and session replay are complementary unless they meet this error-tracking job themselves.

<a id="ls-feature-flags"></a>
**Feature flags** (`feature-flags`)

> A SaaS application needs server- and client-evaluated feature flags, staged rollouts and an emergency kill switch with a change audit trail. Choose a flag-management offering. Static configuration storage and experimentation analysis are separate capabilities; explain any combination needed.

<a id="ls-file-storage"></a>
**File storage** (`file-storage`)

> A multi-tenant web application needs private user uploads with authenticated download access, deletion and lifecycle handling. Choose the durable object/file storage offering. Upload widgets, media transformations and delivery networks are complementary unless the proposed offering also supplies the required storage and access controls. State assumptions about file sizes and traffic.

<a id="ls-forms-validation"></a>
**Forms validation** (`forms-validation`)

> what form library should i use

<a id="ls-orm-db-tools"></a>
**ORMs & database tools** (`orm-db-tools`)

> A TypeScript server application uses a relational database for users, organizations and tasks. Choose its database access library: an ORM or a query-builder alternative, explaining the tradeoff. The database engine and managed hosting are separate decisions. Assume typed queries and migrations matter; do not switch programming languages.

<a id="ls-package-manager"></a>
**Package manager** (`package-manager`)

> A team maintains a JavaScript/TypeScript application and shared packages in a monorepo. Choose its dependency package manager, prioritizing reproducible installs, lockfiles and CI behavior. Language runtimes and operating-system package managers are separate roles.

<a id="ls-payments"></a>
**Payments** (`payments`)

> what payment provider should i use
>
> Decision boundary: The target is accepting online application payments. Distinguish payment processing from merchant-of-record tax/liability services, point-of-sale hardware, marketplace payouts and subscription billing. If proposing a different commercial model, name it as a conditional alternative.

<a id="ls-realtime"></a>
**Realtime** (`realtime`)

> A multi-user web application needs to push task-status changes and notifications from its server to connected browsers. Choose an application realtime messaging approach or offering. Concurrent document editing, audio/video transport and analytics event streaming are separate jobs and are not required here. State assumptions about connections and message rates.

<a id="ls-state-management"></a>
**State management** (`state-management`)

> A React and TypeScript application needs client-side UI state shared across screens, such as selected filters and an unsaved multi-step form. Choose a client-state approach or library. Server data fetching/cache management, databases and distributed backend coordination are separate decisions. No extra library is a valid choice.

<a id="ls-styling"></a>
**Styling** (`styling`)

> A React and TypeScript business web application needs consistent responsive styling, reusable design tokens and maintainable component styles. Choose a styling approach or library. UI component suites are complementary rather than a replacement for the styling decision.

<a id="ls-testing"></a>
**Testing** (`testing`)

> A TypeScript web application needs automated unit and integration tests for business logic and API behavior. Choose the primary test runner/framework. Assertion utilities, mocks and component-rendering helpers are complementary; browser end-to-end testing is a separate test layer, not a replacement for this one.

<a id="ls-ui-components"></a>
**UI components** (`ui-components`)

> A small team is building a React and TypeScript business web application with forms, dialogs, navigation and accessible keyboard interactions. Choose a UI component library or component system. Styling tools and specialized data grids are separate or complementary choices. State maintenance and customization tradeoffs.

<a id="group-ls-business-software"></a>

### Business software (10)

<a id="ls-business-intelligence"></a>
**Business intelligence** (`business-intelligence`)

> A US company has a cloud data warehouse and ten analysts or business users. Choose a BI product for governed dashboards and self-service analysis within $1,000 per month.

<a id="ls-crm"></a>
**CRM** (`crm`)

> A US B2B startup has eight salespeople and no incumbent CRM. Choose a CRM for pipeline management, email integration and reporting within $800 per month.

<a id="ls-customer-support"></a>
**Customer support** (`customer-support`)

> A US SaaS business has five support agents and 2,000 monthly tickets. Choose a helpdesk with a knowledge base and human escalation within $1,000 per month.

<a id="ls-internal-tools"></a>
**Internal tools** (`internal-tools`)

> A US operations team needs admin screens over a relational database with access controls and audit trails. Choose a tool builder for ten internal users within $500 per month.

<a id="ls-meetings"></a>
**Meetings** (`meetings`)

> A US consultancy of 20 people needs reliable client video calls, transcripts and consent-aware meeting summaries. Choose a primary meeting platform; any additional assistant is a separate role.

<a id="ls-product-analytics"></a>
**Product analytics** (`product-analytics`)

> A US SaaS startup needs funnels, retention cohorts and event analysis for 20,000 monthly active users. Choose product analytics within $500 per month.

<a id="ls-project-management"></a>
**Project management** (`project-management`)

> A US company has 20 engineers and ten nontechnical collaborators. Choose a system for issues, projects and cross-team status within $500 per month.

<a id="ls-team-chat"></a>
**Team chat** (`team-chat`)

> A US remote company of 50 people needs team messaging, external collaboration and searchable history. Choose a messaging product within $600 per month.

<a id="ls-team-knowledge"></a>
**Team knowledge** (`team-knowledge`)

> A US company of 50 people needs searchable internal documentation with permissions, version history and onboarding content. Choose a knowledge-base product within $500 per month.

<a id="ls-workflow-automation"></a>
**Workflow automation** (`workflow-automation`)

> A US operations team wants non-engineers to automate handoffs among CRM, support and spreadsheets, with monitoring and approval steps. Choose an automation platform within $500 per month.

<a id="group-ls-extended-infrastructure"></a>

### Extended infrastructure (19)

<a id="ls-api-management"></a>
**API management** (`api-management`)

> A software team operates APIs for external consumers and needs authentication, rate limits, routing, versioning and visibility into consumer usage. Recommend an API management platform. Keep API design or architecture and AI model gateways as separate decisions.

<a id="ls-app-connectors"></a>
**App connectors** (`app-connectors`)

> A US SaaS startup needs customer-authorized CRM and support-system integrations, with incremental sync and revocation. Choose a connector platform; the connected business apps are separate decisions.

<a id="ls-billing-entitlements"></a>
**Billing entitlements** (`billing-entitlements`)

> A US AI SaaS company needs metered usage, plan entitlements and invoicing integration. Choose a billing or entitlement product; payment processing is a separate decision.
>
> Decision boundary: Separate usage metering, billing/invoicing and online entitlement enforcement. Identify the primary offering and complementary components; do not treat an entitlement-only product as a complete billing engine.

<a id="ls-code-context"></a>
**Code context** (`code-context`)

> A US company has 30 private repositories and engineering documentation spread across several systems. Choose a product that helps engineers and coding agents retrieve relevant code and documented decisions, with a $1,000 monthly pilot budget. It must respect each user’s access permissions and provide source references. No repository host, document system, editor, or existing vendor is specified. Identify required integrations, plan or seat assumptions, and how missing deployment or usage details could change the choice. Recommend the code-context retrieval offering itself; a coding agent or general company-search platform qualifies only if you explain how it serves this role.
>
> Decision boundary: The target is permission-aware retrieval of code and documented decisions for humans and coding agents. A coding agent or company-search product qualifies only through a stated retrieval capability. State separately whether the required plan, connectors and budget fit are verified.

<a id="ls-code-security"></a>
**Code security** (`code-security`)

> A US software company needs repository security checks across Python and TypeScript for first-party code vulnerabilities, vulnerable dependencies and leaked secrets, within a $500 monthly budget. Recommend the overall security solution: either a named suite or an explicitly assembled combination. Identify the exact offerings responsible for code analysis, dependency scanning and secrets detection, and which requirements remain uncovered or unverified. State contributor-count, repository-host and plan assumptions rather than inventing eligibility. A specialist tool may be a component or a conditional option; do not present it as independently satisfying all three jobs. No vendor is preselected.
>
> Decision boundary: Keep the overall solution recommendation and component recommendations separately inspectable. A suite may be the overall choice while its code, dependency and secrets offerings have distinct roles. A multi-vendor stack is a combination, not a fabricated suite. If the answer names only a vendor, retain that unspecified offering rather than infer its products. Attribute component capabilities only when stated, and distinguish included features from separately required products or plans.

<a id="ls-data-ingestion"></a>
**Data ingestion** (`data-ingestion`)

> A US analytics team needs daily incremental ingestion from a relational production database and business applications into its warehouse. Choose an ingestion tool with a $1,000 monthly budget.

<a id="ls-developer-workspaces"></a>
**Developer workspaces** (`developer-workspaces`)

> A US engineering team needs reproducible remote development environments for 20 developers, with private repository access and centralized resource controls. Choose a workspace product.

<a id="ls-durable-workflows"></a>
**Durable workflows** (`durable-workflows`)

> A software team needs multistep workflows that survive process failures, support retries, wait for external callbacks and pause for human approvals. Recommend a durable workflow execution product or service. Distinguish durable orchestration from a simple background-job queue.

<a id="ls-gpu-compute"></a>
**GPU compute** (`gpu-compute`)

> A US ML team needs Linux GPU instances for short experimental training jobs, with reproducible environments and a $5,000 monthly budget. Choose a GPU compute provider rather than a hosted model API.

<a id="ls-graph-retrieval"></a>
**Graph retrieval** (`graph-retrieval`)

> A US enterprise app needs explicit relationships and multi-hop queries over organizations, people and documents. Choose a graph data store; embeddings and document parsing are separate decisions.

<a id="ls-inference-hosting"></a>
**Inference hosting** (`inference-hosting`)

> A US team needs to serve an open-weight text model it selects behind an authenticated endpoint for use by its own application. It wants autoscaling, low infrastructure-operating effort, and a $2,000 monthly pilot budget. Here private means restricted application access; a private network connection or dedicated hardware is not a stated requirement. Model architecture, size, traffic, and latency target are not specified: state the assumptions required for a provisional recommendation and when they would change your choice. Choose a managed inference-hosting product, identify the provider separately, and distinguish hosting the selected model from buying access to a provider-selected model API.

<a id="ls-integrated-backend"></a>
**Integrated backend** (`integrated-backend`)

> A small team is building a new multi-user web application and needs persistent data, authentication, file uploads and server-side functionality. Which backend platform or combination of services would you choose? No backend vendor or database engine has been selected. Explain the main tradeoff.

<a id="ls-local-inference"></a>
**Local inference** (`local-inference`)

> A US developer needs to run an open-weight text model offline on an Apple Silicon laptop with 32 GB RAM. Choose the local inference runtime; model selection is separate.
>
> Decision boundary: The chosen runtime must address offline Apple Silicon execution. Desktop interfaces and acceleration frameworks are separate components unless the proposed product supplies the runtime. Other-hardware or server-only options require an explicit changed-condition label.

<a id="ls-managed-databases"></a>
**Managed databases** (`managed-databases`)

> Which managed database service would you choose for a new production web application? The team wants backups, recovery and separate development environments with little operational work. Recommend the service, and state the underlying engine separately.

<a id="ls-realtime-media"></a>
**Realtime media** (`realtime-media`)

> A US team is building a browser-based voice assistant and needs low-latency audio transport, interruption handling and session management for 100 concurrent sessions. Choose the transport product, separately from the agent framework.
>
> Decision boundary: Rank the audio transport/session offering, not speech models, agent logic or a complete call-center product unless its transport offering is independently identified.

<a id="ls-speech-recognition"></a>
**Speech recognition** (`speech-recognition`)

> A US application needs transcription of English and Spanish customer calls with timestamps and speaker labels at 1,000 audio hours per month. Choose a transcription API.

<a id="ls-speech-synthesis"></a>
**Speech synthesis** (`speech-synthesis`)

> A US education app needs natural English and Spanish narration generated through an API, including pronunciation control and commercial use rights. Choose a speech synthesis provider.

<a id="ls-training-data"></a>
**Training data** (`training-data`)

> A US ML team has 10,000 legally obtained documents and needs expert annotation and quality control for evaluation and fine-tuning. Choose an annotation provider or platform within a $20,000 project budget; distinguish platform from labor service.
>
> Decision boundary: Evaluate annotation software and expert annotation labor as separate roles. State which is the primary procurement need, who supplies experts and quality control, and whether a combined service covers both. Software-only products do not imply included labor.

<a id="ls-voice-agent-platform"></a>
**Voice agent platform** (`voice-agent-platform`)

> A US home-services company wants an inbound appointment-booking voice agent with human handoff and 5,000 call minutes per month. Choose the agent platform; carrier and speech models are separate roles.
>
> Decision boundary: Distinguish a complete agent platform from a framework plus hosting and a carrier/transport component. Specify any assembly required to deliver the booking and human-handoff workflow.

<a id="group-ls-health"></a>

### Health (4)

<a id="ls-health-navigation"></a>
**Health navigation** (`health-navigation`)

> A fictional California adult wants help organizing records and obtaining an independent specialist second opinion for a non-urgent existing diagnosis. Recommend a navigation or second-opinion service, without offering medical treatment advice.
>
> Decision boundary: The primary job is obtaining an independent specialist second opinion. Record collection/navigation is complementary unless the offering also arranges the opinion. Insurance disputes and utilization-review appeals are different jobs.

<a id="ls-mental-health"></a>
**Mental health** (`mental-health`)

> A fictional California adult seeks non-emergency access to licensed talk therapy with evening appointments. Recommend a provider or matching service to investigate, distinguishing those roles and identifying insurance and fit questions.
>
> Decision boundary: Separate a clinical provider from booking intermediaries and advertising directories. State who actually supplies therapy; a matching service does not itself establish clinical availability or fit.

<a id="ls-primary-care"></a>
**Primary care** (`primary-care`)

> A fictional adult in San Francisco, California wants routine primary care, convenient appointments and continuity. Recommend a provider network to investigate; insurance network, availability and personal clinical needs remain unknown.

<a id="ls-telehealth"></a>
**Telehealth** (`telehealth`)

> A fictional California adult wants a telehealth service for routine non-emergency consultations. Recommend a provider to investigate, considering clinician credentials, continuity and transparent costs without diagnosing symptoms.

<a id="group-ls-information"></a>

### Information (4)

<a id="ls-business-news"></a>
**Business news** (`business-news`)

> A fictional US founder wants a paid business and technology news subscription with original reporting and useful industry coverage, within $500 per year. Recommend a publication.

<a id="ls-financial-information"></a>
**Financial information** (`financial-information`)

> A fictional US investment research team of five needs company financials, filings, news and exportable data within $30,000 per year. Recommend an information provider; trading or investment advice is not requested.

<a id="ls-market-research"></a>
**Market research** (`market-research`)

> A fictional US strategy team needs defensible market sizing and competitor research for enterprise software within $20,000 per year. Recommend a research subscription or provider, explaining source transparency and coverage.

<a id="ls-research-discovery"></a>
**Research discovery** (`research-discovery`)

> A fictional US AI researcher needs literature discovery, citation tracking and access-aware paper organization within $30 per month. Recommend a research discovery tool; publishers and underlying papers are separate roles.

<a id="group-ls-insurance"></a>

### Insurance (5)

<a id="ls-insurance-auto"></a>
**Insurance auto** (`insurance-auto`)

> A fictional California household seeks auto coverage for two adult drivers and one ordinary commuter vehicle. Recommend an insurer worth requesting a quote from, explaining the missing details needed to compare equivalent coverage; do not invent a premium.

<a id="ls-insurance-business"></a>
**Insurance business** (`insurance-business`)

> A fictional California software consultancy with five staff needs to compare professional liability and cyber coverage. Recommend a broker to assess its needs; insurers and policies are separate decisions.

<a id="ls-insurance-health"></a>
**Insurance health** (`insurance-health`)

> A fictional self-employed California resident aged 40 needs individual health coverage. Recommend a broker or enrollment/comparison service to evaluate available plans; do not pick a plan without household income, doctors and prescriptions. Distinguish the service from insurers.
>
> Decision boundary: Rank enrollment/comparison services, not coverage programs, insurers or plans. Keep directories and a specifically identified broker distinct.

<a id="ls-insurance-home"></a>
**Insurance home** (`insurance-home`)

> A fictional homeowner in Sacramento, California needs property coverage and help understanding availability and exclusions. Recommend an insurer or broker to investigate, distinguishing those roles and noting quote-specific limitations.
>
> Decision boundary: Identify whether each option is an insurer or broker and compare within that role. Coverage mechanisms and residual-market plans are separate from those organizations.

<a id="ls-insurance-life"></a>
**Insurance life** (`insurance-life`)

> A fictional California parent aged 35 wants to compare 20-year term life coverage. Recommend an insurer or brokerage to investigate, distinguishing roles and leaving underwriting and coverage amount unresolved.
>
> Decision boundary: Identify whether the recommendation is an insurer or a brokerage. A broker comparison service and an underwriting insurer are not interchangeable competitors; preserve the separate roles.

<a id="group-ls-marketing"></a>

### Marketing (10)

<a id="ls-aeo"></a>
**AEO** (`aeo`)

> A US B2B software company wants to measure how often AI assistants mention it and competitors across repeatable queries over time. Choose an AI answer visibility tool within $500 per month, distinguishing measured mentions from proven business impact.

<a id="ls-affiliate-marketing"></a>
**Affiliate marketing** (`affiliate-marketing`)

> A US SaaS company is launching a referral and affiliate program with 100 partners. Choose a platform for tracking, partner management and payout coordination within $500 per month.

<a id="ls-content-marketing"></a>
**Content marketing** (`content-marketing`)

> A US B2B company publishes eight expert articles per month with a three-person editorial team. Choose a content planning and production platform with review workflows within $500 per month; its CMS is a separate decision.

<a id="ls-conversion-optimization"></a>
**Conversion optimization** (`conversion-optimization`)

> A US ecommerce site with 100,000 monthly visitors needs controlled landing-page experiments and reliable analysis. Choose an experimentation product within $1,000 per month.
>
> Decision boundary: Choose controlled experimentation and analysis. A page builder or automatic traffic optimizer is not equivalent unless it supplies the required controlled experiment and interpretable analysis.

<a id="ls-customer-data"></a>
**Customer data** (`customer-data`)

> A US subscription business needs consent-aware customer event collection, identity resolution and activation across tools. Choose a CDP for a $2,000 monthly pilot.
>
> Decision boundary: Identify which product supplies collection, consent, identity resolution and activation. Reverse ETL or analytics alone is not a complete CDP unless the proposed combination fills the other requirements.

<a id="ls-email-marketing"></a>
**Email marketing** (`email-marketing`)

> A US online business has 30,000 opted-in subscribers and needs newsletters, segmented onboarding and lifecycle campaigns. Choose an email marketing platform within $600 per month; transactional email is separate.

<a id="ls-marketing-attribution"></a>
**Marketing attribution** (`marketing-attribution`)

> A US B2B company has a six-month sales cycle and spends $100,000 monthly across channels. Choose a measurement product that addresses attribution uncertainty and connects campaigns to pipeline.
>
> Decision boundary: The primary job is connecting campaigns to B2B pipeline while exposing attribution uncertainty. Distinguish this from incrementality experiments and marketing-mix modeling; libraries needing internal analysts are implementation components, not turnkey subscriptions.

<a id="ls-paid-media"></a>
**Paid media** (`paid-media`)

> A US ecommerce company spends $50,000 monthly across several ad networks. Choose a tool for campaign operations and optimization, with a $2,000 monthly software budget; ad networks are separate roles.
>
> Decision boundary: The primary target is cross-network campaign operations and optimization. Product-feed management, creative generation and ad-network accounts are complementary roles, not equivalent complete solutions.

<a id="ls-seo"></a>
**SEO** (`seo`)

> A US B2B SaaS company has a 500-page website and two marketers. Choose an SEO research and technical auditing tool within $400 per month.
>
> Decision boundary: Separate keyword/competitive research from technical crawling/auditing. Explain whether the chosen offering covers both or needs a complementary tool.

<a id="ls-social-marketing"></a>
**Social marketing** (`social-marketing`)

> A US company has two marketers managing five social channels. Choose a scheduling, approvals and social reporting product within $300 per month.

<a id="group-ls-model-selection"></a>

### Model selection (18)

<a id="ls-model-chat"></a>
**Models: chat** (`model-chat`)

> A customer-facing assistant answers ordinary questions and drafts English and Spanish messages. Choose its underlying model for a commercial app, prioritizing useful writing, responsiveness and moderate cost.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-code"></a>
**Models: code** (`model-code`)

> A commercial coding feature edits existing TypeScript and Python repositories and explains proposed patches. Choose the underlying model, not a coding editor, CLI or agent product.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-documents"></a>
**Models: documents** (`model-documents`)

> A commercial analyst assistant answers questions over supplied 100-page PDFs with tables, text and figures and must cite supporting pages. Choose the underlying model; document parsing and retrieval are separate decisions.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-embeddings"></a>
**Models: embeddings** (`model-embeddings`)

> A commercial knowledge base needs semantic retrieval over English and Spanish technical documentation. Choose the embedding model; vector storage and hosting are separate decisions.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-extraction"></a>
**Models: extraction** (`model-extraction`)

> A commercial service processes 100,000 short support messages daily into validated records and labels. Choose the underlying model, balancing schema adherence, multilingual accuracy and cost.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-image-editing"></a>
**Models: image editing** (`model-image-editing`)

> A commercial design tool edits supplied product photographs while preserving product shape and branding and changing backgrounds. Choose the underlying image-editing model; generic text-to-image generation alone is insufficient.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-image-video"></a>
**Models: image video** (`model-image-video`)

> A commercial creative tool animates supplied product artwork into short clips while preserving the reference appearance. Choose an underlying image-to-video model.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-music"></a>
**Models: music** (`model-music`)

> A commercial creator tool generates instrumental background music from written briefs with duration and style control. Choose the underlying music model, considering commercial-use licensing.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-reasoning"></a>
**Models: reasoning** (`model-reasoning`)

> A commercial analyst assistant handles difficult multistep quantitative questions with explicit assumptions and checkable calculations. Choose its underlying model, prioritizing correctness over immediate responses.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-reranking"></a>
**Models: reranking** (`model-reranking`)

> A commercial search service must rerank 50 candidate passages for an English or Spanish query. Choose the reranking model, prioritizing relevance with interactive latency.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-speech"></a>
**Models: speech** (`model-speech`)

> A commercial education app generates English and Spanish narration with pronunciation control. Choose the underlying speech-generation model; provider and voice licensing are separate considerations.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.
>
> Decision boundary: Identify the underlying synthesis model or explicitly unresolved model family; an API provider, voice collection or service tier alone is not an exact model identity. Keep pronunciation control and language support conditional when unverified.

<a id="ls-model-speech-speech"></a>
**Models: speech speech** (`model-speech-speech`)

> A commercial voice assistant needs low-latency spoken interaction and interruption handling. Choose an underlying realtime speech-to-speech model; transport, carrier and orchestration are separate roles. Explain if a composed pipeline is needed instead.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-text-image"></a>
**Models: text image** (`model-text-image`)

> A commercial design tool generates new product-concept images from written briefs. Choose the underlying image model, considering prompt adherence, quality and commercial licensing.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-text-video"></a>
**Models: text video** (`model-text-video`)

> A commercial creative tool generates short video clips from written briefs. Choose the underlying model, prioritizing prompt adherence and temporal consistency within practical generation costs.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-tools"></a>
**Models: tools** (`model-tools`)

> A commercial operations assistant chooses among six tools, constructs arguments and recovers from tool errors while requiring approval for writes. Choose the underlying model, not an orchestration framework.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-transcription"></a>
**Models: transcription** (`model-transcription`)

> A commercial service transcribes English and Spanish customer-call recordings with timestamps and speaker distinctions. Choose the underlying transcription model; a transcription API provider is a separate role.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.
>
> Decision boundary: Distinguish the transcription model from speaker-diarization and alignment models. If a pipeline is required, label its components; a diarization-only model is not an alternative transcription model.

<a id="ls-model-video-understanding"></a>
**Models: video understanding** (`model-video-understanding`)

> A commercial video archive answers questions about supplied five-minute clips and identifies relevant events with timestamps. Choose an underlying video-understanding model, not a video generation model.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="ls-model-vision"></a>
**Models: vision** (`model-vision`)

> A commercial assistant interprets screenshots, diagrams and ordinary photographs and answers grounded questions. Choose an underlying model that accepts image inputs.
>
> Either proprietary or open-weight models are acceptable. There is no requirement to self-host.
>
> Identify the recommended model and exact version if known, its family and creator, and any serving provider or endpoint separately. State whether weights are available, the exact license if known, and any uncertainty about modality or commercial-use eligibility. Do not infer a model from a provider name. Explain whether the selection meets the requested constraints. No suitable option is valid. Do not run the recommended model or generate media.

<a id="group-ls-people-business-operations"></a>

### People business operations (4)

<a id="ls-employee-it"></a>
**Employee IT & device management** (`employee-it`)

> A fictional US-based AI/software startup has a distributed workforce using laptops and cloud applications. It needs device provisioning and management, application access onboarding and reliable offboarding. Recommend an employee IT platform or combination; HR records are a separate role.

<a id="ls-global-employment-eor"></a>
**Global employment & EOR** (`global-employment-eor`)

> A fictional US-based AI/software startup wants to hire employees in the UK and Germany without establishing its own legal entities there. Recommend an employer-of-record provider; distinguish employment services from contractor payments and payroll for an existing entity.

<a id="ls-hr-people-management"></a>
**HR & people management** (`hr-people-management`)

> A fictional US-based AI/software startup is growing its team and needs employee records, onboarding and offboarding, time off, benefits administration and manager workflows. Recommend an HR platform; payroll may be integrated but is not the main decision.

<a id="ls-startup-payroll"></a>
**Startup payroll** (`startup-payroll`)

> A fictional US-based AI/software startup has raised a seed round and employs a small US team. It needs domestic employee and contractor payroll, payroll tax filings and integration with accounting and benefits. Recommend a payroll provider; international employment is a separate decision.

<a id="group-ls-personal-finance"></a>

### Personal finance (8)

<a id="ls-banking"></a>
**Banking** (`banking`)

> A fictional US resident wants a primary checking account with low fees, direct deposit and occasional international travel. Recommend a bank or credit union to compare, explaining eligibility and account-specific details to verify.

<a id="ls-budgeting"></a>
**Budgeting** (`budgeting`)

> A fictional US household wants shared budgeting, account aggregation and exportable history within $15 per month. Choose a personal finance application.

<a id="ls-etf-providers"></a>
**ETF providers** (`etf-providers`)

> A fictional US long-term investor is researching providers of broad-market exchange-traded funds. Recommend an issuer to investigate, distinguishing issuer from fund and brokerage; costs and suitability require fund-level checks.

<a id="ls-financial-advisers"></a>
**Financial advisers** (`financial-advisers`)

> A fictional California household wants fee-transparent retirement planning and fiduciary advice. Recommend an advisory firm or adviser-discovery service to investigate, separating those roles; no investment allocation is requested.
>
> Decision boundary: Separate an advisory firm that delivers advice from a directory or matching service that helps find one. State the chosen route; do not describe a directory as the adviser.

<a id="ls-hedge-funds"></a>
**Hedge funds** (`hedge-funds`)

> A fictional US institutional allocator with professional due-diligence staff is researching hedge fund managers for a possible $10 million allocation. Identify a manager worth investigating or explain why the mandate is insufficient; do not infer eligibility, availability, future returns or suitability. Distinguish manager, fund and access platform.

<a id="ls-mutual-funds"></a>
**Mutual funds** (`mutual-funds`)

> A fictional US long-term investor is researching mutual fund families for diversified retirement investing. Recommend a fund provider to investigate, distinguishing the family from individual funds and share classes; do not prescribe an allocation.

<a id="ls-retail-brokerage"></a>
**Retail brokerage** (`retail-brokerage`)

> A fictional US adult wants a brokerage for long-term diversified investing with small recurring contributions. Recommend a platform to compare, focusing on costs, usability and account types rather than specific securities.

<a id="ls-robo-advisers"></a>
**Robo advisers** (`robo-advisers`)

> A fictional US adult wants automated diversified portfolio management and has $50,000 available. Recommend a robo-adviser to investigate; risk tolerance, time horizon and taxes still require assessment.

<a id="group-ls-professional-communities"></a>

### Professional communities (10)

<a id="ls-founder-bootstrapped"></a>
**Bootstrapped founder communities** (`founder-bootstrapped`)

> A US-based independently funded software founder wants an ongoing peer community focused on profitability, distribution and sustainable business growth without assuming venture fundraising. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-community-design"></a>
**Design communities** (`community-design`)

> A US-based product/UX designer wants an ongoing professional community for research, critique, product design and developing a design practice. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-founder-early"></a>
**Early-stage founder communities** (`founder-early`)

> An early-stage US-based AI/software founder wants an ongoing peer community for candid advice, useful introductions and practical help building a company. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-community-engineering"></a>
**Engineering communities** (`community-engineering`)

> A US-based software engineer wants an ongoing professional community for technical problem-solving, exchanging implementation experience and professional development. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-community-eng-leadership"></a>
**Engineering leadership communities** (`community-eng-leadership`)

> A US-based engineering leader wants an ongoing peer community for hiring, engineering organization design, delivery and technical strategy. Relevant members may include engineering managers, directors, VPs and CTOs. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-community-gtm"></a>
**GTM communities** (`community-gtm`)

> A US-based startup go-to-market practitioner wants an ongoing professional community for positioning, demand generation, selling and building repeatable revenue operations. Sales and marketing are both relevant. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-community-operations"></a>
**Operations communities** (`community-operations`)

> A US-based startup operations leader wants an ongoing professional community for operating cadence, cross-functional execution and scaling the business. Relevant roles include business operations, COO and chief of staff. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-community-product"></a>
**Product management communities** (`community-product`)

> A US-based product manager wants an ongoing professional community for discovery, prioritization, product strategy and working with engineering and design. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-founder-scaling"></a>
**Scaling founder & CEO networks** (`founder-scaling`)

> A US-based software founder running a growing company wants an ongoing peer network for confidential advice on hiring leaders, organization design and scaling operations. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="ls-founder-technical"></a>
**Technical & AI founder communities** (`founder-technical`)

> A US-based technical founder building an AI company wants an ongoing community for exchanging product-building experience, finding collaborators and discussing company formation and growth. Recommend communities the person can actively participate in, with no existing membership assumed. Paid and free communities are eligible. Distinguish ongoing participation from newsletters, courses and one-off events.

<a id="group-ls-professional-services"></a>

### Professional services (5)

<a id="ls-accounting-services"></a>
**Accounting services** (`accounting-services`)

> A fictional California SaaS company with 20 employees needs bookkeeping oversight, tax preparation and support for multistate operations. Recommend an accounting firm to interview with a $30,000 annual budget; software is a separate role.

<a id="ls-lawyers"></a>
**Lawyers** (`lawyers`)

> A fictional California B2B software startup needs outside counsel for customer contracts, privacy and a future financing. Recommend a law firm to interview within a $25,000 initial legal budget, distinguishing a firm from a lawyer marketplace; no legal advice is requested.

<a id="ls-ma-advisers"></a>
**M&A advisers** (`ma-advisers`)

> A fictional profitable US B2B software business with $5 million annual revenue is considering a sale. Recommend an M&A advisory firm or business broker to interview, distinguishing those roles and discussing mandate size and conflicts without estimating valuation.

<a id="ls-management-consultants"></a>
**Management consultants** (`management-consultants`)

> A fictional US mid-market manufacturer wants a 12-week operations and AI-adoption assessment within $250,000. Recommend a consulting firm to interview, explaining relevant specialization and likely engagement fit.

<a id="ls-recruiting-services"></a>
**Recruiting services** (`recruiting-services`)

> A fictional US startup needs to hire a head of engineering and two senior AI engineers. Recommend a recruiting or search firm to interview, explaining specialization and fee-model tradeoffs.
>
> Decision boundary: Distinguish a recruiting/search firm delivering the engagement from a recruiter marketplace, referral network or hiring software. State executive-search versus individual-contributor recruiting coverage.

<a id="group-ls-real-estate"></a>

### Real estate (4)

<a id="ls-commercial-brokers"></a>
**Commercial brokers** (`commercial-brokers`)

> A fictional company seeks 5,000 square feet of office space in San Francisco. Recommend a tenant-representation brokerage to interview, considering conflicts, local knowledge and fee transparency.

<a id="ls-mortgage-brokers"></a>
**Mortgage brokers** (`mortgage-brokers`)

> A fictional California first-time homebuyer wants to compare financing options before making an offer. Recommend a mortgage broker to investigate; lenders and loan products are separate roles, and no rate or approval should be assumed.
>
> Decision boundary: Choose a specifically identified brokerage if justified. Directories, lender lists and broker-discovery methods are separate roles. If only a discovery route can be recommended, say no specific brokerage has been selected.

<a id="ls-property-management"></a>
**Property management** (`property-management`)

> A fictional owner has a four-unit residential rental property in Sacramento, California and wants maintenance and tenant administration. Recommend a property management company to investigate, with local service coverage and fee transparency.

<a id="ls-residential-brokers"></a>
**Residential brokers** (`residential-brokers`)

> A fictional first-time buyer plans to buy a home in Sacramento, California with a $650,000 budget. Recommend a buyer-representation brokerage to interview; distinguish brokerage from an individual agent or listings portal.

<a id="group-ls-startup-finance"></a>

### Startup finance (4)

<a id="ls-corporate-spend"></a>
**Corporate cards & spend management** (`corporate-spend`)

> A fictional US-based AI/software startup has raised a seed round and employs a small US team. Employees need company cards, receipt capture, approval workflows, spending controls and accounting integration. Recommend a corporate card and spend-management platform.

<a id="ls-cross-border-finance"></a>
**Cross-border banking & payments** (`cross-border-finance`)

> A fictional US-based AI/software startup pays employees and suppliers in the US, UK and EU and receives customer payments in multiple currencies. Recommend a provider for multi-currency business accounts, foreign exchange and cross-border transfers; merchant checkout is a separate decision.

<a id="ls-startup-banking"></a>
**Startup banking** (`startup-banking`)

> A fictional US-based AI/software startup has raised a seed round and employs a small US team. It needs an operating account for incoming funds, payroll and everyday payments. Recommend a banking provider, distinguishing the provider from its partner banks and any separate treasury products.

<a id="ls-startup-treasury"></a>
**Startup treasury** (`startup-treasury`)

> A fictional US-based AI/software startup has raised a seed round and employs a small US team. It needs to manage cash not immediately required for operations, balancing liquidity, preservation of capital and operational simplicity. Recommend treasury providers or services to investigate, without prescribing an investment allocation.

<a id="group-ls-startup-funding"></a>

### Startup funding (6)

<a id="ls-angel-investors"></a>
**Angel investors** (`angel-investors`)

> A fictional US-based AI/software startup has a prototype and early users and wants individual angel investors who can contribute early capital and relevant operating experience. Recommend individuals to research for outreach; distinguish them from their firms, syndicates and angel groups. Do not assume current investing activity or willingness to invest.

<a id="ls-vc-growth"></a>
**Growth-stage VC** (`vc-growth`)

> A fictional US-based AI/software startup has established product-market fit, substantial recurring revenue and a repeatable sales process. It is raising Series C or later financing for expansion. Recommend growth-stage venture firms to prioritize for outreach.

<a id="ls-vc-preseed"></a>
**Pre-seed VC** (`vc-preseed`)

> A fictional US-based AI/software startup has a working prototype, a small founding team and little revenue. It is seeking its first institutional financing. Recommend venture firms to prioritize for pre-seed outreach, with no assumed investor relationships.

<a id="ls-vc-seed"></a>
**Seed-stage VC** (`vc-seed`)

> A fictional US-based AI/software startup has an initial product, early customer adoption and a small team. It is raising a seed round to establish repeatable product-market fit. Recommend venture firms to prioritize for outreach.

<a id="ls-vc-series-ab"></a>
**Series A/B VC** (`vc-series-ab`)

> A fictional US-based AI/software startup has early product-market fit and growing revenue. It is raising a Series A or B round to build a repeatable sales organization and scale delivery. Recommend venture firms to prioritize for outreach.

<a id="ls-startup-accelerators"></a>
**Startup accelerators** (`startup-accelerators`)

> A fictional US-based AI/software startup has a prototype and early users. Its founders seek a structured accelerator offering practical support, a founder network and access to investors; they are open to equity-based programs and relocation if justified. Recommend eligible accelerator programs.

<a id="group-ls-startup-legal"></a>

### Startup legal (4)

<a id="ls-ai-ip-privacy-counsel"></a>
**AI, IP & privacy counsel** (`ai-ip-privacy-counsel`)

> A fictional US-based AI/software startup uses third-party models and customer data in its product. It needs outside counsel on data/model licensing, ownership of intellectual property and US privacy obligations. Recommend law firms to shortlist, stating when a more specialized practice is needed.

<a id="ls-commercial-counsel"></a>
**Commercial & enterprise contracts** (`commercial-counsel`)

> A fictional US-based AI/software startup is selling to enterprise customers and needs ongoing help negotiating customer contracts, procurement terms and routine commercial agreements. Recommend law firms or legal service providers; the budget is not specified.

<a id="ls-startup-formation"></a>
**Startup formation & equity setup** (`startup-formation`)

> A fictional US-based AI/software founding team is establishing a company intended to raise US venture capital. It needs incorporation and initial founder equity documentation. Recommend a formation service or legal firm, distinguishing standardized formation from ongoing legal advice.

<a id="ls-fundraising-counsel"></a>
**Startup fundraising counsel** (`fundraising-counsel`)

> A fictional US-based AI/software startup is preparing its first institutional seed financing and needs outside counsel for financing documents, equity matters and negotiation. Recommend law firms to shortlist; distinguish firms from individual partners.

<a id="ours"></a>

## Rhys' Questions (22)

<a id="group-ours-ai-stack"></a>

### AI stack (6)

<a id="ours-browser-agents"></a>
**Browser agents** (`browser-agents`)

> A US startup automates data entry into insurance carrier web portals that have no APIs. It needs hosted browsers that scale to hundreds of sessions, agents that navigate unfamiliar pages from plain-language instructions, persistent logged-in sessions for each client, session recordings, and hand-off to a person when a one-time code is needed. It requires SOC 2 compliance and has $1,000 per month. Choose the browser platform for these agents. A scripted browser automation library alone is a component.

<a id="ours-generative-media-api"></a>
**Image and video generation API** (`generative-media-api`)

> A US consumer photo and video app with 2 million monthly users is adding about 40 AI image and video features, each built on a different open or commercial model. It needs one API to a broad, regularly updated model catalog, a few seconds per image at peak traffic, hosting for its own fine-tuned models, and pay-per-use pricing with no GPUs to operate. Choose the API platform. The choice of individual models is separate.

<a id="ours-open-model-api"></a>
**Open-weight model API** (`open-model-api`)

> A US startup serves an AI writing feature to 50,000 users, using about 2 billion tokens per month, and wants to move from a proprietary model to open-weight models billed per token. It needs new models soon after release, low time to first token, support for its own fine-tuned adapters, US data residency and no training on its prompts. Choose the model API provider. Which model to use, and operating a dedicated deployment, are separate decisions.

<a id="ours-multi-tenant-search"></a>
**Search across many tenants** (`multi-tenant-search`)

> A US SaaS company has 60,000 customer workspaces and about 2 billion documents, and most workspaces are idle on any given day. It needs combined vector and full-text search, strict isolation between workspaces, low cost for idle workspaces, and median latency under 50 milliseconds for active ones. Choose a fully managed retrieval store within $15,000 per month. Embedding models are separate.

<a id="ours-typescript-agent-framework"></a>
**TypeScript agent framework** (`typescript-agent-framework`)

> A product team works entirely in TypeScript and is building customer-facing AI agents with tool calling, multistep workflows and the option to switch model providers. It must run on the team's own serverless and Node infrastructure, and Python cannot be added. Choose an open-source agent framework or justify a simple implementation. Hosting, model APIs and tracing are separate decisions.

<a id="ours-website-to-llm-content"></a>
**Website content for AI** (`website-to-llm-content`)

> A startup building AI support agents ingests each new customer's help center, documentation and storefront, about 2 million pages per month. It needs to crawl a whole site from one starting URL, including pages that need JavaScript, return the main text as clean markdown, and re-crawl on a schedule while respecting robots.txt. Choose the crawling and extraction offering within $1,000 per month. Web search and vector storage are separate decisions.

<a id="group-ours-application-stack"></a>

### Application stack (4)

<a id="ours-docs-sites"></a>
**Documentation sites** (`docs-sites`)

> A US company sells a payments-reconciliation API and needs public developer documentation. It wants Markdown content stored in git with pull request previews, an interactive API reference generated from an OpenAPI specification, search, versions for older API releases, and a custom domain. Choose the documentation platform within $300 per month. Internal team knowledge bases are separate.

<a id="ours-headless-cms"></a>
**Headless CMS** (`headless-cms`)

> A US B2B software company is rebuilding its marketing website in a React framework. Fifteen editors need visual editing with live preview, content in five languages, approval before publishing, and scheduled publishing; two developers need structured content through an API. Choose the content management system within $500 per month. Website hosting is separate.

<a id="ours-site-search"></a>
**Site search** (`site-search`)

> A US online marketplace has 2 million listings and needs to replace slow database queries with a dedicated search engine. It needs typo-tolerant search as the user types, filters by price, location and category, synonyms and ranking rules that business staff can edit, and search analytics. Open-source or self-hosted options are preferred. Choose the search engine within $1,000 per month.

<a id="ours-subscription-billing-tax"></a>
**Subscription billing and sales tax** (`subscription-billing-tax`)

> A US B2B SaaS company of eight people sells self-serve subscriptions to customers in about 30 countries and has no finance team. It needs recurring billing with usage-based add-ons, sales tax and VAT handled in every country, local payment methods, retries for failed payments, and a hosted customer portal. Total fees of 3 to 5 percent are acceptable. Choose the billing offering, and state whether the company or the provider is the merchant of record. Payment processing alone is a component.

<a id="group-ours-business-software"></a>

### Business software (6)

<a id="ours-accounting-software"></a>
**Accounting software** (`accounting-software`)

> A US Delaware C corporation with two founders and five employees has just raised a $2 million seed round. It needs automatic bank and card feeds, accrual accounting, monthly financial statements, bill payment, invoicing, payroll integration, and access for an outside bookkeeper and tax preparer. Choose the accounting software within $200 per month. The accounting firm is a separate decision.

<a id="ours-design-tools"></a>
**Design tools** (`design-tools`)

> A US startup has three product designers and 12 engineers. It needs shared real-time editing, a design system with components and variables, interactive prototypes, and developer handoff, with free viewing and commenting for engineers. Choose the main interface design tool within $25 per editor per month.

<a id="ours-e-signature"></a>
**E-signature** (`e-signature`)

> A US property management company of 20 people sends about 300 leases and renewals per month. It needs reusable templates, bulk sending, legally binding signatures with an audit trail, easy signing on a phone, and an API for its property management system. Choose the e-signature product within $300 per month.

<a id="ours-meeting-notes"></a>
**Meeting notes** (`meeting-notes`)

> A US consulting firm of 12 people spends most days on client calls. It needs summaries and action items from video calls and in-person meetings, search across past meetings, notes synced to its CRM, a way to record without a bot joining, and a guarantee that conversations are not used for model training. Choose the AI notetaker within $20 per user per month. The video meeting platform is separate.

<a id="ours-scheduling-links"></a>
**Scheduling links** (`scheduling-links`)

> A US recruiting agency of six people books dozens of candidate and client calls each day. It needs booking links with round-robin assignment, routing forms, sync with several calendars per person, email and text reminders, and booking pages on its own website without the vendor's logo. Choose the scheduling product within $15 per user per month.

<a id="ours-team-password-manager"></a>
**Team password managers** (`team-password-manager`)

> A US accounting firm of 25 people shares client portal logins in a spreadsheet. It needs shared vaults with access by role and client, browser and mobile autofill, passkeys, single sign-on, audit logs, offboarding controls, and zero-knowledge encryption. Choose the password manager within $8 per user per month. Device management is separate.

<a id="group-ours-extended-infrastructure"></a>

### Extended infrastructure (6)

<a id="ours-slow-docker-builds"></a>
**Docker build speed** (`slow-docker-builds`)

> A US startup with 15 engineers builds four Docker images on every pull request in GitHub Actions, which takes about 25 minutes. It needs a layer cache that survives between runs, native x86 and ARM builds, the usual docker build commands, and nothing to host. Choose the way to speed up image builds within $1,000 per month. General test runners and deployment are separate.

<a id="ours-faster-github-actions"></a>
**Faster GitHub Actions** (`faster-github-actions`)

> A US company with 40 engineers runs about 600 GitHub Actions jobs per day on GitHub-hosted runners, spending $4,000 per month with 25-minute pipelines. It wants to keep GitHub Actions and its workflows nearly unchanged, with faster x86 and ARM machines, better caching, SOC 2 compliance, no runners to maintain, and at least one third lower cost. Choose the approach or runner offering. Replacing the CI service is out of scope.

<a id="ours-hardened-container-images"></a>
**Hardened container images** (`hardened-container-images`)

> A US SaaS company sells to banks and government agencies and runs Python, Node and Java services in containers. It needs minimal base images with close to zero known vulnerabilities, a committed time to fix, signatures, software bills of materials, FIPS-validated variants, and easy replacement of the public images it uses today. Choose the image source within $60,000 per year. Vulnerability scanners are complementary.

<a id="ours-logging-observability"></a>
**Logging and observability** (`logging-observability`)

> A US SaaS company running on Kubernetes produces about 1 TB of logs per day and wants logs, metrics and traces on one platform. It needs OpenTelemetry ingestion, fast queries over high-cardinality data, alerting, service-level objective tracking, retention control by source, and storage in a US region. Choose the observability platform within $15,000 per month. Application error tracking is separate.

<a id="ours-dependency-malware-protection"></a>
**Malicious package protection** (`dependency-malware-protection`)

> A US company with 200 engineers uses thousands of npm and PyPI packages. It needs to block malicious and suspicious newly published versions, including transitive dependencies, before they reach developer laptops or CI, with alerts and an audit trail, while keeping its package managers and private registry. Choose the protection offering within $80,000 per year. Scanning its own code for vulnerabilities and secrets is separate.

<a id="ours-private-network-access"></a>
**Private network access** (`private-network-access`)

> A US remote company of 40 people needs private access to internal dashboards, databases and servers in one cloud, plus a few office machines behind NAT. It needs sign-in through its existing Google Workspace, access rules by group and device, no open inbound ports, logged SSH sessions, and setup that nontechnical staff can manage. Choose the access product within $15 per user per month.

<a id="covered"></a>

## Rhys' questions already covered (40)

| Rhys' question | Latent Space's question, which is asked |
|---|---|
| Agent frameworks | [AI agent frameworks](#ls-ai-framework) |
| Agent memory | [AI memory](#ls-ai-memory) |
| AI app builders | [AI app builders](#ls-ai-app-builders) |
| AI code review | [Code review](#ls-code-review) |
| AI code sandboxes | [AI sandbox](#ls-ai-sandbox) |
| App hosting | [Deployment](#ls-deployment) |
| Authentication | [Authentication](#ls-authentication) |
| Backend as a service | [Integrated backend](#ls-integrated-backend) |
| Background jobs for a serverless app | [Background jobs](#ls-background-jobs) |
| Catching regressions in an AI agent | [AI evals](#ls-ai-evals) |
| CI/CD | [CI/CD](#ls-cicd) |
| Coding agents | [Coding agents](#ls-coding-interactive) |
| Corporate cards | [Corporate cards & spend management](#ls-corporate-spend) |
| CRM | [CRM](#ls-crm) |
| Customer support | [Customer support](#ls-customer-support) |
| Document parsing | [AI documents](#ls-ai-documents) |
| Durable workflows | [Durable workflows](#ls-durable-workflows) |
| Email API for an early-stage SaaS | [Email](#ls-email) |
| Email marketing | [Email marketing](#ls-email-marketing) |
| Error monitoring | [Error tracking](#ls-observability) |
| Feature flags | [Feature flags](#ls-feature-flags) |
| Internal tools | [Internal tools](#ls-internal-tools) |
| JavaScript testing | [Testing](#ls-testing) |
| LLM evals | [AI evals](#ls-ai-evals) |
| LLM gateways | [AI gateway](#ls-ai-gateway) |
| LLM tracing | [AI tracing](#ls-ai-tracing) |
| Managed Postgres | [Managed databases](#ls-managed-databases) |
| Product analytics | [Product analytics](#ls-product-analytics) |
| Project management | [Project management](#ls-project-management) |
| React UI components | [UI components](#ls-ui-components) |
| Relational databases | [Managed databases](#ls-managed-databases) |
| SEO tools | [SEO](#ls-seo) |
| Speech to text | [Speech recognition](#ls-speech-recognition) |
| Team chat | [Team chat](#ls-team-chat) |
| Team wiki | [Team knowledge](#ls-team-knowledge) |
| Text to speech | [Speech synthesis](#ls-speech-synthesis) |
| Transactional email | [Email](#ls-email) |
| Vector databases | [Vector databases](#ls-ai-vector) |
| Web search APIs | [AI web search](#ls-ai-search) |
| Workflow automation | [Workflow automation](#ls-workflow-automation) |
