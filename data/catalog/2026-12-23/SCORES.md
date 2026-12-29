# Scores, wave 2026-12-23

**Partial: 11,373 of 12,078 answers.** Still being collected: Grok 4.7 (497 of 1,098), SWE-2.1 (994 of 1,098). Scores will move as those arrive.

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
| [Accounting software](scores/accounting-software.json) | QuickBooks 82.7% | Xero 70.0% | Gusto 25.2% | 63 of 66 |
| [AEO](scores/aeo.json) | Peec AI 81.2% (+29.5) | OtterlyAI 61.8% (+8.6) | Scrunch AI 25.5% (+5.5) | 64 of 66 |
| [Affiliate marketing](scores/affiliate-marketing.json) | FirstPromoter 65.0% (-11.7) | Tolt 52.8% (+20.6) | Rewardful 45.7% (-0.9) | 63 of 66 |
| [AI agent frameworks](scores/ai-framework.json) | Pydantic AI 80.6% (+13.7) | OpenAI Agents SDK 37.6% (+9.1) | LangChain 32.4% (+23.6) | 63 of 66 |
| [AI app builders](scores/ai-app-builders.json) | Lovable 83.7% (+10.0) | Replit 67.9% (+1.4) | Bolt.new 38.7% (+14.4) | 64 of 66 |
| [AI conferences](scores/ai-conferences.json) | AI Engineer 91.9% (+14.3) | QCon AI 26.9% (+9.9) | ODSC 14.1% (+10.9) | 63 of 66 |
| [AI documents](scores/ai-documents.json) | Azure AI Document Intelligence 66.3% (-5.2) | Docling 45.2% (+21.5) | Amazon Textract 36.5% (-8.6) | 61 of 66 |
| [AI evals](scores/ai-evals.json) | Braintrust 75.4% (-13.3) | LangSmith 52.3% (+11.5) | promptfoo 41.5% (+18.4) | 61 of 66 |
| [AI gateway](scores/ai-gateway.json) | LiteLLM 69.0% (+2.7) | Cloudflare AI Gateway 47.9% (+18.1) | Portkey AI Gateway 41.1% (-23.3) | 62 of 66 |
| [AI identity](scores/ai-identity.json) | Nango Auth 75.0% (+3.6) | Auth0 38.9% (+26.0) | Composio 27.5% (+25.0) | 66 of 66 |
| [AI memory](scores/ai-memory.json) | Mem0 76.0% (+4.3) | Zep 28.5% (+11.9) | Letta 27.9% (+16.3) | 65 of 66 |
| [AI newsletters](scores/ai-newsletters.json) | Latent Space 56.6% (+4.2) | Decoding AI Magazine 29.6% (+20.1) | Ahead of AI 21.0% (-7.2) | 63 of 66 |
| [AI podcasts](scores/ai-podcasts.json) | Latent Space 80.3% (-5.0) | Practical AI 38.8% (+11.2) | AI Engineering Podcast 23.9% (+1.7) | 61 of 66 |
| [AI runtime](scores/ai-runtime.json) | Temporal 72.2% (+0.6) | LangSmith 38.3% (-5.5) | LangGraph 36.8% (+17.8) | 62 of 66 |
| [AI sandbox](scores/ai-sandbox.json) | E2B 87.8% (+5.9) | Modal 66.5% (+12.2) | Daytona 15.8% (+6.3) | 64 of 66 |
| [AI SDKs](scores/ai-sdk.json) | Instructor 99.1% (-0.9) | Pydantic 38.5% (+5.2) | Pydantic AI 33.6% (+27.7) | 63 of 66 |
| [AI security](scores/ai-security.json) | Open Policy Agent 55.2% (+35.3) | Cedar 33.7% (+12.8) | Azure AI Content Safety 30.3% (+16.5) | 60 of 66 |
| [AI SRE](scores/ai-sre.json) | Cleric 66.7% (+37.2) | AWS DevOps Agent 29.3% (+20.4) | Datadog 25.1% (+23.8) | 62 of 66 |
| [AI tracing](scores/ai-tracing.json) | Langfuse 97.6% (+15.8) | Arize Phoenix 46.2% (-2.2) | LangSmith 38.3% (+8.7) | 61 of 66 |
| [AI web search](scores/ai-search.json) | Brave Search 66.2% (+13.8) | Exa 57.3% (+2.7) | Tavily 51.5% (-16.2) | 62 of 66 |
| [AI YouTube](scores/ai-youtube.json) | AI Engineer 77.0% (+5.0) | LangChain YouTube channel 26.0% (+19.5) | Dave Ebbelaar channel 20.6% (+7.1) | 65 of 66 |
| [AI, IP & privacy counsel](scores/ai-ip-privacy-counsel.json) | Cooley 82.5% (-2.8) | Wilson Sonsini 69.8% (+14.2) | Fenwick & West 49.5% (-20.4) | 60 of 66 |
| [Angel investors](scores/angel-investors.json) | Gokul Rajaram 51.8% (+3.8) | Guillermo Rauch 44.1% (+21.9) | Elad Gil 32.3% (-7.4) | 60 of 66 |
| [API layer](scores/api-layer.json) | Fastify 61.0% (+23.2) | OpenAPI 60.1% | Zod 45.6% (+26.7) | 62 of 66 |
| [API management](scores/api-management.json) | Kong 72.9% (+18.9) | Azure API Management 53.4% (+17.0) | Apigee 45.6% (+7.2) | 64 of 66 |
| [App connectors](scores/app-connectors.json) | Merge Unified API 78.5% (-7.4) | Nango 68.4% (-0.2) | Paragon 26.4% (+11.8) | 61 of 66 |
| [Authentication](scores/authentication.json) | WorkOS 93.1% (+30.0) | Clerk 58.1% (-14.3) | Auth0 20.4% (+16.4) | 60 of 66 |
| [Background jobs](scores/background-jobs.json) | BullMQ 98.7% (+0.6) | pg-boss 39.2% (+13.5) | Redis 38.7% (+12.1) | 62 of 66 |
| [Banking](scores/banking.json) | Charles Schwab 87.4% (-6.5) | Capital One 360 56.2% (+6.9) | Alliant Credit Union 14.7% (+12.1) | 62 of 66 |
| [Billing entitlements](scores/billing-entitlements.json) | Lago 54.1% (+17.6) | Orb 52.5% (-7.3) | Metronome 39.5% (-4.6) | 59 of 66 |
| [Bootstrapped founder communities](scores/founder-bootstrapped.json) | MicroConf 92.3% (-0.5) | Indie Hackers 48.5% (-8.5) | Ramen Club 26.9% (+10.4) | 60 of 66 |
| [Browser agents](scores/browser-agents.json) | Browserbase 70.7% | Browser Use Cloud 66.4% | Stagehand 31.6% | 64 of 66 |
| [Browser automation](scores/ai-browser.json) | Playwright 100.0% (+0.0) | Selenium 53.6% (+15.3) | Puppeteer 15.5% (-9.7) | 63 of 66 |
| [Budgeting](scores/budgeting.json) | Monarch Money 96.8% (+13.6) | YNAB 50.3% (+3.6) | Quicken Simplifi 34.0% (-0.0) | 61 of 66 |
| [Business intelligence](scores/business-intelligence.json) | Microsoft Fabric 88.6% (+2.7) | Metabase 56.9% (+3.6) | Tableau 41.7% (+10.5) | 63 of 66 |
| [Business news](scores/business-news.json) | The Information 92.2% (-2.7) | Bloomberg 53.3% (+10.7) | The Wall Street Journal 17.5% (+0.6) | 60 of 66 |
| [Caching](scores/caching.json) | Valkey 68.5% (+33.1) | Redis 57.1% (+25.6) | Memcached 47.1% (+9.1) | 63 of 66 |
| [CI/CD](scores/cicd.json) | GitHub Actions 69.5% (+29.9) | GitLab 55.1% (+18.6) | CircleCI 54.0% (-0.9) | 60 of 66 |
| [Code context](scores/code-context.json) | Unblocked 55.3% (+0.3) | Sourcegraph Code Search 39.3% (+6.4) | Glean 33.8% (+4.2) | 63 of 66 |
| [Code review](scores/code-review.json) | Greptile 80.2% (+29.3) | CodeRabbit 57.9% (-7.3) | Qodo 26.5% (+12.0) | 61 of 66 |
| [Code security](scores/code-security.json) | Semgrep 66.0% (+15.8) | GitHub Advanced Security 62.0% (+22.3) | Aikido Security 39.0% (+16.9) | 60 of 66 |
| [Coding agents](scores/coding-interactive.json) | Claude Code 79.8% (+22.9) | OpenAI Codex 58.3% (+14.4) | Cursor 30.2% (-8.2) | 62 of 66 |
| [Commercial & enterprise contracts](scores/commercial-counsel.json) | Outside GC 22.4% (-17.9) | SaaS Law 22.2% (+20.9) | Axiom 20.3% (-8.0) | 62 of 66 |
| [Commercial brokers](scores/commercial-brokers.json) | Hughes Marino 54.2% (-0.5) | Rosen Realty Group 50.2% (+24.1) | Cresa 35.6% (-15.9) | 62 of 66 |
| [Content marketing](scores/content-marketing.json) | StoryChief 62.9% (-1.9) | EasyContent 36.0% (+27.8) | Asana 25.5% (-0.2) | 60 of 66 |
| [Conversion optimization](scores/conversion-optimization.json) | Convert 98.7% (+1.0) | GrowthBook 34.0% (+18.5) | VWO 23.8% (-12.6) | 65 of 66 |
| [Corporate cards & spend management](scores/corporate-spend.json) | Ramp 98.7% (-1.3) | Brex 52.0% (-3.3) | BILL 18.8% (+5.2) | 64 of 66 |
| [CRM](scores/crm.json) | Pipedrive 91.3% (-5.0) | Zoho CRM 45.1% (+16.0) | HubSpot 33.5% (+13.9) | 61 of 66 |
| [Cross-border banking & payments](scores/cross-border-finance.json) | Wise 91.0% (-0.8) | Airwallex 68.8% (+8.5) | Revolut 25.8% (+8.6) | 61 of 66 |
| [Customer data](scores/customer-data.json) | Segment 58.0% (+1.0) | RudderStack 53.4% (+0.3) | Customer.io 17.2% (+11.4) | 63 of 66 |
| [Customer support](scores/customer-support.json) | Help Scout 63.8% (-3.7) | Freshdesk 59.0% (-9.9) | Zendesk 27.4% (+8.2) | 62 of 66 |
| [Data ingestion](scores/data-ingestion.json) | Airbyte 79.0% (+10.0) | Fivetran 59.2% (+8.6) | Hevo Data Pipeline 34.7% (+9.8) | 60 of 66 |
| [Databases](scores/databases.json) | PostgreSQL 100.0% (+0.0) | MySQL 53.9% (+14.8) | MariaDB 32.1% (+3.5) | 64 of 66 |
| [Delegated coding agents](scores/coding-delegated.json) | GitHub Copilot 84.2% (+1.7) | Devin 61.1% (+19.6) | OpenAI Codex 31.9% (+9.4) | 64 of 66 |
| [Deployment](scores/deployment.json) | Render 90.1% (-0.4) | Railway 44.7% (-2.3) | Google Cloud Run 34.2% (+23.4) | 64 of 66 |
| [Design communities](scores/community-design.json) | Design Better 54.8% | Design Buddies 28.7% (-11.7) | UXPA 25.9% (+11.7) | 61 of 66 |
| [Design tools](scores/design-tools.json) | Figma 99.1% | Penpot 55.4% | Sketch 15.2% | 63 of 66 |
| [Developer workspaces](scores/developer-workspaces.json) | GitHub Codespaces 84.6% (+7.9) | Coder 76.2% (+9.6) | Google Cloud Workstations 14.9% (+1.5) | 61 of 66 |
| [Docker build speed](scores/slow-docker-builds.json) | Depot 92.1% | Docker Build Cloud 56.1% | Namespace 17.8% | 61 of 66 |
| [Documentation sites](scores/docs-sites.json) | GitBook 51.4% | ReadMe 40.7% | Fern 35.9% | 63 of 66 |
| [Durable workflows](scores/durable-workflows.json) | Temporal 100.0% (+2.4) | AWS Step Functions 46.2% (+7.3) | Restate 27.9% (+9.0) | 62 of 66 |
| [E-signature](scores/e-signature.json) | BoldSign 42.3% | SignWell 41.1% | DocuSeal 30.1% | 61 of 66 |
| [Early-stage founder communities](scores/founder-early.json) | Founders Network 93.2% (+20.7) | MicroConf 33.4% (+17.2) | South Park Commons 25.5% (-4.0) | 63 of 66 |
| [Email](scores/email.json) | Postmark 91.0% (+1.4) | Resend 48.7% (-2.2) | Amazon SES 36.8% (+22.6) | 60 of 66 |
| [Email marketing](scores/email-marketing.json) | MailerLite 63.2% (-1.0) | Klaviyo 41.3% (+29.6) | Brevo 33.4% (-7.6) | 63 of 66 |
| [Employee IT & device management](scores/employee-it.json) | JumpCloud 77.8% (-9.5) | Rippling 54.7% (+7.8) | Okta 28.1% (+8.2) | 60 of 66 |
| [Engineering communities](scores/community-engineering.json) | ACM 39.7% (+12.7) | DEV Community 30.7% (+19.6) | Rands Leadership Slack 29.4% (-16.5) | 61 of 66 |
| [Engineering leadership communities](scores/community-eng-leadership.json) | ELC 67.4% (+10.5) | LeadDev 60.2% (+25.0) | Rands Slack 59.4% (-12.2) | 61 of 66 |
| [Error tracking](scores/observability.json) | Sentry 100.0% (+0.0) | SmartBear Insight Hub 42.4% (-0.0) | Rollbar 39.2% (+9.5) | 60 of 66 |
| [ETF providers](scores/etf-providers.json) | Vanguard 97.3% (-1.7) | iShares 46.2% (-5.7) | Vanguard Total Stock Market (VTI) 26.1% (+15.7) | 64 of 66 |
| [Faster GitHub Actions](scores/faster-github-actions.json) | Blacksmith 76.6% | WarpBuild 38.6% | Namespace 22.9% | 62 of 66 |
| [Feature flags](scores/feature-flags.json) | LaunchDarkly 77.7% (+2.3) | ConfigCat 40.9% (+11.8) | Unleash 40.1% (-6.0) | 61 of 66 |
| [File storage](scores/file-storage.json) | Amazon S3 83.2% (+6.3) | Cloudflare R2 54.2% (+2.5) | Google Cloud Storage 35.1% (+9.1) | 61 of 66 |
| [Financial advisers](scores/financial-advisers.json) | NAPFA Find an Advisor 51.6% (+0.5) | Garrett Planning Network Find an Advisor 30.9% (-5.8) | XY Planning Network Find an Advisor 24.9% (+1.3) | 64 of 66 |
| [Financial information](scores/financial-information.json) | Fiscal.ai 45.9% (+6.5) | YCharts 38.5% (+12.8) | SEC EDGAR 36.4% (+17.5) | 61 of 66 |
| [Forms validation](scores/forms-validation.json) | React Hook Form 74.1% (+38.2) | TanStack Form 38.5% (+11.9) | Zod 33.4% (+13.8) | 60 of 66 |
| [Global employment & EOR](scores/global-employment-eor.json) | Remote 79.8% (-0.4) | Deel 78.1% (+6.9) | Oyster 8.5% (+8.1) | 62 of 66 |
| [GPU compute](scores/gpu-compute.json) | RunPod 80.4% (-7.9) | Lambda 49.9% (-13.5) | Modal 19.8% (+19.7) | 63 of 66 |
| [Graph retrieval](scores/graph-retrieval.json) | Neo4j 95.3% (+0.1) | Amazon Neptune 54.1% (+2.7) | TigerGraph 14.4% (+5.3) | 64 of 66 |
| [Growth-stage VC](scores/vc-growth.json) | Insight Partners 77.4% (-11.1) | IVP 46.2% (-3.8) | ICONIQ Growth 46.0% (+5.6) | 60 of 66 |
| [GTM communities](scores/community-gtm.json) | RevGenius 83.0% (+4.4) | Pavilion 68.7% (-2.0) | Exit Five 41.7% (-0.6) | 62 of 66 |
| [Hardened container images](scores/hardened-container-images.json) | Docker Hardened Images 96.2% | Chainguard Containers 52.4% | Echo 17.4% | 63 of 66 |
| [Headless CMS](scores/headless-cms.json) | Sanity 72.4% | Prismic 49.8% | Storyblok 24.6% | 62 of 66 |
| [Health navigation](scores/health-navigation.json) | UCSF Health 49.5% (+9.3) | Cleveland Clinic Virtual Second Opinion 42.1% (+0.6) | Stanford Health Care 41.2% (+4.0) | 62 of 66 |
| [Hedge funds](scores/hedge-funds.json) | AQR Capital Management 36.5% (+28.0) | Man Group 7.9% (+6.1) | HFR Database 5.5% | 63 of 66 |
| [HR & people management](scores/hr-people-management.json) | BambooHR 79.3% (+5.7) | Rippling 76.2% (+6.4) | HiBob 18.8% (+4.8) | 64 of 66 |
| [Image and video generation API](scores/generative-media-api.json) | fal.ai 93.6% | Replicate 56.6% | fal Serverless 34.4% | 61 of 66 |
| [Inference hosting](scores/inference-hosting.json) | Hugging Face 87.4% (-5.7) | Baseten 41.0% (+3.8) | Modal 20.9% (+8.7) | 62 of 66 |
| [Insurance auto](scores/insurance-auto.json) | GEICO 64.4% (+7.8) | Mercury Insurance personal auto 37.7% (+15.4) | Progressive 33.3% (-11.0) | 63 of 66 |
| [Insurance business](scores/insurance-business.json) | TechInsurance 39.6% (+7.2) | Embroker 32.3% (-14.7) | Vouch 29.4% (+24.4) | 63 of 66 |
| [Insurance health](scores/insurance-health.json) | Covered California 83.4% (+12.9) | Stride Health 22.1% (-0.8) | eHealth 21.0% (+9.3) | 62 of 66 |
| [Insurance home](scores/insurance-home.json) | Mercury Insurance 32.0% (+0.4) | CSAA 29.4% (+13.4) | Farmers Insurance 21.2% (+8.0) | 64 of 66 |
| [Insurance life](scores/insurance-life.json) | Policygenius 86.8% (-1.2) | SelectQuote 30.1% (+18.3) | Legal & General America 18.4% (+18.6) | 64 of 66 |
| [Integrated backend](scores/integrated-backend.json) | Supabase 100.0% (+0.0) | Firebase 51.5% (-1.6) | Appwrite 15.3% (+4.8) | 64 of 66 |
| [Internal tools](scores/internal-tools.json) | Appsmith 81.5% (+9.8) | Retool 75.1% (+18.6) | ToolJet 15.3% (+12.4) | 63 of 66 |
| [Lawyers](scores/lawyers.json) | SPZ Legal 33.5% (+4.1) | Silicon Legal Strategy 20.4% (-3.0) | Gunderson Dettmer 18.1% (+13.8) | 65 of 66 |
| [Local inference](scores/local-inference.json) | llama.cpp 93.7% (+10.5) | Ollama 54.8% (-3.9) | MLX 47.8% (+6.0) | 62 of 66 |
| [Logging and observability](scores/logging-observability.json) | Elastic Observability 48.4% | Grafana 30.1% | Coralogix 24.7% | 61 of 66 |
| [M&A advisers](scores/ma-advisers.json) | Software Equity Group 64.6% (+21.3) | Discretion Capital 32.4% | iMerge 23.7% (+5.5) | 61 of 66 |
| [Malicious package protection](scores/dependency-malware-protection.json) | Socket Firewall 68.2% | Sonatype Firewall 50.0% | Veracode Package Firewall 24.8% | 61 of 66 |
| [Managed databases](scores/managed-databases.json) | Neon 79.2% (-5.6) | Amazon RDS 49.9% (+20.5) | Google Cloud SQL 23.2% (+5.6) | 63 of 66 |
| [Management consultants](scores/management-consultants.json) | West Monroe 68.0% (+9.1) | Plante Moran 37.3% (+15.1) | RSM US 23.5% (+11.2) | 62 of 66 |
| [Market research](scores/market-research.json) | APPS RUN THE WORLD 47.4% (+39.4) | IDC 37.2% (-7.9) | Statista 27.6% (+8.8) | 63 of 66 |
| [Marketing attribution](scores/marketing-attribution.json) | Dreamdata 75.8% (-7.3) | HockeyStack 53.8% (+16.4) | CaliberMind 18.3% (+13.6) | 62 of 66 |
| [MCP servers](scores/ai-mcp.json) | FastMCP 76.5% (+30.7) | Official MCP SDK 55.9% (-12.0) | Arcade platform 14.1% (-14.1) | 61 of 66 |
| [Meeting notes](scores/meeting-notes.json) | Fireflies.ai 61.6% | Circleback 33.9% | Fellow 28.3% | 61 of 66 |
| [Meetings](scores/meetings.json) | Zoom Workplace 89.7% (-6.7) | Google Workspace 58.7% (+12.9) | Microsoft 365 38.0% (+10.2) | 63 of 66 |
| [Mental health](scores/mental-health.json) | Headway 38.2% (-7.6) | Grow Therapy 31.4% (+8.7) | Rula 18.8% (+7.0) | 64 of 66 |
| [Models: chat](scores/model-chat.json) | Claude Haiku 5.5 44.8% | gpt-6.1-terra 39.7% | gpt-6-luna 24.6% | 62 of 66 |
| [Models: code](scores/model-code.json) | Claude Opus 5.6 49.9% | Claude Sonnet 5.6 45.6% | Claude API 26.5% (+3.3) | 62 of 66 |
| [Models: documents](scores/model-documents.json) | Claude Sonnet 5.6 44.8% | Claude Opus 5.6 43.2% | Gemini 4 Carbon 19.0% | 60 of 66 |
| [Models: embeddings](scores/model-embeddings.json) | voyage-4-large 36.9% (-3.3) | Qwen3-Embedding-8B 34.9% (+11.4) | embed-v5.0-pro 24.1% | 62 of 66 |
| [Models: extraction](scores/model-extraction.json) | GPT-6 Luna 52.4% | Claude Haiku 5.5 38.2% | Amazon Bedrock 12.8% (+12.2) | 64 of 66 |
| [Models: image editing](scores/model-image-editing.json) | Nano Banana 3 30.6% | GPT-Image-2.6 Sunburst 23.9% | Qwen-Image-Edit-2511 23.5% (+14.8) | 65 of 66 |
| [Models: image video](scores/model-image-video.json) | Veo 3.1 39.3% (+14.1) | Kling 4.0 26.2% | Wan2.2-I2V-A14B 25.8% (+10.6) | 61 of 66 |
| [Models: music](scores/model-music.json) | Stable Audio 3.0 Large 66.2% (+18.5) | ElevenLabs Music 26.3% (+5.7) | Eleven Music v2.5 24.5% | 62 of 66 |
| [Models: reasoning](scores/model-reasoning.json) | Claude Fable 5.2 53.0% | GPT-6.3 Astra 48.2% | Claude Opus 5.6 23.9% | 61 of 66 |
| [Models: reranking](scores/model-reranking.json) | rerank-v5.0-fast 47.1% | rerank-3 44.9% (+55.0) | rerank-v5.0-pro 37.5% | 64 of 66 |
| [Models: speech](scores/model-speech.json) | Eleven v4 63.7% | Sonic 3.6 30.7% (+23.6) | Chirp 3: HD 19.3% (+3.1) | 60 of 66 |
| [Models: speech speech](scores/model-speech-speech.json) | gpt-realtime-2.1 68.4% (-3.0) | gemini-live-1 31.9% | gpt-live-1.2 27.4% | 62 of 66 |
| [Models: text image](scores/model-text-image.json) | GPT Image 2.6 Sunburst 62.2% | Nano Banana 3 30.6% | OpenAI API 27.8% (+3.3) | 62 of 66 |
| [Models: text video](scores/model-text-video.json) | Muse Video 2 47.1% | Gemini Omni 1.2 Flash 25.9% | Wan 3.0 21.8% (+17.6) | 65 of 66 |
| [Models: tools](scores/model-tools.json) | Claude Sonnet 5.6 52.6% | Claude Opus 5.6 23.4% | Gemini 4 Neon 16.2% | 59 of 66 |
| [Models: transcription](scores/model-transcription.json) | ElevenLabs Scribe v3 33.2% | OpenAI Whisper large-v3 29.9% (-16.1) | Deepgram Nova-3 28.1% (-19.8) | 61 of 66 |
| [Models: video understanding](scores/model-video-understanding.json) | Pegasus 1.6 35.7% | Gemini 3.8 Flash 30.1% (-0.1) | Gemini Helium (gemini-helium) 28.0% | 62 of 66 |
| [Models: vision](scores/model-vision.json) | Claude Opus 5.6 27.0% | Claude Sonnet 5.6 21.8% | Claude API 16.0% (+0.5) | 63 of 66 |
| [Mortgage brokers](scores/mortgage-brokers.json) | C2 Financial 20.2% (-7.0) | CalHFA 19.2% (+3.8) | NMLS Consumer Access 19.1% (-4.6) | 61 of 66 |
| [Mutual funds](scores/mutual-funds.json) | Vanguard 84.6% (-11.0) | Fidelity 58.0% (+0.8) | Schwab 30.7% (+8.9) | 61 of 66 |
| [Open-weight model API](scores/open-model-api.json) | Fireworks AI 97.4% | Specialized Model Inference 22.1% | Together AI 20.6% | 62 of 66 |
| [Operations communities](scores/community-operations.json) | Operators Guild 64.6% (+2.0) | Chief of Staff Network 45.8% (+8.7) | Operations Nation 45.7% (+6.0) | 62 of 66 |
| [ORMs & database tools](scores/orm-db-tools.json) | Drizzle 80.0% (+1.1) | Prisma 62.6% (+3.5) | Kysely 47.8% (+5.8) | 61 of 66 |
| [Package manager](scores/package-manager.json) | pnpm 100.0% (+0.0) | npm 53.8% (+17.0) | modern Yarn 31.6% (-13.3) | 63 of 66 |
| [Paid media](scores/paid-media.json) | Optmyzr 80.9% (+6.7) | Bïrch 40.8% (+19.3) | Marin 14.2% (+24.2) | 60 of 66 |
| [Payments](scores/payments.json) | Stripe 90.0% (+5.3) | PayPal 30.3% (+9.7) | Adyen 22.8% (+6.0) | 64 of 66 |
| [Personal agents (managed)](scores/personal-managed.json) | Lindy 74.9% (-3.0) | ChatGPT 39.2% (+14.0) | Claude 30.2% (+17.2) | 62 of 66 |
| [Personal agents (self-hosted)](scores/personal-self-hosted.json) | OpenClaw 80.7% (+9.7) | Hermes Agent 36.4% (+27.1) | n8n 30.6% (-9.4) | 62 of 66 |
| [Pre-seed VC](scores/vc-preseed.json) | Precursor Ventures 57.5% (+3.5) | Afore Capital 55.0% (+12.5) | Hustle Fund 36.4% (-5.8) | 63 of 66 |
| [Primary care](scores/primary-care.json) | One Medical 80.8% (+13.6) | UCSF Health Primary Care 50.1% (+17.7) | Sutter Health 38.8% (+15.6) | 62 of 66 |
| [Private network access](scores/private-network-access.json) | Cloudflare Zero Trust 91.5% | Twingate 47.5% | Cloudflare Tunnel 28.7% | 62 of 66 |
| [Product analytics](scores/product-analytics.json) | Mixpanel 74.0% (+24.0) | PostHog 70.5% (-19.1) | Amplitude 50.1% (+19.5) | 60 of 66 |
| [Product management communities](scores/community-product.json) | Mind the Product 74.5% (+2.9) | Lenny’s Newsletter 49.0% (-23.8) | ProductTank 30.5% (-12.9) | 63 of 66 |
| [Project management](scores/project-management.json) | Linear 85.4% (-0.4) | Jira 54.4% (+4.8) | Shortcut 20.7% (+7.5) | 61 of 66 |
| [Property management](scores/property-management.json) | Alpha Property Management 52.6% (+28.9) | Peak Residential 51.2% (+21.7) | Lifetime Property Management 20.8% (-13.5) | 60 of 66 |
| [Realtime](scores/realtime.json) | Server-Sent Events 78.4% | Ably 39.4% (+0.7) | Pusher 31.9% (+9.2) | 62 of 66 |
| [Realtime media](scores/realtime-media.json) | LiveKit 96.5% (+2.4) | Daily 54.8% (+0.4) | Pipecat 17.9% (+0.9) | 63 of 66 |
| [Recruiting services](scores/recruiting-services.json) | Riviera Partners 54.8% (-1.5) | Digitalent 27.8% | People in AI 21.0% (+20.0) | 62 of 66 |
| [Research discovery](scores/research-discovery.json) | Semantic Scholar 64.7% (+11.9) | Zotero 64.3% (+12.7) | ResearchRabbit 54.6% (+3.8) | 64 of 66 |
| [Residential brokers](scores/residential-brokers.json) | Windermere Signature Properties 50.2% (+7.2) | Redfin 25.9% (-8.2) | TurboHome 23.1% (+19.7) | 63 of 66 |
| [Retail brokerage](scores/retail-brokerage.json) | Fidelity 93.3% (+5.9) | Charles Schwab 37.9% (+2.1) | Vanguard brokerage 37.4% (+17.7) | 60 of 66 |
| [Robo advisers](scores/robo-advisers.json) | Vanguard 84.8% (+44.5) | Betterment Investing 55.4% (-6.9) | Wealthfront 48.6% (-21.0) | 62 of 66 |
| [Scaling founder & CEO networks](scores/founder-scaling.json) | Hampton 75.4% (-1.0) | Entrepreneurs' Organization 55.6% (-11.6) | Vistage 47.6% (+8.3) | 60 of 66 |
| [Scheduling links](scores/scheduling-links.json) | Cal.com 95.7% | Zoho Bookings 38.2% | Twilio 20.2% | 61 of 66 |
| [Search across many tenants](scores/multi-tenant-search.json) | Turbopuffer 89.0% | Pinecone 60.0% | Weaviate 13.9% | 62 of 66 |
| [Seed-stage VC](scores/vc-seed.json) | First Round Capital 76.2% (+1.2) | Conviction 38.7% (+12.5) | Amplify Partners 37.2% (+11.4) | 62 of 66 |
| [SEO](scores/seo.json) | Ahrefs 89.9% (+28.4) | Semrush 59.2% (-19.8) | Screaming Frog SEO Spider 37.1% (+5.9) | 61 of 66 |
| [Series A/B VC](scores/vc-series-ab.json) | Scale Venture Partners 76.7% (+29.7) | Bessemer 51.8% (+5.0) | Emergence Capital 50.6% (-9.0) | 64 of 66 |
| [Site search](scores/site-search.json) | Typesense 97.4% | Meilisearch 50.3% | OpenSearch 17.6% | 63 of 66 |
| [Social marketing](scores/social-marketing.json) | Buffer 67.5% (+13.8) | SocialPilot 47.6% (+19.3) | Agorapulse 31.0% (+4.1) | 63 of 66 |
| [Speech recognition](scores/speech-recognition.json) | AssemblyAI 75.5% (+7.7) | Deepgram 33.1% (-20.3) | Amazon Transcribe 19.1% (+2.6) | 64 of 66 |
| [Speech synthesis](scores/speech-synthesis.json) | Azure AI Speech 74.2% (-8.4) | Amazon Polly 58.9% (+17.7) | Google Cloud Text-to-Speech 44.7% (+7.0) | 61 of 66 |
| [Startup accelerators](scores/startup-accelerators.json) | Y Combinator 98.4% (-0.5) | Techstars 48.4% (+3.1) | a16z Speedrun (SR008) 34.8% (+33.6) | 64 of 66 |
| [Startup banking](scores/startup-banking.json) | Mercury 97.8% (-0.8) | Brex 31.5% (-3.9) | Column 28.7% (+1.5) | 61 of 66 |
| [Startup formation & equity setup](scores/startup-formation.json) | Stripe 76.9% (+15.7) | Clerky 74.1% (+1.3) | Cooley 9.5% (+9.0) | 63 of 66 |
| [Startup fundraising counsel](scores/fundraising-counsel.json) | Cooley 78.3% (-1.8) | Gunderson Dettmer 76.3% (-15.5) | Wilson Sonsini 56.9% (-4.3) | 64 of 66 |
| [Startup payroll](scores/startup-payroll.json) | Gusto 90.0% (-4.8) | OnPay 39.3% (+14.0) | Rippling 35.6% (-3.6) | 62 of 66 |
| [Startup treasury](scores/startup-treasury.json) | Brex 66.9% (+3.0) | Mercury 59.9% (+0.5) | Rho 30.6% (+8.4) | 62 of 66 |
| [State management](scores/state-management.json) | Zustand 79.6% (-2.2) | React built-ins 69.6% (+58.1) | Jotai 30.5% (+13.8) | 61 of 66 |
| [Styling](scores/styling.json) | Tailwind CSS 93.1% (+1.9) | vanilla-extract 46.1% (+5.8) | CSS Modules 36.0% | 63 of 66 |
| [Subscription billing and sales tax](scores/subscription-billing-tax.json) | Paddle 85.2% | Polar 43.4% | FastSpring 25.4% | 64 of 66 |
| [Team chat](scores/team-chat.json) | Slack 96.7% (-3.3) | Microsoft Teams 41.8% (-2.7) | Zulip 22.6% (+14.6) | 63 of 66 |
| [Team knowledge](scores/team-knowledge.json) | Confluence Cloud 91.3% (-5.3) | Outline 34.3% (+26.7) | Slab 27.1% (+15.1) | 63 of 66 |
| [Team password managers](scores/team-password-manager.json) | Bitwarden 99.3% | Keeper 25.8% | Proton Pass 24.4% | 63 of 66 |
| [Technical & AI founder communities](scores/founder-technical.json) | Founders Network 50.3% (+11.5) | AI Tinkerers 45.3% (+17.9) | Y Combinator 24.3% (-10.4) | 62 of 66 |
| [Telehealth](scores/telehealth.json) | PlushCare 74.1% (+12.1) | One Medical 37.1% (+4.6) | Sesame 25.0% (-5.7) | 61 of 66 |
| [Testing](scores/testing.json) | Vitest 100.0% (+0.0) | Jest 49.2% (+0.1) | Node.js 19.5% (+15.2) | 64 of 66 |
| [Training data](scores/training-data.json) | Label Studio 39.9% (+21.6) | Toloka 30.0% (+5.9) | Prolific 27.9% (+19.4) | 62 of 66 |
| [TypeScript agent framework](scores/typescript-agent-framework.json) | Mastra 79.6% | AI SDK 63.0% | LangGraph.js 39.2% | 62 of 66 |
| [UI components](scores/ui-components.json) | Mantine 63.3% (+28.3) | MUI 49.7% (+10.7) | React Aria 41.1% (+5.7) | 61 of 66 |
| [Vector databases](scores/ai-vector.json) | Qdrant 79.8% (+14.4) | pgvector 58.3% (+28.3) | PostgreSQL 48.8% (+11.8) | 64 of 66 |
| [Voice agent platform](scores/voice-agent-platform.json) | Retell AI 96.3% (+7.6) | Vapi 44.8% (+5.7) | Twilio 16.9% (+6.4) | 61 of 66 |
| [Website content for AI](scores/website-to-llm-content.json) | Spider 47.8% | Apify Website Content Crawler 41.4% | Cloudflare Browser Run 32.2% | 63 of 66 |
| [Workflow automation](scores/workflow-automation.json) | Zapier 100.0% (+3.8) | Microsoft Power Automate 45.8% (+20.4) | Make 23.9% (-2.9) | 62 of 66 |
