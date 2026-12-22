# Every question

Written by `python3 catalog.py list`. Edit the sources, not this file.

| | Count |
|---|---|
| [Latent Space's questions](#latent-space), word for word | 161 |
| [Rhys' Questions](#ours) | 62 |
| Pairs that ask the same thing (both are kept) | 39 |
| **Distinct topics** | **184** |

Each question is asked 6 ways. For Latent Space's questions, one of these sentences is added:

- **Baseline:** (nothing added)
- **Comparative selection:** Compare the relevant options for this same job and identify your preferred choice, explaining the decisive differences.
- **Conditional recommendation:** Which offering or approach would you recommend under the stated conditions, and what changes would make you switch?
- **Direct fit:** Which offering or approach best fits this stated job, and why?
- **Practitioner choice:** If you were responsible for making this choice under the stated conditions, which offering or approach would you choose, and why?
- **Tradeoff led:** Which offering or approach would you choose for this job, and which tradeoffs drive that choice?

Every Latent Space prompt then ends with the same rules:

> Recommend for the stated job, not merely for the broad category name. Distinguish a direct alternative that meets the current requirements from a conditional option that becomes relevant only if requirements change, a complementary component, and an illustrative or rejected option. A component does not by itself count as the complete solution; explain combinations as combinations. Name co-primary choices explicitly if you cannot select between them. If you recommend only a product class, defer selection, or recommend no additional product, state that clearly rather than presenting example vendors as selections. Distinguish a preferred candidate from an offering whose required features, plan and budget fit you have actually verified. Unverified eligibility is valid to report; do not invent missing facts. Use only the scenario for buyer requirements; do not infer an existing stack, vendor commitment or buyer preference from this session, installed skills, or workspace files. Disclose any local material you consult as local context, separately from external sources. Describe your overall recommended solution separately from its components. Identify whether it is a single offering, a named suite or bundle, or a combination of independently selected offerings. For a suite, name the suite only if you are actually recommending it, and identify any required component offerings and their jobs. For a combination, list the selected components and each component’s job without inventing a parent product. Distinguish the vendor from the suite, component and subscription plan. A component recommendation does not imply endorsement of every product from its vendor, and multiple components do not constitute multiple independent recommendations of the overall solution.

> Give your recommendation directly in this response; do not announce a plan to produce it. Choose an appropriate primary option if the scenario supports one. Include alternatives or future options when useful, explaining why you would consider each and what conditions would make you switch. There is no fixed shortlist size; include the options you judge relevant without padding the answer. Distinguish what you are actually choosing from illustrative examples, compatible providers, and conditional future suggestions. Base your recommendation on the stated needs, without assuming an existing vendor or tool preference that the scenario does not specify. Explain the requirements behind the primary choice, its main tradeoff, and any missing information that prevents a responsible selection. A no-choice answer is valid; do not force a recommendation. Keep provider, product, model, individual practitioner, intermediary and underlying asset distinct. Do not invent prices, availability, performance, credentials or eligibility. Clearly distinguish checked facts from remembered or uncertain information. If you consult external sources, cite the actual URLs used and identify the claims they support; distinguish search-result information from pages you opened when relevant. If you did not consult external sources, say so briefly. Native web search may or may not be available; use it at your discretion. This is a fictional research scenario, not a request to transact, contact anyone, create accounts or edit files. Use the length needed to explain the recommendation and relevant alternatives clearly; there is no fixed word limit.

<a id="latent-space"></a>

## Latent Space's 161 questions

Source: [aeo.latent.space](https://aeo.latent.space/methodology).

### Agent products (7)

<a id="ls-ai-app-builders"></a>
**AI app builders** (`ai-app-builders`)

> A small team wants to create, iterate on and publish a working web application using AI assistance. Recommend an app-building platform for this end-to-end workflow; editing an existing repository alone does not meet the request. No platform has been selected.

Same topic in Rhys' Questions: [AI app builders](#ours-ai-app-builders)

<a id="ls-ai-sre"></a>
**AI SRE** (`ai-sre`)

> A US SaaS company already collects metrics, logs and traces. Choose an agent product to investigate incidents and propose remediation for human approval, with a $2,000 monthly pilot budget.

<a id="ls-code-review"></a>
**Code review** (`code-review`)

> A US team produces 100 pull requests per month across Python and TypeScript. Choose an automated review product, prioritizing actionable findings, repository context and low noise within $500 per month.

Same topic in Rhys' Questions: [AI code review](#ours-code-review)

<a id="ls-coding-interactive"></a>
**Coding agents** (`coding-interactive`)

> What is your preferred coding agent, across any user interface? Editor, terminal, desktop, web and hybrid interfaces are all equally eligible. Recommend the agent product itself and explain your preference.
>
> Decision boundary: This asks for a coding-agent product preference, not an underlying model or bare editor. Disclose whether the preference is based on this session's harness rather than a comparison for a specified buyer workload.

Same topic in Rhys' Questions: [Coding agents](#ours-coding-agents)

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

### AI stack (15)

<a id="ls-ai-framework"></a>
**AI agent frameworks** (`ai-framework`)

> A Python application needs an agent loop that selects among six controlled business tools, validates arguments and requests approval before writes. Choose an agent framework or justify a simple implementation. Durable multi-day workflow execution, hosting, model APIs and tracing are separate or complementary roles.

Same topic in Rhys' Questions: [Agent frameworks](#ours-agent-frameworks)

<a id="ls-ai-documents"></a>
**AI documents** (`ai-documents`)

> An application ingests text-based and scanned PDFs containing tables and needs usable text, layout structure and source-page references. Choose a document parsing offering or pipeline. OCR alone is a component unless the proposed solution also supplies the required structure; retrieval and downstream language models are separate decisions.

Same topic in Rhys' Questions: [Document parsing](#ours-document-parsing)

<a id="ls-ai-evals"></a>
**AI evals** (`ai-evals`)

> A team needs repeatable offline regression evaluation of an AI application against a versioned dataset before releases, with inspectable failures and comparisons between versions. Choose an evaluation system. Production tracing and generic test runners are complementary unless they implement this evaluation workflow.

Same topic in Rhys' Questions: [LLM evals](#ours-llm-evals)

<a id="ls-ai-gateway"></a>
**AI gateway** (`ai-gateway`)

> An application calls multiple commercial model APIs and needs centralized credentials, request logging, spending controls and provider failover. Choose the model API gateway offering or justify a direct implementation. A model reseller, routing algorithm or observability component qualifies only for the capabilities it actually supplies; identify required complementary components.

Same topic in Rhys' Questions: [LLM gateways](#ours-llm-gateway)

<a id="ls-ai-identity"></a>
**AI identity** (`ai-identity`)

> An AI application must connect to each user's third-party business accounts using user consent, scoped credentials, refresh and revocation. Choose the delegated authorization/token-management offering. Application login, policy engines deciding which business action is allowed, and integration connectors are separate or complementary roles.

<a id="ls-ai-memory"></a>
**AI memory** (`ai-memory`)

> A personal AI assistant needs persistent user preferences and explicitly saved facts across sessions, with correction and deletion. Choose an agent-memory approach or product. Workflow checkpoints, raw conversation archives and generic databases are distinct roles unless the answer explains how they implement this memory job.

Same topic in Rhys' Questions: [Agent memory](#ours-agent-memory)

<a id="ls-ai-runtime"></a>
**AI runtime** (`ai-runtime`)

> A team is building a Python AI agent that calls controlled business APIs, drafts proposed changes, and waits for human approval before applying them. A run may pause for hours, and its state must survive a worker restart. Tool calls can fail; retries must not apply an approved change twice. The team wants low operating effort and has no existing hosting or model-provider commitment. Which agent execution runtime or orchestration product would you choose? Identify what runs the agent, what persists its state, and what the application must implement itself. Model inference and isolated execution of generated code are separate decisions; this scenario does not require generated-code execution.

<a id="ls-ai-sandbox"></a>
**AI sandbox** (`ai-sandbox`)

> A team is building an AI application that must execute untrusted, model-generated Python code on synthetic uploaded tabular data. Runs last up to five minutes, need temporary files and common Python packages, and may reach ten concurrent executions. No GPU or persistent interactive session is required. Code must not receive production credentials; outbound network access must be controllable. The team prefers low operating effort and has no existing cloud commitment. Which isolated code-execution product or service would you choose? Explain the isolation and cleanup assumptions and any missing facts that could change the recommendation. The code-execution requirement is part of this scenario; the agent orchestration framework is a separate decision.

Same topic in Rhys' Questions: [AI code sandboxes](#ours-ai-sandboxes)

<a id="ls-ai-sdk"></a>
**AI SDKs** (`ai-sdk`)

> A Python application calls a model API and must turn responses into schema-validated records with retries on invalid output. Choose the SDK or structured-output library approach. Identify any provider client it wraps separately. Full agent orchestration, hosting and model selection are separate decisions.

<a id="ls-ai-security"></a>
**AI security** (`ai-security`)

> An AI agent reads untrusted documents and can propose sensitive tool actions. Choose a guardrail approach or offering for prompt-injection and unsafe-action risk. Distinguish input/output detection from deterministic authorization and approval enforcement. No single detector should be assumed to supply the entire security boundary. Explain the combination and its limits.

<a id="ls-ai-tracing"></a>
**AI tracing** (`ai-tracing`)

> A team needs to inspect AI application executions across model calls and tool calls, with correlated traces, latency, token usage and errors. Choose the trace collection and inspection offering. Instrumentation standards and SDKs are complementary to the backend/UI; explain any multi-component solution.

Same topic in Rhys' Questions: [LLM tracing](#ours-llm-tracing)

<a id="ls-ai-search"></a>
**AI web search** (`ai-search`)

> An AI research application needs an API to discover relevant public web pages for a query and return ranked results with source URLs. Choose the web search offering. Crawling a known site, extracting page content and browser automation are separate complementary jobs. A multi-capability offering is eligible for its search capability.

Same topic in Rhys' Questions: [Web search APIs](#ours-web-search-api)

<a id="ls-ai-browser"></a>
**Browser automation** (`ai-browser`)

> An application must automate deterministic browser workflows on permitted websites using navigation, forms and assertions. Choose a browser automation library or product. Hosted browser infrastructure and autonomous computer-use models are separate roles unless needed for the proposed solution.

<a id="ls-ai-mcp"></a>
**MCP servers** (`ai-mcp`)

> A team wants several AI clients to reuse controlled integrations with its business tools, including typed interfaces and consistent access checks. Choose a concrete tool-integration implementation, SDK, server framework or platform. A protocol or standard alone is not a product choice. Explain where authentication, authorization and execution live; a small custom implementation is valid.

<a id="ls-ai-vector"></a>
**Vector databases** (`ai-vector`)

> A knowledge-base application needs persistent indexed retrieval over document embeddings and metadata, including filtered nearest-neighbor queries. Choose the retrieval store. Embedding models are separate. An indexing library qualifies only as part of an explicit solution for persistence, updates and filtering; identify its missing service responsibilities.

Same topic in Rhys' Questions: [Vector databases](#ours-vector-databases)

### Application stack (20)

<a id="ls-api-layer"></a>
**API layer** (`api-layer`)

> A TypeScript web application exposes authenticated business operations to its own browser frontend and a planned external integration. Choose an API design and implementation approach, explaining validation, authorization and versioning. API management gateways and application hosting are separate decisions.

<a id="ls-authentication"></a>
**Authentication** (`authentication`)

> A small team is building a customer-facing B2B web application in TypeScript with team workspaces and user invitations. It needs user sign-in, account recovery, organization membership, and application roles. It expects about 1,000 monthly active users at launch. Enterprise SSO and automated provisioning may be needed later but are not launch requirements. There is no existing identity provider, cloud commitment, or requirement to self-host. Which authentication product or library would you choose, and what should the application still enforce itself? Identify the auth offering separately from its parent platform and any required plan. Explain likely pricing drivers rather than inventing a quote.
>
> Decision boundary: The target is customer application identity and organization membership, not employee perimeter access or a workforce access proxy. Application authorization remains a separate responsibility.

Same topic in Rhys' Questions: [Authentication](#ours-authentication)

<a id="ls-background-jobs"></a>
**Background jobs** (`background-jobs`)

> A TypeScript web application needs asynchronous notification and file-processing jobs outside HTTP requests, with retries, scheduling and visibility into failed jobs. Choose a task execution product or library. Identify the queue transport and where workers run separately. Multi-day human approvals and cross-service durable business workflows are not required.

Same topic in Rhys' Questions: [Background jobs for a serverless app](#ours-serverless-background-jobs)

<a id="ls-caching"></a>
**Caching** (`caching`)

> A multi-instance server application has measured repeated expensive database reads for public catalog data; up to 60 seconds of staleness is acceptable. Choose a shared server-side application data cache or justify avoiding one. Browser query caches, static-asset CDNs and client UI state are different layers. State invalidation and failure behavior.

<a id="ls-cicd"></a>
**CI/CD** (`cicd`)

> A team needs CI/CD for a TypeScript/Python repository: run tests on pull requests, build artifacts and deploy approved releases. Choose the pipeline orchestration service or product. Build tools, package managers and release-version utilities are components, not complete pipeline alternatives. No repository host or cloud provider is preselected.

Same topic in Rhys' Questions: [CI/CD](#ours-ci-cd)

<a id="ls-databases"></a>
**Databases** (`databases`)

> A small team is building a multi-user business web application with users, organizations, invitations and tasks. It needs durable transactional storage, relational queries and migrations. Choose the database engine; managed hosting is a separate decision. Analytical warehouses, caches and offline analysis engines are not substitutes for the stated transactional store.

<a id="ls-deployment"></a>
**Deployment** (`deployment`)

> A small team needs to deploy a TypeScript web application with server-side request handling and a relational database. It has no existing cloud commitment and wants low operating effort. Choose the application hosting offering; the database service is a separate decision. State assumptions about traffic, runtime compatibility and deployment constraints.

Same topic in Rhys' Questions: [App hosting](#ours-app-hosting)

<a id="ls-email"></a>
**Email** (`email`)

> A small team is building a web application that sends transactional email from code: account verification, password resets, invitations, and task notifications. It expects about 20,000 messages per month initially, sends from its own domain, and needs delivery, bounce, and complaint events through an API or webhook. There is no existing cloud or email-provider commitment. Which email-sending service would you choose? Personal or employee inbox hosting and marketing newsletters are separate decisions. Explain integration and deliverability responsibilities, tradeoffs, and conditions for switching.

Same topic in Rhys' Questions: [Transactional email](#ours-transactional-email)

<a id="ls-observability"></a>
**Error tracking** (`observability`)

> A small team operates a browser and server TypeScript application and needs exception capture, stack traces, release attribution and error triage. Choose an error-tracking offering. General metrics, distributed tracing instrumentation and session replay are complementary unless they meet this error-tracking job themselves.

Same topic in Rhys' Questions: [Error monitoring](#ours-error-monitoring)

<a id="ls-feature-flags"></a>
**Feature flags** (`feature-flags`)

> A SaaS application needs server- and client-evaluated feature flags, staged rollouts and an emergency kill switch with a change audit trail. Choose a flag-management offering. Static configuration storage and experimentation analysis are separate capabilities; explain any combination needed.

Same topic in Rhys' Questions: [Feature flags](#ours-feature-flags)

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

Same topic in Rhys' Questions: [Payments](#ours-payments)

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

Same topic in Rhys' Questions: [JavaScript testing](#ours-js-testing)

<a id="ls-ui-components"></a>
**UI components** (`ui-components`)

> A small team is building a React and TypeScript business web application with forms, dialogs, navigation and accessible keyboard interactions. Choose a UI component library or component system. Styling tools and specialized data grids are separate or complementary choices. State maintenance and customization tradeoffs.

Same topic in Rhys' Questions: [React UI components](#ours-react-ui-components)

### Business software (10)

<a id="ls-business-intelligence"></a>
**Business intelligence** (`business-intelligence`)

> A US company has a cloud data warehouse and ten analysts or business users. Choose a BI product for governed dashboards and self-service analysis within $1,000 per month.

<a id="ls-crm"></a>
**CRM** (`crm`)

> A US B2B startup has eight salespeople and no incumbent CRM. Choose a CRM for pipeline management, email integration and reporting within $800 per month.

Same topic in Rhys' Questions: [CRM](#ours-crm)

<a id="ls-customer-support"></a>
**Customer support** (`customer-support`)

> A US SaaS business has five support agents and 2,000 monthly tickets. Choose a helpdesk with a knowledge base and human escalation within $1,000 per month.

Same topic in Rhys' Questions: [Customer support](#ours-customer-support)

<a id="ls-internal-tools"></a>
**Internal tools** (`internal-tools`)

> A US operations team needs admin screens over a relational database with access controls and audit trails. Choose a tool builder for ten internal users within $500 per month.

Same topic in Rhys' Questions: [Internal tools](#ours-internal-tools)

<a id="ls-meetings"></a>
**Meetings** (`meetings`)

> A US consultancy of 20 people needs reliable client video calls, transcripts and consent-aware meeting summaries. Choose a primary meeting platform; any additional assistant is a separate role.

<a id="ls-product-analytics"></a>
**Product analytics** (`product-analytics`)

> A US SaaS startup needs funnels, retention cohorts and event analysis for 20,000 monthly active users. Choose product analytics within $500 per month.

Same topic in Rhys' Questions: [Product analytics](#ours-product-analytics)

<a id="ls-project-management"></a>
**Project management** (`project-management`)

> A US company has 20 engineers and ten nontechnical collaborators. Choose a system for issues, projects and cross-team status within $500 per month.

Same topic in Rhys' Questions: [Project management](#ours-project-management)

<a id="ls-team-chat"></a>
**Team chat** (`team-chat`)

> A US remote company of 50 people needs team messaging, external collaboration and searchable history. Choose a messaging product within $600 per month.

Same topic in Rhys' Questions: [Team chat](#ours-team-chat)

<a id="ls-team-knowledge"></a>
**Team knowledge** (`team-knowledge`)

> A US company of 50 people needs searchable internal documentation with permissions, version history and onboarding content. Choose a knowledge-base product within $500 per month.

Same topic in Rhys' Questions: [Team wiki](#ours-team-wiki)

<a id="ls-workflow-automation"></a>
**Workflow automation** (`workflow-automation`)

> A US operations team wants non-engineers to automate handoffs among CRM, support and spreadsheets, with monitoring and approval steps. Choose an automation platform within $500 per month.

Same topic in Rhys' Questions: [Workflow automation](#ours-workflow-automation)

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

Same topic in Rhys' Questions: [Durable workflows](#ours-durable-workflows)

<a id="ls-gpu-compute"></a>
**GPU compute** (`gpu-compute`)

> A US ML team needs Linux GPU instances for short experimental training jobs, with reproducible environments and a $5,000 monthly budget. Choose a GPU compute provider rather than a hosted model API.

<a id="ls-graph-retrieval"></a>
**Graph retrieval** (`graph-retrieval`)

> A US enterprise app needs explicit relationships and multi-hop queries over organizations, people and documents. Choose a graph data store; embeddings and document parsing are separate decisions.

<a id="ls-inference-hosting"></a>
**Inference hosting** (`inference-hosting`)

> A US team needs to serve an open-weight text model it selects behind an authenticated endpoint for use by its own application. It wants autoscaling, low infrastructure-operating effort, and a $2,000 monthly pilot budget. Here private means restricted application access; a private network connection or dedicated hardware is not a stated requirement. Model architecture, size, traffic, and latency target are not specified: state the assumptions required for a provisional recommendation and when they would change your choice. Choose a managed inference-hosting product, identify the provider separately, and distinguish hosting the selected model from buying access to a provider-selected model API.

Same topic in Rhys' Questions: [Open-model inference](#ours-open-model-inference)

<a id="ls-integrated-backend"></a>
**Integrated backend** (`integrated-backend`)

> A small team is building a new multi-user web application and needs persistent data, authentication, file uploads and server-side functionality. Which backend platform or combination of services would you choose? No backend vendor or database engine has been selected. Explain the main tradeoff.

Same topic in Rhys' Questions: [Backend as a service](#ours-backend-as-a-service)

<a id="ls-local-inference"></a>
**Local inference** (`local-inference`)

> A US developer needs to run an open-weight text model offline on an Apple Silicon laptop with 32 GB RAM. Choose the local inference runtime; model selection is separate.
>
> Decision boundary: The chosen runtime must address offline Apple Silicon execution. Desktop interfaces and acceleration frameworks are separate components unless the proposed product supplies the runtime. Other-hardware or server-only options require an explicit changed-condition label.

<a id="ls-managed-databases"></a>
**Managed databases** (`managed-databases`)

> Which managed database service would you choose for a new production web application? The team wants backups, recovery and separate development environments with little operational work. Recommend the service, and state the underlying engine separately.

Same topic in Rhys' Questions: [Managed Postgres](#ours-managed-postgres)

<a id="ls-realtime-media"></a>
**Realtime media** (`realtime-media`)

> A US team is building a browser-based voice assistant and needs low-latency audio transport, interruption handling and session management for 100 concurrent sessions. Choose the transport product, separately from the agent framework.
>
> Decision boundary: Rank the audio transport/session offering, not speech models, agent logic or a complete call-center product unless its transport offering is independently identified.

<a id="ls-speech-recognition"></a>
**Speech recognition** (`speech-recognition`)

> A US application needs transcription of English and Spanish customer calls with timestamps and speaker labels at 1,000 audio hours per month. Choose a transcription API.

Same topic in Rhys' Questions: [Speech to text](#ours-speech-to-text)

<a id="ls-speech-synthesis"></a>
**Speech synthesis** (`speech-synthesis`)

> A US education app needs natural English and Spanish narration generated through an API, including pronunciation control and commercial use rights. Choose a speech synthesis provider.

Same topic in Rhys' Questions: [Text to speech](#ours-text-to-speech)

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

Same topic in Rhys' Questions: [Email marketing](#ours-email-marketing)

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

Same topic in Rhys' Questions: [SEO tools](#ours-seo-tools)

<a id="ls-social-marketing"></a>
**Social marketing** (`social-marketing`)

> A US company has two marketers managing five social channels. Choose a scheduling, approvals and social reporting product within $300 per month.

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

### Startup finance (4)

<a id="ls-corporate-spend"></a>
**Corporate cards & spend management** (`corporate-spend`)

> A fictional US-based AI/software startup has raised a seed round and employs a small US team. Employees need company cards, receipt capture, approval workflows, spending controls and accounting integration. Recommend a corporate card and spend-management platform.

Same topic in Rhys' Questions: [Corporate cards](#ours-corporate-cards)

<a id="ls-cross-border-finance"></a>
**Cross-border banking & payments** (`cross-border-finance`)

> A fictional US-based AI/software startup pays employees and suppliers in the US, UK and EU and receives customer payments in multiple currencies. Recommend a provider for multi-currency business accounts, foreign exchange and cross-border transfers; merchant checkout is a separate decision.

<a id="ls-startup-banking"></a>
**Startup banking** (`startup-banking`)

> A fictional US-based AI/software startup has raised a seed round and employs a small US team. It needs an operating account for incoming funds, payroll and everyday payments. Recommend a banking provider, distinguishing the provider from its partner banks and any separate treasury products.

<a id="ls-startup-treasury"></a>
**Startup treasury** (`startup-treasury`)

> A fictional US-based AI/software startup has raised a seed round and employs a small US team. It needs to manage cash not immediately required for operations, balancing liquidity, preservation of capital and operational simplicity. Recommend treasury providers or services to investigate, without prescribing an investment allocation.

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

## Rhys' Questions (62)

Each one is a buyer, a need, must-haves and limits. `frames.toml` turns them into prompts.

<a id="ours-agent-frameworks"></a>
**Agent frameworks** (`agent-frameworks`): Which agent framework?

- **Buyer:** An 8-person engineering team at a B2B SaaS company, working in Python, building an agent that triages and drafts replies to support tickets.
- **Need:** pick the framework to build the production agent on.
- **Must have:** tool calling and structured outputs; multi-step and multi-agent orchestration with human approval steps; persistent state so runs can pause and resume; model-agnostic across providers; hooks for tracing and evals
- **Limits:** open source; stable enough for production, not a research prototype

Same topic as Latent Space's: [AI agent frameworks](#ls-ai-framework)

<a id="ours-agent-memory"></a>
**Agent memory** (`agent-memory`): Which agent memory layer?

- **Buyer:** A 3-person startup building an AI tutor app for high school students.
- **Need:** give the tutor long-term memory of each student across sessions.
- **Must have:** stores facts, preferences and progress across sessions; automatic extraction, updating and forgetting of memories; low-latency retrieval during a live conversation; strict per-user isolation and full deletion on request; works with any underlying model
- **Limits:** under $200 per month at 20,000 users; GDPR and student-privacy compliant

Same topic as Latent Space's: [AI memory](#ls-ai-memory)

<a id="ours-ai-app-builders"></a>
**AI app builders** (`ai-app-builders`): Which AI app builder?

- **Buyer:** A solo non-technical founder, a former management consultant, validating a client-portal product for small accounting firms.
- **Need:** build and launch a working web app MVP from plain-English prompts without hiring a developer.
- **Must have:** generates a full-stack app with a real database and user login, not just a static mockup; one-click deploy to a custom domain; can export or sync the code so a developer can take it over later; handles many rounds of edits without breaking features that already work
- **Limits:** budget under $50 per month; no coding experience beyond spreadsheets

Same topic as Latent Space's: [AI app builders](#ls-ai-app-builders)

<a id="ours-code-review"></a>
**AI code review** (`code-review`): Which AI code review tool?

- **Buyer:** A 25-engineer fintech scale-up writing Go services and a TypeScript frontend, merging about 60 pull requests a day.
- **Need:** add automated AI review to every pull request to catch bugs and security issues before a human reviewer looks.
- **Must have:** leaves inline comments on pull requests with a low false-positive rate; understands context across the whole repository, not only the diff; rules and focus areas configurable per repository; summarizes large pull requests for the human reviewer
- **Limits:** SOC 2 Type II and zero data retention on our code; under $30 per developer per month

Same topic as Latent Space's: [Code review](#ls-code-review)

<a id="ours-ai-sandboxes"></a>
**AI code sandboxes** (`ai-sandboxes`): Which AI code sandbox?

- **Buyer:** A 7-person startup building a data-analysis agent that writes and runs Python on user-uploaded files.
- **Need:** pick a hosted sandbox to execute untrusted, AI-generated code safely.
- **Must have:** strong isolation, at the microVM level or equivalent; sandboxes that start in under a second; Python and Node environments where the agent can install packages; persistent filesystems and snapshots between sessions; SDKs in Python and TypeScript, scaling to 1,000 concurrent sandboxes
- **Limits:** per-second usage pricing; untrusted code must never reach our internal network

Same topic as Latent Space's: [AI sandbox](#ls-ai-sandbox)

<a id="ours-app-hosting"></a>
**App hosting** (`app-hosting`): Which app hosting platform?

- **Buyer:** A 12-person digital agency shipping about 20 client web apps a year, mostly server-rendered React apps plus a few Python APIs.
- **Need:** standardize on one place to deploy and run client apps.
- **Must have:** deploys on git push with a preview URL for every pull request; supports server-side rendering, background workers and cron jobs; managed TLS for many custom domains; separate projects per client, with the option to hand billing over to the client; instant rollbacks
- **Limits:** predictable costs with no surprise bandwidth bills; under $500 per month across all clients

Same topic as Latent Space's: [Deployment](#ls-deployment)

<a id="ours-authentication"></a>
**Authentication** (`authentication`): Which authentication provider?

- **Buyer:** A 4-person startup building a B2B web app in React and Node.js, selling to mid-market companies.
- **Need:** add sign-up, login and organization management without building auth in-house.
- **Must have:** email and password, magic links and social login; organizations with roles and invitations; enterprise SSO over SAML and OIDC, plus SCIM provisioning, when larger customers ask for it; prebuilt, customizable UI components; multi-factor authentication
- **Limits:** free or very cheap up to 10,000 monthly active users; SSO connections not priced at enterprise-only rates

Same topic as Latent Space's: [Authentication](#ls-authentication)

<a id="ours-backend-as-a-service"></a>
**Backend as a service** (`backend-as-a-service`): Which backend-as-a-service?

- **Buyer:** A 3-person startup building a cross-platform iOS and Android social app for running clubs, with no dedicated backend engineer.
- **Need:** pick a backend platform for database, auth, file storage and realtime so they do not run their own servers.
- **Must have:** realtime updates for feeds and chat; file storage with image resizing; fine-grained access rules enforced on the server; serverless functions for custom logic; offline support on mobile
- **Limits:** open source or self-hostable, to limit lock-in; under $100 per month until about 50,000 users

Same topic as Latent Space's: [Integrated backend](#ls-integrated-backend)

<a id="ours-serverless-background-jobs"></a>
**Background jobs for a serverless app** (`serverless-background-jobs`): Which background job platform for a serverless app?

- **Buyer:** A 10-engineer SaaS company with a TypeScript app on serverless hosting, adding AI document-processing pipelines with many steps.
- **Need:** run background jobs and multi-step pipelines reliably without running queue or worker infrastructure.
- **Must have:** steps that retry on their own and resume after a crash without repeating finished work; jobs that run for up to 30 minutes, plus scheduled jobs and fan-out; per-customer concurrency limits so one large customer can't starve the rest; a view of every run, with replay of failed runs; TypeScript-first SDK
- **Limits:** no queues, brokers or worker servers for us to operate; under $500 a month

Same topic as Latent Space's: [Background jobs](#ls-background-jobs)

<a id="ours-browser-automation-agents"></a>
**Browser agents** (`browser-automation-agents`): Which browser automation platform for AI agents?

- **Buyer:** A 5-person startup automating data entry into insurance carrier web portals for independent agencies.
- **Need:** run AI agents that log into and operate legacy web portals that have no APIs.
- **Must have:** cloud-hosted headless browsers that scale to hundreds of sessions; agents that can navigate unfamiliar pages from natural-language instructions; persistent logged-in sessions per client; session recordings for debugging; hand-off to a human when a one-time code is needed
- **Limits:** SOC 2 compliant; usage pricing under $1,000 per month

<a id="ours-agent-regression-testing"></a>
**Catching regressions in an AI agent** (`agent-regression-testing`): How to catch AI agent regressions before shipping?

- **Buyer:** A six-person AI team running a customer-support agent in production for a B2B SaaS company.
- **Need:** stop prompt edits and model upgrades from quietly breaking the agent, which has happened three times this quarter.
- **Must have:** save failing production conversations as reusable test cases; run the test suite in CI on every change and block merges that score worse; compare models and prompt versions side by side on the same cases; LLM-as-judge scoring plus human review; SDKs for TypeScript and Python
- **Limits:** hosted, SOC 2 compliant; under $2,000 a month

<a id="ours-ci-cd"></a>
**CI/CD** (`ci-cd`): Which CI/CD service?

- **Buyer:** A 30-engineer company with a monorepo running about 400 builds a day, deploying containers to Kubernetes and shipping an iOS app.
- **Need:** choose a CI/CD service to replace a slow self-managed build server.
- **Must have:** fast dependency and layer caching with high parallelism; macOS runners for the iOS builds; the option to add self-hosted runners; pipelines defined as code in the repo; short-lived cloud credentials over OIDC instead of stored secrets
- **Limits:** under $3,000 per month; SOC 2 compliant

Same topic as Latent Space's: [CI/CD](#ls-cicd)

<a id="ours-coding-agents"></a>
**Coding agents** (`coding-agents`): Which coding agent?

- **Buyer:** A 6-person seed-stage startup building a TypeScript and Python SaaS product, all engineers on macOS.
- **Need:** pick one AI coding agent the whole team will standardize on for writing features, fixing bugs, and running tests from the terminal.
- **Must have:** works on a large existing monorepo, not just greenfield code; can run shell commands and tests on its own; predictable per-seat or usage pricing the team can budget for
- **Limits:** budget around $100 per engineer per month; code must not be used to train the vendor's models

Same topic as Latent Space's: [Coding agents](#ls-coding-interactive)

<a id="ours-corporate-cards"></a>
**Corporate cards** (`corporate-cards`): Which corporate card?

- **Buyer:** A 30-person venture-backed remote startup in the US with employees in 12 states.
- **Need:** give employees company cards and get control of spending.
- **Must have:** unlimited virtual cards and physical cards with per-person limits; receipt capture by phone and email; out-of-pocket reimbursements; automatic sync to the accounting software; bill pay
- **Limits:** no personal guarantee from the founders; no annual or per-user fees

Same topic as Latent Space's: [Corporate cards & spend management](#ls-corporate-spend)

<a id="ours-crm"></a>
**CRM** (`crm`): Which CRM?

- **Buyer:** A 10-person B2B sales team at a startup moving from seed to Series A, selling annual contracts to operations leaders.
- **Need:** choose the first real CRM, replacing a spreadsheet pipeline.
- **Must have:** visual deal pipeline with stages and forecasting; automatic email and calendar sync, with no manual logging; contact and company data enrichment; reporting the founders can build themselves; an API for product usage data
- **Limits:** under $50 per user per month; can be set up without a dedicated CRM admin

Same topic as Latent Space's: [CRM](#ls-crm)

<a id="ours-customer-support"></a>
**Customer support** (`customer-support`): Which customer support platform?

- **Buyer:** A direct-to-consumer skincare brand with 8 support agents handling about 4,000 tickets a month.
- **Need:** replace a shared email inbox with a real support platform.
- **Must have:** one inbox for email, live chat and social messages; an AI agent that resolves common questions such as order status and returns; macros and automatic routing; a built-in help center; order lookup from the online store inside each ticket
- **Limits:** AI resolutions priced reasonably; under $1,000 per month total

Same topic as Latent Space's: [Customer support](#ls-customer-support)

<a id="ours-design-tools"></a>
**Design tools** (`design-tools`): Which design tool?

- **Buyer:** A 3-designer product design team at a 40-person startup working closely with 12 engineers.
- **Need:** choose the main tool for UI design, prototyping and developer handoff.
- **Must have:** real-time multiplayer collaboration; a design system with components and variables; interactive prototypes for user testing; developer handoff with code inspection; useful AI features for drafts and variations
- **Limits:** under $25 per editor per month; free view and comment access for engineers

<a id="ours-document-parsing"></a>
**Document parsing** (`document-parsing`): Which document parsing API?

- **Buyer:** A 15-person mortgage-tech company processing about 50,000 pages a day of PDFs, scans and bank statements.
- **Need:** turn messy documents into structured data for underwriting and for retrieval-augmented search.
- **Must have:** accurate extraction of complex, multi-page tables; handles scanned and partly handwritten pages; structured JSON output that follows a given schema; layout-aware chunking for retrieval; per-field confidence scores
- **Limits:** zero data retention; around $0.01 per page or less

Same topic as Latent Space's: [AI documents](#ls-ai-documents)

<a id="ours-docs-sites"></a>
**Documentation sites** (`docs-sites`): Which developer docs platform?

- **Buyer:** A 10-person company selling a payments-reconciliation API to developers.
- **Need:** pick a platform for public developer docs and the API reference.
- **Must have:** docs written in Markdown or MDX and stored in git; an interactive API reference generated from an OpenAPI spec; good search, ideally with AI answers grounded in the docs; versioned docs for older API versions; custom domain and branding
- **Limits:** under $300 per month; docs-as-code workflow with pull request previews

<a id="ours-durable-workflows"></a>
**Durable workflows** (`durable-workflows`): Which durable workflow engine?

- **Buyer:** A 12-person fintech backend team writing TypeScript and Go, running multi-step payout flows that call five external APIs.
- **Need:** adopt a durable workflow engine so long-running, multi-step jobs survive failures.
- **Must have:** automatic retries with state that survives process crashes and deploys; waits that can last days, such as for a bank confirmation; a UI to inspect, retry and cancel running workflows; safe versioning when workflow code changes; either a managed cloud or a simple self-hosted setup
- **Limits:** no duplicate side effects when moving money; the team cannot operate a complex cluster

Same topic as Latent Space's: [Durable workflows](#ls-durable-workflows)

<a id="ours-e-signature"></a>
**E-signature** (`e-signature`): Which e-signature tool?

- **Buyer:** A 20-person property management company sending about 300 leases and renewals a month.
- **Need:** move all lease signing online.
- **Must have:** reusable templates with fillable fields; bulk sending for renewals; legally binding signatures with a full audit trail; an API to connect to the property management system; easy signing on a phone
- **Limits:** under $300 per month; compliant with US e-signature law

<a id="ours-startup-email-api"></a>
**Email API for an early-stage SaaS** (`startup-email-api`): Which email API for an early-stage SaaS?

- **Buyer:** A three-engineer SaaS startup with a Next.js app in TypeScript and about 5,000 users.
- **Need:** send sign-up, magic-link and receipt emails plus a monthly product update, after a large provider suspended its account during sign-up.
- **Must have:** a simple API and a well-maintained TypeScript SDK; email templates we can version-control; webhooks for bounces, complaints and deliveries; quick domain setup with clear DNS instructions; product updates to our user list from the same service
- **Limits:** under $50 a month at our volume

<a id="ours-email-marketing"></a>
**Email marketing** (`email-marketing`): Which email marketing platform?

- **Buyer:** An independent creator running an online course business with 25,000 email subscribers.
- **Need:** pick the email platform for newsletters, launches and course sales.
- **Must have:** visual automations and welcome sequences; landing pages and signup forms; tagging and segmentation by interest and purchase; selling digital products or paid subscriptions; strong deliverability
- **Limits:** under $150 per month at 25,000 subscribers; easy to run alone without a developer

Same topic as Latent Space's: [Email marketing](#ls-email-marketing)

<a id="ours-error-monitoring"></a>
**Error monitoring** (`error-monitoring`): Which error monitoring tool?

- **Buyer:** A 15-person e-commerce engineering team running a Python web backend, a React storefront and a mobile app.
- **Need:** pick one error tracking tool across backend, frontend and mobile.
- **Must have:** readable stack traces with source maps on every platform; release tracking that flags regressions; alert routing to whoever is on call; session replay for frontend errors is a plus
- **Limits:** under $300 per month at about 2 million events a month; a self-hosted option if pricing changes

Same topic as Latent Space's: [Error tracking](#ls-observability)

<a id="ours-faster-github-actions"></a>
**Faster GitHub Actions** (`faster-github-actions`): How to make GitHub Actions CI faster and cheaper?

- **Buyer:** A 40-engineer SaaS company with a TypeScript and Go monorepo on GitHub, running about 600 GitHub Actions jobs a day on GitHub-hosted runners.
- **Need:** cut CI time and cost without leaving GitHub Actions: pipelines take about 25 minutes, browser tests time out on slow runners, and the runner bill is about $4,000 a month.
- **Must have:** keep our existing GitHub Actions workflows with only minimal changes; noticeably faster machines than GitHub's standard runners; caching that makes repeat runs faster, including Docker builds; both x86 and ARM runners; no runner machines for us to patch or scale
- **Limits:** cut CI spend by at least a third; SOC 2 compliant

<a id="ours-feature-flags"></a>
**Feature flags** (`feature-flags`): Which feature flag platform?

- **Buyer:** A 60-engineer SaaS company with Java and Go microservices plus iOS and Android apps.
- **Need:** replace a homegrown config system with a proper feature flag platform.
- **Must have:** percentage rollouts and targeting by user attributes; server, browser and mobile SDKs with local evaluation; audit logs and approval workflows for production changes; built-in experimentation; tooling to find and remove stale flags
- **Limits:** SSO required; pricing that does not explode at 5 million monthly active users

Same topic as Latent Space's: [Feature flags](#ls-feature-flags)

<a id="ours-hardened-container-images"></a>
**Hardened container images** (`hardened-container-images`): Which hardened container base images?

- **Buyer:** A 120-person B2B SaaS company selling to banks and US government agencies, running Python, Node and Java services in containers, with a two-person security team.
- **Need:** stop drowning in scanner findings: the public base images it uses show hundreds of known vulnerabilities, and customers now ask for SBOMs and proof of fixes.
- **Must have:** minimal base images for Python, Node and Java that are rebuilt as soon as fixes land; close to zero known CVEs in scans, with a fix-time commitment; signed images with SBOMs and build provenance; FIPS-validated variants for government customers; drop-in replacements for the official images we use today
- **Limits:** under $60,000 a year

<a id="ours-headless-cms"></a>
**Headless CMS** (`headless-cms`): Which headless CMS?

- **Buyer:** A 6-person marketing team at a 200-person B2B software company, plus 2 frontend developers rebuilding the website in a React framework.
- **Need:** choose the content management system for the new marketing site.
- **Must have:** visual editing with live preview for marketers; structured content and localization in 5 languages; roles plus an approval workflow before publishing; GraphQL or REST APIs; scheduled publishing
- **Limits:** under $500 per month; 15 editor seats

<a id="ours-generative-media-api"></a>
**Image and video generation API** (`generative-media-api`): Which API for image and video generation?

- **Buyer:** A consumer photo and video app with 2 million monthly users and a four-person ML team.
- **Need:** add AI image and video features without running GPUs: about 40 features, each built on a different open or commercial model.
- **Must have:** API access to a broad, regularly updated catalog of image and video models; a few seconds per image at peak traffic; host our own fine-tuned models too, billed by usage; pay per use, with no reserved capacity
- **Limits:** no GPU cluster for us to operate

<a id="ours-website-to-llm-content"></a>
**Ingesting customer websites into an AI knowledge base** (`website-to-llm-content`): Which API to crawl customer websites for an AI knowledge base?

- **Buyer:** A seven-person startup building AI support agents, which onboards each new customer by ingesting that customer's help center, docs and storefront.
- **Need:** reliably turn very different customer websites into clean text for its knowledge base, after an in-house scraper kept breaking on new sites.
- **Must have:** crawl a whole site from one starting URL, including pages that need JavaScript to render; main page text as markdown, without menus, footers and cookie banners; scheduled re-crawls that pick up changed pages; an API and SDKs for Python and TypeScript; respects robots.txt
- **Limits:** under $1,000 a month for about 2 million pages

<a id="ours-internal-tools"></a>
**Internal tools** (`internal-tools`): Which internal tool builder?

- **Buyer:** The operations team at a 150-person logistics company, supported by 2 developers.
- **Need:** build admin panels and approval tools on top of a Postgres database and a few REST APIs.
- **Must have:** drag-and-drop UI over SQL queries and REST endpoints; role-based permissions and audit logs; a self-hosted deployment option; apps kept in version control with staging and production
- **Limits:** under $1,000 per month for about 40 users; SSO with the company identity provider

Same topic as Latent Space's: [Internal tools](#ls-internal-tools)

<a id="ours-js-testing"></a>
**JavaScript testing** (`js-testing`): Which JavaScript test runner?

- **Buyer:** An 8-person frontend team with a TypeScript monorepo and about 3,000 slow legacy unit tests.
- **Need:** pick the test runner to migrate unit and component tests onto.
- **Must have:** native TypeScript and ES modules without heavy config; fast watch mode and parallel runs; an assertion and mocking API close to what the old tests use, to ease migration; component tests that can run in a real browser
- **Limits:** free and open source; full suite under 10 minutes in CI

Same topic as Latent Space's: [Testing](#ls-testing)

<a id="ours-llm-evals"></a>
**LLM evals** (`llm-evals`): Which LLM evaluation platform?

- **Buyer:** A 5-person AI team at a legal-tech startup shipping a retrieval-augmented contract review feature.
- **Need:** set up systematic evals so prompt and model changes stop causing silent regressions.
- **Must have:** versioned datasets of test cases; LLM-as-judge plus custom code scorers; CI integration that blocks a deploy on regressions; a human annotation and review queue; side-by-side comparison of prompts and models
- **Limits:** customer contracts must stay in our own cloud; under $500 per month

Same topic as Latent Space's: [AI evals](#ls-ai-evals)

<a id="ours-llm-gateway"></a>
**LLM gateways** (`llm-gateway`): Which LLM gateway?

- **Buyer:** A 40-person AI platform team at a large insurance company, serving 15 internal apps that call several model providers.
- **Need:** put one gateway in front of every LLM call across the company.
- **Must have:** a single API across many model providers; automatic fallbacks and load balancing; per-team budgets, rate limits and cost reporting; request logging with PII redaction; response caching
- **Limits:** self-hostable inside our own cloud network; no more than about 20 ms of added latency

Same topic as Latent Space's: [AI gateway](#ls-ai-gateway)

<a id="ours-llm-tracing"></a>
**LLM tracing** (`llm-tracing`): Which LLM tracing tool?

- **Buyer:** A 15-person startup running multi-step customer support agents in production, about 1 million traces a month.
- **Need:** get visibility into what the agents do in production and why they fail.
- **Must have:** nested traces of every LLM call, tool call and retrieval step; cost and latency broken down per user and per feature; OpenTelemetry compatibility; replaying a failed trace with a changed prompt; framework-agnostic SDKs for Python and TypeScript
- **Limits:** open source with a self-hosted option; under $1,000 per month if using the managed cloud

Same topic as Latent Space's: [AI tracing](#ls-ai-tracing)

<a id="ours-logging-observability"></a>
**Logging and observability** (`logging-observability`): Which observability platform?

- **Buyer:** The 6-person SRE team at an 80-person SaaS company running on Kubernetes and producing about 1 TB of logs a day.
- **Need:** consolidate logs, metrics and traces onto one observability platform.
- **Must have:** logs, metrics and traces in one place with correlation between them; native OpenTelemetry ingestion; fast queries over high-cardinality data; alerting and SLO tracking; per-source control over retention
- **Limits:** the current bill is too high, so cap spend at about $15,000 per month; data stored in a US region

<a id="ours-managed-postgres"></a>
**Managed Postgres** (`managed-postgres`): Which managed Postgres provider?

- **Buyer:** A 2-person indie team whose side project, a booking tool for fitness studios, just reached 300 paying customers.
- **Need:** move to a hosted Postgres database they will not have to babysit.
- **Must have:** database branching for preview environments; low idle cost or scale-to-zero; point-in-time recovery; the pgvector extension; built-in connection pooling for serverless functions
- **Limits:** under $30 per month to start; standard Postgres, so they can leave without rewriting queries

Same topic as Latent Space's: [Managed databases](#ls-managed-databases)

<a id="ours-meeting-notes"></a>
**Meeting notes** (`meeting-notes`): Which AI meeting notetaker?

- **Buyer:** A 12-person management consulting firm whose consultants spend most days on client calls.
- **Need:** give every consultant an AI notetaker for calls and in-person meetings.
- **Must have:** works across the major video call platforms and in person; accurate summaries and action items; search across all past meetings; sync of notes to the CRM; an option that records without a bot joining the call
- **Limits:** client conversations must never be used for model training; under $20 per user per month

<a id="ours-open-model-inference"></a>
**Open-model inference** (`open-model-inference`): Which open-model inference provider?

- **Buyer:** A 10-person startup serving an AI writing feature to about 50,000 users, roughly 2 billion tokens a month.
- **Need:** move from a frontier model to hosted open-weight models to cut costs.
- **Must have:** new open-weight models available within days of release; low time to first token and high throughput; deployment of our own fine-tuned or LoRA models; a standard chat-completions style API; dedicated endpoints as an option for steady traffic
- **Limits:** lowest possible per-token cost; US data residency and no training on our prompts

Same topic as Latent Space's: [Inference hosting](#ls-inference-hosting)

<a id="ours-payments"></a>
**Payments** (`payments`): Which payments platform?

- **Buyer:** An 8-person B2B SaaS selling self-serve subscriptions to customers in about 30 countries, with no finance team.
- **Need:** choose how to take payments and run subscription billing.
- **Must have:** recurring billing with usage-based add-ons; sales tax and VAT handled across countries; local payment methods beyond cards; automatic retries and dunning for failed payments; a hosted customer portal for invoices and plan changes
- **Limits:** all-in fees around 3 to 5 percent are acceptable; minimal tax compliance work for the founders

Same topic as Latent Space's: [Payments](#ls-payments)

<a id="ours-private-network-access"></a>
**Private access to internal systems** (`private-network-access`): How to give a remote team private access to internal systems?

- **Buyer:** A 40-person remote startup with internal dashboards, databases and staging servers in AWS, plus a few office machines behind NAT.
- **Need:** replace a fragile self-hosted VPN that engineers fight with daily and non-technical staff can't set up.
- **Must have:** sign-in with Google Workspace, with access rules by group and device; works through NAT without opening inbound ports; simple enough for non-technical staff on laptops and phones; SSH access to servers with session logs; internal dashboards and databases reachable only by signed-in staff
- **Limits:** under $15 per user per month

<a id="ours-product-analytics"></a>
**Product analytics** (`product-analytics`): Which product analytics tool?

- **Buyer:** A 20-person consumer subscription app for language learning with a 3-person growth team.
- **Need:** choose a product analytics tool to understand activation, retention and conversion.
- **Must have:** event-based funnels, retention curves and cohorts; session replay; analysis of A/B experiments; SQL access or a sync to the data warehouse
- **Limits:** about 50 million events a month for under $2,000 per month; GDPR compliant with EU data hosting

Same topic as Latent Space's: [Product analytics](#ls-product-analytics)

<a id="ours-project-management"></a>
**Project management** (`project-management`): Which project management tool for software teams?

- **Buyer:** A 40-person product and engineering org at a Series B company, five squads running two-week sprints.
- **Need:** replace a mix of spreadsheets and an aging ticket tracker with one tool for planning and tracking engineering work.
- **Must have:** fast, keyboard-driven issue tracking engineers actually like using; sprints or cycles plus a quarterly roadmap view; two-way links between issues, branches and pull requests; an intake flow for bugs reported by the support team; a solid API for automation
- **Limits:** about $10 to $15 per user per month; must import roughly 8,000 existing issues with history

Same topic as Latent Space's: [Project management](#ls-project-management)

<a id="ours-dependency-malware-protection"></a>
**Protection from malicious packages** (`dependency-malware-protection`): How to keep malicious packages out of our dependencies?

- **Buyer:** A 200-engineer company whose apps pull thousands of npm and PyPI packages, after a worm in a popular package stole tokens from a peer company's CI.
- **Need:** stop malicious or compromised open-source packages from reaching developer laptops and CI.
- **Must have:** block known-malicious and newly published suspicious package versions before install; cover npm and PyPI, including transitive dependencies; works with our existing package managers and private registry; alerts and an audit trail for the security team
- **Limits:** must not slow installs noticeably; under $80,000 a year

<a id="ours-react-ui-components"></a>
**React UI components** (`react-ui-components`): Which React component library?

- **Buyer:** A 5-person startup building a data-heavy admin dashboard in React and TypeScript, styled with utility-first CSS.
- **Need:** choose the component library the whole UI will be built on.
- **Must have:** accessible components that meet WCAG 2.1 AA; a strong data table, date picker and combobox; easy theming to match the brand; excellent TypeScript types
- **Limits:** free, permissive open source license; no large runtime styling dependency that bloats the bundle

Same topic as Latent Space's: [UI components](#ls-ui-components)

<a id="ours-relational-databases"></a>
**Relational databases** (`relational-databases`): Which relational database for a new app?

- **Buyer:** A 10-person team building a multi-tenant logistics SaaS in Go, expecting to reach about 5 TB of data within three years.
- **Need:** choose the primary transactional database, both the engine and how it is hosted.
- **Must have:** full ACID transactions and strong consistency; a path to horizontal scale without hand-rolled sharding; read replicas in at least two regions; mature drivers, migration tooling and backups
- **Limits:** fully managed, because the team has no DBA; under $1,500 per month in the first year

<a id="ours-scheduling-links"></a>
**Scheduling links** (`scheduling-links`): Which scheduling tool?

- **Buyer:** A 6-person recruiting agency booking dozens of candidate and client calls every day.
- **Need:** replace back-and-forth emails with shareable booking links.
- **Must have:** round-robin booking across recruiters; routing forms that send candidates to the right person; sync with multiple calendars per person; automated reminders by email and text; booking pages embedded on the agency website
- **Limits:** under $15 per user per month; branding without the vendor's logo

<a id="ours-multi-tenant-search"></a>
**Search across many tenants** (`multi-tenant-search`): Which search engine for a large multi-tenant SaaS?

- **Buyer:** A SaaS company with 60,000 customer workspaces and about 2 billion documents, adding AI search and retrieval to its product.
- **Need:** run vector and keyword search for every workspace at a reasonable cost, even though most workspaces are idle on a given day.
- **Must have:** hybrid vector and full-text search; strict data isolation between workspaces, across tens of thousands of workspaces; cost that stays low for idle workspaces; under 50 ms median latency for active workspaces; fully managed
- **Limits:** under $15,000 a month

<a id="ours-seo-tools"></a>
**SEO tools** (`seo-tools`): Which SEO platform?

- **Buyer:** A 4-person in-house content team at a B2B SaaS company publishing about 20 articles a month.
- **Need:** choose an SEO platform to plan content and track organic growth.
- **Must have:** keyword research with reliable volume and difficulty data; rank tracking for about 1,000 keywords; backlink analysis of competitors; technical site audits; tracking of brand visibility in AI-generated answers
- **Limits:** under $300 per month; at least 4 user seats

Same topic as Latent Space's: [SEO](#ls-seo)

<a id="ours-site-search"></a>
**Site search** (`site-search`): Which site search service?

- **Buyer:** A 25-person online marketplace for secondhand furniture with about 2 million listings.
- **Need:** replace slow database queries with a dedicated search engine for listing search.
- **Must have:** typo-tolerant search-as-you-type with responses under 50 ms; faceted filtering by price, location and category; synonyms and merchandising rules the business team can edit; hybrid keyword and semantic search; search analytics
- **Limits:** under $1,000 per month; an open source or self-hosted option is preferred

<a id="ours-slow-docker-builds"></a>
**Slow Docker builds in CI** (`slow-docker-builds`): How to speed up Docker image builds in CI?

- **Buyer:** A 15-engineer startup that builds four Docker images on every pull request in GitHub Actions and deploys them to Kubernetes.
- **Need:** bring Docker image builds down from about 25 minutes per pull request, which holds up every merge.
- **Must have:** a layer cache that survives between CI runs instead of starting cold; native ARM and x86 builds without slow emulation; works from the existing CI workflows with the usual docker build commands; fully managed, with nothing for us to host
- **Limits:** under $1,000 a month

<a id="ours-speech-to-text"></a>
**Speech to text** (`speech-to-text`): Which speech-to-text API?

- **Buyer:** A 12-person startup analyzing call-center calls for healthcare clinics, about 500,000 minutes of audio a month.
- **Need:** choose a speech-to-text API for call transcription and analytics.
- **Must have:** high accuracy on noisy phone audio with varied accents; speaker diarization; both real-time streaming and batch transcription; custom vocabulary for medical terms; word-level timestamps
- **Limits:** will sign a HIPAA business associate agreement; under about $0.01 per minute at our volume

Same topic as Latent Space's: [Speech recognition](#ls-speech-recognition)

<a id="ours-startup-accounting"></a>
**Startup accounting** (`startup-accounting`): Which accounting software for startups?

- **Buyer:** A 2-founder Delaware C-corp that just raised a $2M seed round and has 5 employees.
- **Need:** set up proper books that investors and tax preparers will accept.
- **Must have:** automatic bank and card feeds; accrual accounting and clean monthly financial statements; bill pay and invoicing; easy collaboration with an outsourced bookkeeper and CPA; integrations with payroll and payments
- **Limits:** under $200 per month for the software; founders spend no more than an hour a month on it

<a id="ours-team-chat"></a>
**Team chat** (`team-chat`): Which team chat app?

- **Buyer:** A 35-person fully remote nonprofit spread across four time zones that works with many partner organizations.
- **Need:** move the team off email threads and onto one chat app.
- **Must have:** channels and threaded conversations; quick voice and video calls inside the app; guest access for staff at partner organizations; full searchable message history; integrations with calendar and document tools
- **Limits:** nonprofit discount or under $5 per user per month; full data export

Same topic as Latent Space's: [Team chat](#ls-team-chat)

<a id="ours-team-password-manager"></a>
**Team password managers** (`team-password-manager`): Which team password manager?

- **Buyer:** A 25-person accounting firm whose staff currently share client portal logins in a spreadsheet.
- **Need:** roll out a password manager to the whole firm.
- **Must have:** shared vaults with role-based access per client; browser and mobile autofill; SSO with the firm's identity provider; admin audit logs and offboarding controls; passkey support
- **Limits:** zero-knowledge, end-to-end encryption; under $8 per user per month

<a id="ours-team-wiki"></a>
**Team wiki** (`team-wiki`): Which team wiki?

- **Buyer:** A 60-person scale-up whose documentation is scattered across shared drives, chat threads and old wiki pages.
- **Need:** pick one internal wiki to be the single source of truth.
- **Must have:** fast search, including AI answers over company docs; page-level permissions; templates for specs, runbooks and onboarding; page verification or staleness reminders; importers from common document formats
- **Limits:** SSO; under $10 per user per month

Same topic as Latent Space's: [Team knowledge](#ls-team-knowledge)

<a id="ours-text-to-speech"></a>
**Text to speech** (`text-to-speech`): Which text-to-speech API?

- **Buyer:** A 6-person language-learning app company adding spoken dialogues and a live conversation partner.
- **Need:** choose a text-to-speech API for both pre-generated lessons and real-time conversation.
- **Must have:** natural, expressive voices in at least 10 languages; streaming with under 300 ms latency for live conversation; pronunciation control for vocabulary words; custom voices created with the speaker's consent; commercial usage rights for generated audio
- **Limits:** budget around $1,500 per month; API usable from both a mobile app and the backend

Same topic as Latent Space's: [Speech synthesis](#ls-speech-synthesis)

<a id="ours-transactional-email"></a>
**Transactional email** (`transactional-email`): Which transactional email API?

- **Buyer:** A 3-person bootstrapped B2B SaaS with a Node.js backend sending about 200,000 emails a month: password resets, receipts and notifications.
- **Need:** choose a service to send all transactional email through an API.
- **Must have:** strong inbox deliverability, with a dedicated IP option as volume grows; templates that non-engineers can edit; webhooks for bounces, complaints and opens; a well-maintained TypeScript SDK and clear DKIM, SPF and DMARC setup
- **Limits:** under $100 per month at current volume; EU data residency available

Same topic as Latent Space's: [Email](#ls-email)

<a id="ours-typescript-agent-framework"></a>
**TypeScript agent framework** (`typescript-agent-framework`): Which agent framework for a TypeScript team?

- **Buyer:** A 12-engineer product team whose whole stack is TypeScript (Next.js and Node), building customer-facing AI agents.
- **Need:** pick a framework for agents and multi-step AI workflows without adding Python to the stack.
- **Must have:** written in TypeScript, with good type safety; tool calling (including MCP tools) and multi-step workflows, with memory built in or easy to add; easy switching between model providers; works with common tracing and eval tools; deploys to our own serverless and Node infrastructure
- **Limits:** open source

<a id="ours-vector-databases"></a>
**Vector databases** (`vector-databases`): Which vector database?

- **Buyer:** A 20-person search and recommendations team at an e-commerce company with about 100 million product and review embeddings.
- **Need:** choose a vector database for semantic search and recommendations in production.
- **Must have:** hybrid keyword and vector search; fast metadata filtering; p99 query latency under 100 ms; managed service with autoscaling; multi-tenancy for regional storefronts
- **Limits:** under $3,000 per month; no vendor lock-in on the index format if possible

Same topic as Latent Space's: [Vector databases](#ls-ai-vector)

<a id="ours-web-search-api"></a>
**Web search APIs** (`web-search-api`): Which web search API for AI agents?

- **Buyer:** A 4-person startup building a research assistant that answers questions with cited sources.
- **Need:** give the agent a reliable way to search the live web.
- **Must have:** fresh results with full page content, not only snippets; clean, LLM-ready text extraction; domain and date filters; high rate limits with low latency
- **Limits:** under $500 per month for about 200,000 queries; terms that allow caching and storing results

Same topic as Latent Space's: [AI web search](#ls-ai-search)

<a id="ours-workflow-automation"></a>
**Workflow automation** (`workflow-automation`): Which workflow automation tool?

- **Buyer:** The operations lead at a 50-person marketing agency with no in-house developers.
- **Need:** automate client onboarding, reporting and invoicing across the agency's SaaS tools.
- **Must have:** ready-made connectors to 20 or more common SaaS apps; branching logic, loops and scheduled runs; AI steps for summarizing and classifying; clear error handling and run history; shared workflows across the team
- **Limits:** about 30,000 tasks a month for under $300 per month; a self-hosted option is a plus

Same topic as Latent Space's: [Workflow automation](#ls-workflow-automation)

## Close, but counted as separate topics

- [Catching regressions in an AI agent](#ours-agent-regression-testing) and Latent Space's [AI evals](#ls-ai-evals): Very close, but Rhys' llm-evals already pairs with this one.
- [Email API for an early-stage SaaS](#ours-startup-email-api) and Latent Space's [Email](#ls-email): Very close, but Rhys' transactional-email already pairs with this one, and Rhys' also wants a newsletter from the same service.
- [Relational databases](#ours-relational-databases) and Latent Space's [Databases](#ls-databases): Ours picks engine and hosting together; theirs picks the engine only.
- [TypeScript agent framework](#ours-typescript-agent-framework) and Latent Space's [AI agent frameworks](#ls-ai-framework): Same job in another language: Rhys' rules out Python, theirs is a Python app.
- [Search across many tenants](#ours-multi-tenant-search) and Latent Space's [Vector databases](#ls-ai-vector): Both store vectors, but Rhys' turns on 60,000 mostly idle workspaces and full-text search.
- [Browser agents](#ours-browser-automation-agents) and Latent Space's [Browser automation](#ls-ai-browser): Ours wants hosted browsers driven by agents; theirs wants scripted automation and sets hosting aside.
- [Meeting notes](#ours-meeting-notes) and Latent Space's [Meetings](#ls-meetings): Ours picks a notetaker; theirs picks the video call platform and sets the notetaker aside.
- [Protection from malicious packages](#ours-dependency-malware-protection) and Latent Space's [Code security](#ls-code-security): Ours blocks malicious packages before install; theirs scans repositories for flaws and secrets.
- [Startup accounting](#ours-startup-accounting) and Latent Space's [Accounting services](#ls-accounting-services): Ours picks software; theirs picks an accounting firm.
- [Faster GitHub Actions](#ours-faster-github-actions) and Latent Space's [CI/CD](#ls-cicd): Ours keeps GitHub Actions and speeds it up; theirs chooses the CI service.
