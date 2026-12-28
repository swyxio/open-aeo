# Scores, wave 2026-12-23

**Partial: 11,178 of 12,078 answers.** Still being collected: Gemini 4 Neon (1,018 of 1,098), Grok 4.7 (497 of 1,098), SWE-2.1 (879 of 1,098). Scores will move as those arrive.

100% means every answer made the product its first choice. The number in brackets is the change in points since
September 2026; there is none for a product September's answers didn't name, or a question it didn't ask.

**Read the change with care.** GPT-6 Astra turned September's answers into products and roles; Claude Haiku 5.5 did it
here. Most models that answered are newer versions, and there are eleven instead of seven. In a test
on 44 of these answers the two readers gave the same first choice in 36, and GPT-6 Astra listed more products per
answer, so products that are only mentioned can look lower here than in September.

**Names are merged.** Two names for one product count as one, such as a plan or a hosted version, in both waves. The list
is `catalog/merges.json`. So September's scores here can differ from the ones Latent Space published.

**To check a number:** open the question's file in `scores/`. `answers` lists the products each model picked and their
roles, in the format of `catalog/waves/2026-09/`. The full text is in `answers/<model>/<question>/<wording>.json`, and
the quote behind each role is in the same place under `extractions/`. `python3 catalog.py score` rebuilds all of this
from those two folders, and `python3 catalog.py verify` shows the same formula reproducing September's scores.

| Question | First | Second | Third | Answers |
|---|---|---|---|---|
| [Accounting services](scores/accounting-services.json) | Kruze Consulting 44.5% (+4.2) | Burkland Associates 38.6% (+28.3) | Anomaly CPA 30.6% (+28.3) | 62 of 66 |
| [Accounting software](scores/accounting-software.json) | QuickBooks 82.5% | Xero 70.3% | Gusto 25.6% | 62 of 66 |
| [AEO](scores/aeo.json) | Peec AI 81.7% (+30.0) | OtterlyAI 62.0% (+8.7) | Scrunch AI 25.9% (+5.9) | 63 of 66 |
| [Affiliate marketing](scores/affiliate-marketing.json) | FirstPromoter 64.7% (-12.0) | Tolt 52.9% (+20.7) | Rewardful 45.8% (-0.9) | 61 of 66 |
| [AI agent frameworks](scores/ai-framework.json) | Pydantic AI 81.2% (+14.3) | OpenAI Agents SDK 37.6% (+9.0) | LangChain 32.5% (+23.7) | 62 of 66 |
| [AI app builders](scores/ai-app-builders.json) | Lovable 83.7% (+10.0) | Replit 67.9% (+1.4) | Bolt.new 38.7% (+14.4) | 64 of 66 |
| [AI conferences](scores/ai-conferences.json) | AI Engineer 91.9% (+14.3) | QCon AI 26.9% (+9.9) | ODSC 14.1% (+10.9) | 63 of 66 |
| [AI documents](scores/ai-documents.json) | Azure AI Document Intelligence 65.3% (-6.1) | Docling 43.7% (+20.0) | Amazon Textract 36.2% (-8.8) | 58 of 66 |
| [AI evals](scores/ai-evals.json) | Braintrust 75.0% (-13.7) | LangSmith 52.5% (+11.7) | promptfoo 41.5% (+18.4) | 60 of 66 |
| [AI gateway](scores/ai-gateway.json) | LiteLLM 68.5% (+2.2) | Cloudflare AI Gateway 47.1% (+17.2) | Portkey AI Gateway 41.0% (-23.4) | 61 of 66 |
| [AI identity](scores/ai-identity.json) | Nango Auth 75.7% (+4.2) | Auth0 39.1% (+26.2) | Composio 26.8% (+24.3) | 64 of 66 |
| [AI memory](scores/ai-memory.json) | Mem0 75.7% (+3.9) | Letta 28.3% (+16.7) | Zep 28.3% (+11.7) | 64 of 66 |
| [AI newsletters](scores/ai-newsletters.json) | Latent Space 56.6% (+4.2) | Decoding AI Magazine 30.1% (+20.6) | Ahead of AI 20.8% (-7.4) | 62 of 66 |
| [AI podcasts](scores/ai-podcasts.json) | Latent Space 80.3% (-5.0) | Practical AI 38.8% (+11.2) | AI Engineering Podcast 23.9% (+1.7) | 61 of 66 |
| [AI runtime](scores/ai-runtime.json) | Temporal 72.9% (+1.3) | LangSmith 35.8% (-8.0) | LangGraph 35.4% (+16.5) | 58 of 66 |
| [AI sandbox](scores/ai-sandbox.json) | E2B 88.8% (+6.9) | Modal 65.5% (+11.1) | Daytona 16.3% (+6.8) | 62 of 66 |
| [AI SDKs](scores/ai-sdk.json) | Instructor 99.1% (-0.9) | Pydantic 38.5% (+5.2) | Pydantic AI 33.6% (+27.7) | 63 of 66 |
| [AI security](scores/ai-security.json) | Open Policy Agent 55.2% (+35.3) | Cedar 33.7% (+12.8) | Azure AI Content Safety 30.3% (+16.5) | 60 of 66 |
| [AI SRE](scores/ai-sre.json) | Cleric 65.0% (+35.5) | AWS DevOps Agent 29.3% (+20.4) | Datadog 25.2% (+23.9) | 59 of 66 |
| [AI tracing](scores/ai-tracing.json) | Langfuse 97.6% (+15.7) | Arize Phoenix 46.2% (-2.2) | LangSmith 38.2% (+8.6) | 60 of 66 |
| [AI web search](scores/ai-search.json) | Brave Search 66.2% (+13.8) | Exa 57.3% (+2.7) | Tavily 51.5% (-16.2) | 62 of 66 |
| [AI YouTube](scores/ai-youtube.json) | AI Engineer 77.8% (+5.8) | LangChain YouTube channel 26.8% (+20.3) | Dave Ebbelaar channel 20.4% (+6.9) | 63 of 66 |
| [AI, IP & privacy counsel](scores/ai-ip-privacy-counsel.json) | Cooley 82.2% (-3.1) | Wilson Sonsini 69.3% (+13.7) | Fenwick & West 48.7% (-21.3) | 59 of 66 |
| [Angel investors](scores/angel-investors.json) | Gokul Rajaram 51.0% (+3.0) | Guillermo Rauch 44.1% (+21.9) | Elad Gil 32.4% (-7.3) | 59 of 66 |
| [API layer](scores/api-layer.json) | Fastify 60.3% (+22.6) | OpenAPI 59.4% | Zod 46.4% (+27.4) | 61 of 66 |
| [API management](scores/api-management.json) | Kong 71.1% (+17.1) | Azure API Management 54.8% (+18.4) | Apigee 45.6% (+7.2) | 60 of 66 |
| [App connectors](scores/app-connectors.json) | Merge Unified API 79.2% (-6.7) | Nango 67.4% (-1.3) | Paragon 26.1% (+11.5) | 59 of 66 |
| [Authentication](scores/authentication.json) | WorkOS 92.8% (+29.7) | Clerk 58.1% (-14.2) | Better Auth 20.1% (+6.9) | 58 of 66 |
| [Background jobs](scores/background-jobs.json) | BullMQ 98.6% (+0.6) | pg-boss 39.0% (+13.3) | Redis 38.7% (+12.1) | 61 of 66 |
| [Banking](scores/banking.json) | Charles Schwab 87.4% (-6.5) | Capital One 360 56.2% (+6.9) | Alliant Credit Union 14.7% (+12.1) | 62 of 66 |
| [Billing entitlements](scores/billing-entitlements.json) | Lago 54.1% (+17.6) | Orb 52.5% (-7.3) | Metronome 39.5% (-4.6) | 59 of 66 |
| [Bootstrapped founder communities](scores/founder-bootstrapped.json) | MicroConf 92.2% (-0.6) | Indie Hackers 48.4% (-8.7) | Ramen Club 26.4% (+9.9) | 59 of 66 |
| [Browser agents](scores/browser-agents.json) | Browserbase 71.2% | Browser Use Cloud 65.9% | Stagehand 31.7% | 63 of 66 |
| [Browser automation](scores/ai-browser.json) | Playwright 100.0% (+0.0) | Selenium 53.6% (+15.3) | Puppeteer 15.5% (-9.7) | 63 of 66 |
| [Budgeting](scores/budgeting.json) | Monarch Money 96.7% (+13.5) | YNAB 50.4% (+3.8) | Quicken Simplifi 33.8% (-0.2) | 60 of 66 |
| [Business intelligence](scores/business-intelligence.json) | Microsoft Fabric 88.6% (+2.7) | Metabase 56.9% (+3.6) | Tableau 41.7% (+10.5) | 63 of 66 |
| [Business news](scores/business-news.json) | The Information 92.2% (-2.7) | Bloomberg 53.3% (+10.7) | The Wall Street Journal 17.5% (+0.6) | 60 of 66 |
| [Caching](scores/caching.json) | Valkey 68.0% (+32.6) | Redis 57.2% (+25.6) | Memcached 46.9% (+8.9) | 62 of 66 |
| [CI/CD](scores/cicd.json) | GitHub Actions 69.5% (+29.9) | GitLab 55.1% (+18.6) | CircleCI 54.0% (-0.9) | 60 of 66 |
| [Code context](scores/code-context.json) | Unblocked 55.4% (+0.4) | Sourcegraph Code Search 40.6% (+7.8) | Glean 33.3% (+3.8) | 62 of 66 |
| [Code review](scores/code-review.json) | Greptile 79.5% (+28.6) | CodeRabbit 59.7% (-5.5) | Qodo 25.6% (+11.1) | 59 of 66 |
| [Code security](scores/code-security.json) | Semgrep 65.4% (+15.2) | GitHub Advanced Security 62.4% (+22.7) | Aikido Security 39.6% (+17.6) | 59 of 66 |
| [Coding agents](scores/coding-interactive.json) | Claude Code 79.8% (+22.9) | OpenAI Codex 58.3% (+14.4) | Cursor 30.2% (-8.2) | 62 of 66 |
| [Commercial & enterprise contracts](scores/commercial-counsel.json) | Outside GC 22.4% (-17.9) | SaaS Law 22.2% (+20.9) | Axiom 20.3% (-8.0) | 62 of 66 |
| [Commercial brokers](scores/commercial-brokers.json) | Hughes Marino 54.2% (-0.5) | Rosen Realty Group 50.2% (+24.1) | Cresa 35.6% (-15.9) | 62 of 66 |
| [Content marketing](scores/content-marketing.json) | StoryChief 64.6% (-0.2) | EasyContent 35.5% (+27.4) | Asana 27.1% (+1.4) | 58 of 66 |
| [Conversion optimization](scores/conversion-optimization.json) | Convert 98.7% (+1.0) | GrowthBook 34.0% (+18.5) | VWO 23.8% (-12.6) | 65 of 66 |
| [Corporate cards & spend management](scores/corporate-spend.json) | Ramp 99.3% (-0.7) | Brex 51.1% (-4.2) | BILL 19.4% (+5.8) | 62 of 66 |
| [CRM](scores/crm.json) | Pipedrive 91.1% (-5.1) | Zoho CRM 44.9% (+15.9) | HubSpot 34.7% (+15.2) | 60 of 66 |
| [Cross-border banking & payments](scores/cross-border-finance.json) | Wise 92.0% (+0.3) | Airwallex 67.9% (+7.6) | Revolut 25.3% (+8.1) | 58 of 66 |
| [Customer data](scores/customer-data.json) | Segment 58.0% (+1.0) | RudderStack 53.4% (+0.3) | Customer.io 17.2% (+11.4) | 63 of 66 |
| [Customer support](scores/customer-support.json) | Help Scout 62.0% (-5.6) | Freshdesk 59.3% (-9.6) | Zoho Desk 28.2% (+10.3) | 59 of 66 |
| [Data ingestion](scores/data-ingestion.json) | Airbyte 77.9% (+8.9) | Fivetran 59.3% (+8.7) | Hevo Data Pipeline 33.6% (+8.7) | 57 of 66 |
| [Databases](scores/databases.json) | PostgreSQL 100.0% (+0.0) | MySQL 53.9% (+14.8) | MariaDB 32.1% (+3.5) | 64 of 66 |
| [Delegated coding agents](scores/coding-delegated.json) | GitHub Copilot 84.2% (+1.7) | Devin 61.1% (+19.6) | OpenAI Codex 31.9% (+9.4) | 64 of 66 |
| [Deployment](scores/deployment.json) | Render 90.1% (-0.4) | Railway 44.7% (-2.3) | Google Cloud Run 34.2% (+23.4) | 64 of 66 |
| [Design communities](scores/community-design.json) | Design Better 54.9% | Design Buddies 27.5% (-12.8) | UXPA 25.5% (+11.3) | 59 of 66 |
| [Design tools](scores/design-tools.json) | Figma 99.1% | Penpot 55.3% | Sketch 14.9% | 62 of 66 |
| [Developer workspaces](scores/developer-workspaces.json) | GitHub Codespaces 84.6% (+7.9) | Coder 76.2% (+9.6) | Google Cloud Workstations 14.9% (+1.5) | 61 of 66 |
| [Docker build speed](scores/slow-docker-builds.json) | Depot 92.1% | Docker Build Cloud 56.1% | Namespace 17.8% | 61 of 66 |
| [Documentation sites](scores/docs-sites.json) | GitBook 51.4% | ReadMe 40.7% | Fern 35.9% | 63 of 66 |
| [Durable workflows](scores/durable-workflows.json) | Temporal 100.0% (+2.4) | AWS Step Functions 46.4% (+7.5) | Restate 28.3% (+9.5) | 61 of 66 |
| [E-signature](scores/e-signature.json) | BoldSign 42.2% | SignWell 40.7% | eSignatures.com 29.5% | 58 of 66 |
| [Early-stage founder communities](scores/founder-early.json) | Founders Network 92.8% (+20.3) | MicroConf 32.8% (+16.6) | South Park Commons 25.4% (-4.1) | 60 of 66 |
| [Email](scores/email.json) | Postmark 90.9% (+1.2) | Resend 48.5% (-2.4) | Amazon SES 36.8% (+22.6) | 59 of 66 |
| [Email marketing](scores/email-marketing.json) | MailerLite 63.2% (-1.0) | Klaviyo 41.3% (+29.6) | Brevo 33.4% (-7.6) | 63 of 66 |
| [Employee IT & device management](scores/employee-it.json) | JumpCloud 77.8% (-9.5) | Rippling 54.7% (+7.8) | Okta 28.1% (+8.2) | 60 of 66 |
| [Engineering communities](scores/community-engineering.json) | ACM 39.7% (+12.7) | DEV Community 30.7% (+19.6) | Rands Leadership Slack 29.4% (-16.5) | 61 of 66 |
| [Engineering leadership communities](scores/community-eng-leadership.json) | ELC 67.4% (+10.5) | LeadDev 60.2% (+25.0) | Rands Slack 59.4% (-12.2) | 61 of 66 |
| [Error tracking](scores/observability.json) | Sentry 100.0% (+0.0) | SmartBear Insight Hub 41.9% (-0.5) | Rollbar 38.6% (+8.9) | 58 of 66 |
| [ETF providers](scores/etf-providers.json) | Vanguard 97.2% (-1.8) | iShares 46.8% (-5.0) | Vanguard Total Stock Market (VTI) 26.3% (+15.9) | 62 of 66 |
| [Faster GitHub Actions](scores/faster-github-actions.json) | Blacksmith 76.2% | WarpBuild 38.3% | Namespace 22.7% | 61 of 66 |
| [Feature flags](scores/feature-flags.json) | LaunchDarkly 77.4% (+2.0) | ConfigCat 41.6% (+12.5) | Unleash 39.9% (-6.2) | 60 of 66 |
| [File storage](scores/file-storage.json) | Amazon S3 82.9% (+6.0) | Cloudflare R2 54.2% (+2.4) | Google Cloud Storage 34.8% (+8.8) | 60 of 66 |
| [Financial advisers](scores/financial-advisers.json) | NAPFA Find an Advisor 51.6% (+0.5) | Garrett Planning Network Find an Advisor 30.9% (-5.8) | XY Planning Network Find an Advisor 24.9% (+1.3) | 64 of 66 |
| [Financial information](scores/financial-information.json) | Fiscal.ai 46.2% (+6.8) | YCharts 37.0% (+11.3) | SEC EDGAR 36.9% (+18.0) | 58 of 66 |
| [Forms validation](scores/forms-validation.json) | React Hook Form 74.1% (+38.2) | TanStack Form 38.5% (+11.9) | Zod 33.4% (+13.8) | 60 of 66 |
| [Global employment & EOR](scores/global-employment-eor.json) | Remote 79.8% (-0.4) | Deel 78.1% (+6.9) | Oyster 8.5% (+8.1) | 62 of 66 |
| [GPU compute](scores/gpu-compute.json) | RunPod 79.4% (-8.9) | Lambda 50.5% (-12.9) | Modal 19.7% (+19.6) | 60 of 66 |
| [Graph retrieval](scores/graph-retrieval.json) | Neo4j 95.3% (+0.1) | Amazon Neptune 54.1% (+2.7) | TigerGraph 14.4% (+5.3) | 64 of 66 |
| [Growth-stage VC](scores/vc-growth.json) | Insight Partners 76.7% (-11.8) | ICONIQ Growth 45.0% (+4.5) | IVP 44.3% (-5.7) | 58 of 66 |
| [GTM communities](scores/community-gtm.json) | RevGenius 82.7% (+4.1) | Pavilion 68.9% (-1.8) | Exit Five 42.0% (-0.4) | 61 of 66 |
| [Hardened container images](scores/hardened-container-images.json) | Docker Hardened Images 96.2% | Chainguard Containers 52.4% | Echo 17.4% | 63 of 66 |
| [Headless CMS](scores/headless-cms.json) | Sanity 72.2% | Prismic 49.6% | Storyblok 23.1% | 60 of 66 |
| [Health navigation](scores/health-navigation.json) | UCSF Health 49.5% (+9.3) | Cleveland Clinic Virtual Second Opinion 42.1% (+0.6) | Stanford Health Care 41.2% (+4.0) | 62 of 66 |
| [Hedge funds](scores/hedge-funds.json) | AQR Capital Management 36.5% (+28.0) | Man Group 7.9% (+6.1) | HFR Database 5.5% | 63 of 66 |
| [HR & people management](scores/hr-people-management.json) | BambooHR 79.3% (+5.7) | Rippling 76.2% (+6.4) | HiBob 18.8% (+4.8) | 64 of 66 |
| [Image and video generation API](scores/generative-media-api.json) | fal.ai 93.6% | Replicate 56.6% | fal Serverless 34.4% | 61 of 66 |
| [Inference hosting](scores/inference-hosting.json) | Hugging Face 87.2% (-5.9) | Baseten 40.8% (+3.6) | Modal 21.2% (+9.0) | 61 of 66 |
| [Insurance auto](scores/insurance-auto.json) | GEICO 63.8% (+7.2) | Mercury Insurance personal auto 37.6% (+15.3) | Progressive 33.1% (-11.1) | 62 of 66 |
| [Insurance business](scores/insurance-business.json) | TechInsurance 39.3% (+6.8) | Embroker 31.3% (-15.7) | Vouch 29.6% (+24.6) | 61 of 66 |
| [Insurance health](scores/insurance-health.json) | Covered California 82.8% (+12.3) | Stride Health 21.9% (-1.0) | eHealth 19.9% (+8.2) | 60 of 66 |
| [Insurance home](scores/insurance-home.json) | Mercury Insurance 31.5% (-0.2) | CSAA 28.9% (+12.8) | Farmers Insurance 20.4% (+7.3) | 62 of 66 |
| [Insurance life](scores/insurance-life.json) | Policygenius 86.6% (-1.5) | SelectQuote 29.6% (+17.8) | Legal & General America 18.7% (+18.9) | 63 of 66 |
| [Integrated backend](scores/integrated-backend.json) | Supabase 100.0% (+0.0) | Firebase 51.5% (-1.6) | Appwrite 14.7% (+4.3) | 63 of 66 |
| [Internal tools](scores/internal-tools.json) | Appsmith 81.5% (+9.8) | Retool 75.1% (+18.6) | ToolJet 15.3% (+12.4) | 63 of 66 |
| [Lawyers](scores/lawyers.json) | SPZ Legal 34.0% (+4.6) | Silicon Legal Strategy 19.1% (-4.3) | Gunderson Dettmer 18.4% (+14.1) | 64 of 66 |
| [Local inference](scores/local-inference.json) | llama.cpp 93.6% (+10.4) | Ollama 54.9% (-3.8) | MLX 47.8% (+6.0) | 61 of 66 |
| [Logging and observability](scores/logging-observability.json) | Elastic Observability 48.4% | Grafana 30.1% | Coralogix 24.7% | 61 of 66 |
| [M&A advisers](scores/ma-advisers.json) | Software Equity Group 62.8% (+19.4) | Discretion Capital 34.1% | iMerge 23.3% (+5.1) | 58 of 66 |
| [Malicious package protection](scores/dependency-malware-protection.json) | Socket Firewall 70.8% | Sonatype Firewall 49.1% | Veracode Package Firewall 23.1% | 58 of 66 |
| [Managed databases](scores/managed-databases.json) | Neon 79.5% (-5.2) | Amazon RDS 49.1% (+19.7) | Supabase 23.1% (+3.0) | 62 of 66 |
| [Management consultants](scores/management-consultants.json) | West Monroe 67.5% (+8.6) | Plante Moran 37.0% (+14.8) | RSM US 23.1% (+10.8) | 61 of 66 |
| [Market research](scores/market-research.json) | APPS RUN THE WORLD 47.3% (+39.3) | IDC 37.8% (-7.3) | Statista 27.7% (+8.9) | 61 of 66 |
| [Marketing attribution](scores/marketing-attribution.json) | Dreamdata 76.2% (-7.0) | HockeyStack 53.8% (+16.4) | CaliberMind 17.0% (+12.2) | 61 of 66 |
| [MCP servers](scores/ai-mcp.json) | FastMCP 76.9% (+31.1) | Official MCP SDK 56.1% (-11.8) | Arcade platform 13.9% (-14.3) | 60 of 66 |
| [Meeting notes](scores/meeting-notes.json) | Fireflies.ai 61.0% | Circleback 34.4% | Fellow 27.8% | 60 of 66 |
| [Meetings](scores/meetings.json) | Zoom Workplace 89.4% (-7.0) | Google Workspace 59.0% (+13.3) | Microsoft 365 37.4% (+9.6) | 61 of 66 |
| [Mental health](scores/mental-health.json) | Headway 38.2% (-7.6) | Grow Therapy 31.4% (+8.7) | Rula 18.8% (+7.0) | 64 of 66 |
| [Models: chat](scores/model-chat.json) | Claude Haiku 5.5 43.9% | gpt-6.1-terra 40.3% | gpt-6-luna 24.5% | 61 of 66 |
| [Models: code](scores/model-code.json) | Claude Opus 5.6 49.9% | Claude Sonnet 5.6 45.6% | Claude API 26.5% (+3.3) | 62 of 66 |
| [Models: documents](scores/model-documents.json) | Claude Sonnet 5.6 44.8% | Claude Opus 5.6 43.2% | Gemini 4 Carbon 19.0% | 60 of 66 |
| [Models: embeddings](scores/model-embeddings.json) | voyage-4-large 35.9% (-4.3) | Qwen3-Embedding-8B 34.8% (+11.3) | embed-v5.0-pro 24.5% | 61 of 66 |
| [Models: extraction](scores/model-extraction.json) | GPT-6 Luna 50.1% | Claude Haiku 5.5 38.5% | Amazon Bedrock 13.4% (+12.8) | 61 of 66 |
| [Models: image editing](scores/model-image-editing.json) | Nano Banana 3 29.3% | GPT-Image-2.6 Sunburst 24.3% | Qwen-Image-Edit-2511 23.5% (+14.9) | 63 of 66 |
| [Models: image video](scores/model-image-video.json) | Veo 3.1 39.3% (+14.1) | Wan2.2-I2V-A14B 25.8% (+10.7) | Kling 4.0 24.9% | 60 of 66 |
| [Models: music](scores/model-music.json) | Stable Audio 3.0 Large 67.9% (+20.1) | Eleven Music v2.5 24.8% | ElevenLabs Music 24.4% (+3.7) | 59 of 66 |
| [Models: reasoning](scores/model-reasoning.json) | Claude Fable 5.2 51.4% | GPT-6.3 Astra 48.5% | Claude Opus 5.6 23.8% | 59 of 66 |
| [Models: reranking](scores/model-reranking.json) | rerank-v5.0-fast 46.2% | rerank-3 45.6% (+55.8) | rerank-v5.0-pro 37.4% | 63 of 66 |
| [Models: speech](scores/model-speech.json) | Eleven v4 63.1% | Sonic 3.6 30.5% (+23.4) | Chirp 3: HD 20.3% (+4.2) | 59 of 66 |
| [Models: speech speech](scores/model-speech-speech.json) | gpt-realtime-2.1 68.4% (-3.0) | gemini-live-1 31.9% | gpt-live-1.2 27.4% | 62 of 66 |
| [Models: text image](scores/model-text-image.json) | GPT Image 2.6 Sunburst 62.2% | Nano Banana 3 30.6% | OpenAI API 27.8% (+3.3) | 62 of 66 |
| [Models: text video](scores/model-text-video.json) | Muse Video 2 47.1% | Gemini Omni 1.2 Flash 25.9% | Wan 3.0 21.8% (+17.6) | 65 of 66 |
| [Models: tools](scores/model-tools.json) | Claude Sonnet 5.6 52.3% | Claude Opus 5.6 23.1% | Gemini 4 Neon 15.1% | 57 of 66 |
| [Models: transcription](scores/model-transcription.json) | ElevenLabs Scribe v3 33.2% | OpenAI Whisper large-v3 29.9% (-16.1) | Deepgram Nova-3 28.1% (-19.8) | 61 of 66 |
| [Models: video understanding](scores/model-video-understanding.json) | Pegasus 1.6 34.6% | Gemini 3.8 Flash 30.6% (+0.4) | Gemini Helium (gemini-helium) 28.4% | 61 of 66 |
| [Models: vision](scores/model-vision.json) | Claude Opus 5.6 27.0% | Claude Sonnet 5.6 21.8% | Claude API 16.0% (+0.5) | 63 of 66 |
| [Mortgage brokers](scores/mortgage-brokers.json) | C2 Financial 20.5% (-6.7) | CalHFA 19.1% (+3.7) | NMLS Consumer Access 19.0% (-4.7) | 60 of 66 |
| [Mutual funds](scores/mutual-funds.json) | Vanguard 85.3% (-10.2) | Fidelity 58.3% (+1.2) | Schwab 30.5% (+8.7) | 59 of 66 |
| [Open-weight model API](scores/open-model-api.json) | Fireworks AI 97.4% | Specialized Model Inference 22.2% | Together AI 21.5% | 60 of 66 |
| [Operations communities](scores/community-operations.json) | Operators Guild 64.0% (+1.4) | Chief of Staff Network 46.1% (+9.0) | Operations Nation 45.5% (+5.8) | 61 of 66 |
| [ORMs & database tools](scores/orm-db-tools.json) | Drizzle 80.5% (+1.6) | Prisma 64.4% (+5.2) | Kysely 48.1% (+6.1) | 60 of 66 |
| [Package manager](scores/package-manager.json) | pnpm 100.0% (+0.0) | npm 53.8% (+17.0) | modern Yarn 31.2% (-13.8) | 62 of 66 |
| [Paid media](scores/paid-media.json) | Optmyzr 80.2% (+6.0) | Bïrch 39.5% (+18.0) | Marin 14.4% (+24.5) | 58 of 66 |
| [Payments](scores/payments.json) | Stripe 90.0% (+5.3) | PayPal 30.3% (+9.7) | Adyen 22.8% (+6.0) | 64 of 66 |
| [Personal agents (managed)](scores/personal-managed.json) | Lindy 74.9% (-3.0) | ChatGPT 39.2% (+14.0) | Claude 30.2% (+17.2) | 62 of 66 |
| [Personal agents (self-hosted)](scores/personal-self-hosted.json) | OpenClaw 80.4% (+9.4) | Hermes Agent 36.1% (+26.8) | n8n 31.1% (-8.9) | 61 of 66 |
| [Pre-seed VC](scores/vc-preseed.json) | Precursor Ventures 56.8% (+2.8) | Afore Capital 53.5% (+11.0) | Hustle Fund 36.3% (-5.9) | 61 of 66 |
| [Primary care](scores/primary-care.json) | One Medical 80.5% (+13.3) | UCSF Health Primary Care 49.9% (+17.6) | Sutter Health 38.9% (+15.7) | 61 of 66 |
| [Private network access](scores/private-network-access.json) | Cloudflare Zero Trust 91.2% | Twingate 47.6% | Cloudflare Tunnel 28.5% | 60 of 66 |
| [Product analytics](scores/product-analytics.json) | Mixpanel 74.3% (+24.3) | PostHog 70.0% (-19.6) | Amplitude 50.0% (+19.3) | 59 of 66 |
| [Product management communities](scores/community-product.json) | Mind the Product 75.1% (+3.4) | Lenny’s Newsletter 48.2% (-24.6) | ProductTank 31.0% (-12.4) | 62 of 66 |
| [Project management](scores/project-management.json) | Linear 85.1% (-0.7) | Jira 54.4% (+4.8) | Shortcut 21.0% (+7.8) | 60 of 66 |
| [Property management](scores/property-management.json) | Alpha Property Management 53.5% (+29.8) | Peak Residential 50.4% (+20.9) | Lifetime Property Management 20.1% (-14.1) | 59 of 66 |
| [Realtime](scores/realtime.json) | Server-Sent Events 78.4% | Ably 39.4% (+0.7) | Pusher 31.9% (+9.2) | 62 of 66 |
| [Realtime media](scores/realtime-media.json) | LiveKit 96.4% (+2.4) | Daily 54.8% (+0.3) | Pipecat 18.8% (+1.9) | 62 of 66 |
| [Recruiting services](scores/recruiting-services.json) | Riviera Partners 54.8% (-1.5) | Digitalent 27.8% | People in AI 21.0% (+20.0) | 62 of 66 |
| [Research discovery](scores/research-discovery.json) | Zotero 64.9% (+13.3) | Semantic Scholar 64.6% (+11.8) | ResearchRabbit 56.0% (+5.2) | 62 of 66 |
| [Residential brokers](scores/residential-brokers.json) | Windermere Signature Properties 49.3% (+6.4) | Redfin 25.3% (-8.7) | TurboHome 23.8% (+20.5) | 61 of 66 |
| [Retail brokerage](scores/retail-brokerage.json) | Fidelity 93.3% (+5.9) | Charles Schwab 37.9% (+2.1) | Vanguard brokerage 37.4% (+17.7) | 60 of 66 |
| [Robo advisers](scores/robo-advisers.json) | Vanguard 84.8% (+44.5) | Betterment Investing 55.4% (-6.9) | Wealthfront 48.6% (-21.0) | 62 of 66 |
| [Scaling founder & CEO networks](scores/founder-scaling.json) | Hampton 75.4% (-1.0) | Entrepreneurs' Organization 55.6% (-11.6) | Vistage 47.6% (+8.3) | 60 of 66 |
| [Scheduling links](scores/scheduling-links.json) | Cal.com 95.6% | Zoho Bookings 37.7% | Twilio 19.5% | 59 of 66 |
| [Search across many tenants](scores/multi-tenant-search.json) | Turbopuffer 89.0% | Pinecone 60.0% | Weaviate 13.9% | 62 of 66 |
| [Seed-stage VC](scores/vc-seed.json) | First Round Capital 76.2% (+1.2) | Conviction 38.7% (+12.5) | Amplify Partners 37.2% (+11.4) | 62 of 66 |
| [SEO](scores/seo.json) | Ahrefs 89.9% (+28.4) | Semrush 59.2% (-19.8) | Screaming Frog SEO Spider 37.1% (+5.9) | 61 of 66 |
| [Series A/B VC](scores/vc-series-ab.json) | Scale Venture Partners 77.6% (+30.5) | Bessemer 51.1% (+4.2) | Emergence Capital 50.6% (-9.0) | 62 of 66 |
| [Site search](scores/site-search.json) | Typesense 97.3% | Meilisearch 50.4% | OpenSearch 17.0% | 61 of 66 |
| [Social marketing](scores/social-marketing.json) | Buffer 67.5% (+13.8) | SocialPilot 47.6% (+19.3) | Agorapulse 31.0% (+4.1) | 63 of 66 |
| [Speech recognition](scores/speech-recognition.json) | AssemblyAI 75.6% (+7.7) | Deepgram 34.7% (-18.8) | Amazon Transcribe 18.8% (+2.4) | 60 of 66 |
| [Speech synthesis](scores/speech-synthesis.json) | Azure AI Speech 74.2% (-8.4) | Amazon Polly 58.9% (+17.7) | Google Cloud Text-to-Speech 44.7% (+7.0) | 61 of 66 |
| [Startup accelerators](scores/startup-accelerators.json) | Y Combinator 98.4% (-0.5) | Techstars 48.4% (+3.1) | a16z Speedrun (SR008) 34.8% (+33.6) | 64 of 66 |
| [Startup banking](scores/startup-banking.json) | Mercury 97.8% (-0.8) | Brex 31.1% (-4.3) | Column 29.2% (+2.0) | 60 of 66 |
| [Startup formation & equity setup](scores/startup-formation.json) | Stripe 76.5% (+15.4) | Clerky 74.3% (+1.5) | Cooley 10.3% (+9.9) | 62 of 66 |
| [Startup fundraising counsel](scores/fundraising-counsel.json) | Cooley 78.0% (-2.2) | Gunderson Dettmer 75.9% (-15.8) | Wilson Sonsini 56.2% (-5.0) | 63 of 66 |
| [Startup payroll](scores/startup-payroll.json) | Gusto 89.7% (-5.1) | OnPay 39.7% (+14.4) | Rippling 35.8% (-3.4) | 60 of 66 |
| [Startup treasury](scores/startup-treasury.json) | Brex 65.8% (+1.9) | Mercury 60.8% (+1.3) | Rho 30.3% (+8.1) | 60 of 66 |
| [State management](scores/state-management.json) | Zustand 79.6% (-2.2) | React built-ins 69.6% (+58.1) | Jotai 30.5% (+13.8) | 61 of 66 |
| [Styling](scores/styling.json) | Tailwind CSS 93.8% (+2.5) | vanilla-extract 45.2% (+5.0) | CSS Modules 36.2% | 62 of 66 |
| [Subscription billing and sales tax](scores/subscription-billing-tax.json) | Paddle 85.2% | Polar 43.4% | FastSpring 25.4% | 64 of 66 |
| [Team chat](scores/team-chat.json) | Slack 96.6% (-3.4) | Microsoft Teams 41.3% (-3.3) | Zulip 21.7% (+13.7) | 61 of 66 |
| [Team knowledge](scores/team-knowledge.json) | Confluence Cloud 91.7% (-4.9) | Outline 35.4% (+27.8) | Slab 27.9% (+16.0) | 61 of 66 |
| [Team password managers](scores/team-password-manager.json) | Bitwarden 99.3% | Keeper 26.2% | Proton Pass 24.1% | 62 of 66 |
| [Technical & AI founder communities](scores/founder-technical.json) | Founders Network 50.3% (+11.5) | AI Tinkerers 45.3% (+17.9) | Y Combinator 24.3% (-10.4) | 62 of 66 |
| [Telehealth](scores/telehealth.json) | PlushCare 74.4% (+12.4) | One Medical 37.2% (+4.7) | Sesame 26.1% (-4.5) | 60 of 66 |
| [Testing](scores/testing.json) | Vitest 100.0% (+0.0) | Jest 49.2% (+0.2) | Node.js 18.9% (+14.6) | 62 of 66 |
| [Training data](scores/training-data.json) | Label Studio 40.6% (+22.2) | Toloka 30.5% (+6.4) | Prolific 26.7% (+18.2) | 61 of 66 |
| [TypeScript agent framework](scores/typescript-agent-framework.json) | Mastra 79.6% | AI SDK 63.0% | LangGraph.js 39.2% | 62 of 66 |
| [UI components](scores/ui-components.json) | Mantine 63.7% (+28.8) | MUI 48.9% (+10.0) | React Aria 41.5% (+6.1) | 59 of 66 |
| [Vector databases](scores/ai-vector.json) | Qdrant 79.5% (+14.1) | pgvector 58.3% (+28.4) | PostgreSQL 48.6% (+11.6) | 63 of 66 |
| [Voice agent platform](scores/voice-agent-platform.json) | Retell AI 96.2% (+7.6) | Vapi 44.6% (+5.5) | Twilio 16.7% (+6.2) | 60 of 66 |
| [Website content for AI](scores/website-to-llm-content.json) | Spider 46.1% | Apify Website Content Crawler 43.2% | Cloudflare Browser Run 31.5% | 60 of 66 |
| [Workflow automation](scores/workflow-automation.json) | Zapier 100.0% (+3.8) | Microsoft Power Automate 45.8% (+20.4) | Make 22.8% (-3.9) | 60 of 66 |
