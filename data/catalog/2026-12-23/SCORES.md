# Scores, wave 2026-12-23

**Partial: 11,910 of 12,078 answers.** Still being collected: Grok 4.7 (930 of 1,098). Scores will move as those arrive.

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
| [Accounting services](scores/accounting-services.json) | Kruze Consulting 44.4% (+4.1) | Burkland Associates 39.2% (+28.8) | Anomaly CPA 30.8% (+28.4) | 65 of 66 |
| [Accounting software](scores/accounting-software.json) | QuickBooks 81.4% | Xero 71.4% | Gusto 25.6% | 66 of 66 |
| [AEO](scores/aeo.json) | Peec AI 81.8% (+30.1) | OtterlyAI 61.7% (+8.5) | Scrunch AI 24.7% (+4.8) | 66 of 66 |
| [Affiliate marketing](scores/affiliate-marketing.json) | FirstPromoter 64.5% (-12.2) | Tolt 54.9% (+22.8) | Rewardful 45.6% (-1.0) | 66 of 66 |
| [AI agent frameworks](scores/ai-framework.json) | Pydantic AI 80.6% (+13.7) | OpenAI Agents SDK 37.6% (+9.1) | LangChain 32.4% (+23.6) | 63 of 66 |
| [AI app builders](scores/ai-app-builders.json) | Lovable 84.0% (+10.3) | Replit 67.8% (+1.4) | Bolt.new 38.9% (+14.6) | 65 of 66 |
| [AI conferences](scores/ai-conferences.json) | AI Engineer 91.5% (+13.9) | QCon AI 28.5% (+11.5) | ODSC 13.7% (+10.5) | 65 of 66 |
| [AI documents](scores/ai-documents.json) | Azure AI Document Intelligence 65.9% (-5.5) | Docling 44.7% (+21.0) | Amazon Textract 38.2% (-6.8) | 65 of 66 |
| [AI evals](scores/ai-evals.json) | Braintrust 75.5% (-13.2) | LangSmith 53.0% (+12.3) | Langfuse 41.9% (+24.1) | 63 of 66 |
| [AI gateway](scores/ai-gateway.json) | LiteLLM 69.5% (+3.2) | Cloudflare AI Gateway 48.7% (+18.9) | Portkey AI Gateway 40.6% (-23.8) | 65 of 66 |
| [AI identity](scores/ai-identity.json) | Nango Auth 75.0% (+3.6) | Auth0 38.9% (+26.0) | Composio 27.5% (+25.0) | 66 of 66 |
| [AI memory](scores/ai-memory.json) | Mem0 76.4% (+4.6) | Zep 28.8% (+12.2) | Letta 27.8% (+16.3) | 66 of 66 |
| [AI newsletters](scores/ai-newsletters.json) | Latent Space 55.7% (+3.4) | Decoding AI Magazine 31.3% (+21.8) | Ahead of AI 21.3% (-6.9) | 66 of 66 |
| [AI podcasts](scores/ai-podcasts.json) | Latent Space 81.5% (-3.8) | Practical AI 37.6% (+10.0) | TWIML 24.4% (+9.4) | 65 of 66 |
| [AI runtime](scores/ai-runtime.json) | Temporal 73.5% (+1.9) | LangSmith 36.5% (-7.3) | LangGraph 34.9% (+15.9) | 65 of 66 |
| [AI sandbox](scores/ai-sandbox.json) | E2B 88.0% (+6.1) | Modal 66.4% (+12.0) | Vercel Sandbox 15.7% (+10.3) | 65 of 66 |
| [AI SDKs](scores/ai-sdk.json) | Instructor 99.1% (-0.9) | Pydantic 38.1% (+4.8) | Pydantic AI 33.5% (+27.7) | 66 of 66 |
| [AI security](scores/ai-security.json) | Open Policy Agent 54.9% (+35.0) | Cedar 32.1% (+11.2) | Lakera 31.1% (+5.4) | 63 of 66 |
| [AI SRE](scores/ai-sre.json) | Cleric 68.3% (+38.7) | AWS DevOps Agent 28.9% (+20.0) | Datadog 24.4% (+23.1) | 65 of 66 |
| [AI tracing](scores/ai-tracing.json) | Langfuse 96.1% (+14.2) | Arize Phoenix 48.0% (-0.4) | LangSmith 38.2% (+8.6) | 66 of 66 |
| [AI web search](scores/ai-search.json) | Brave Search 66.5% (+14.2) | Exa 58.4% (+3.8) | Tavily 51.5% (-16.1) | 66 of 66 |
| [AI YouTube](scores/ai-youtube.json) | AI Engineer 77.3% (+5.3) | LangChain YouTube channel 26.1% (+19.6) | Dave Ebbelaar channel 20.6% (+7.2) | 66 of 66 |
| [AI, IP & privacy counsel](scores/ai-ip-privacy-counsel.json) | Cooley 82.8% (-2.6) | Wilson Sonsini 68.1% (+12.6) | Fenwick & West 50.6% (-19.4) | 66 of 66 |
| [Angel investors](scores/angel-investors.json) | Gokul Rajaram 55.4% (+7.4) | Guillermo Rauch 43.2% (+21.0) | Elad Gil 32.8% (-6.9) | 66 of 66 |
| [API layer](scores/api-layer.json) | OpenAPI 62.5% | Fastify 57.3% (+19.6) | Zod 44.3% (+25.4) | 66 of 66 |
| [API management](scores/api-management.json) | Kong 72.9% (+18.9) | Azure API Management 53.4% (+17.0) | Apigee 45.6% (+7.2) | 64 of 66 |
| [App connectors](scores/app-connectors.json) | Merge Unified API 79.2% (-6.7) | Nango 67.2% (-1.5) | Paragon 27.0% (+12.4) | 66 of 66 |
| [Authentication](scores/authentication.json) | WorkOS 93.0% (+29.9) | Clerk 57.5% (-14.8) | Auth0 21.8% (+17.9) | 66 of 66 |
| [Background jobs](scores/background-jobs.json) | BullMQ 98.7% (+0.7) | pg-boss 39.6% (+13.9) | Redis 38.8% (+12.2) | 66 of 66 |
| [Banking](scores/banking.json) | Charles Schwab 87.6% (-6.3) | Capital One 360 56.2% (+6.9) | Alliant Credit Union 15.3% (+12.7) | 63 of 66 |
| [Billing entitlements](scores/billing-entitlements.json) | Lago 53.0% (+16.5) | Orb 51.1% (-8.7) | Metronome 39.1% (-5.0) | 66 of 66 |
| [Bootstrapped founder communities](scores/founder-bootstrapped.json) | MicroConf 90.0% (-2.8) | Indie Hackers 52.0% (-5.1) | Ramen Club 27.0% (+10.5) | 66 of 66 |
| [Browser agents](scores/browser-agents.json) | Browserbase 70.1% | Browser Use Cloud 66.9% | Stagehand 30.4% | 65 of 66 |
| [Browser automation](scores/ai-browser.json) | Playwright 100.0% (+0.0) | Selenium 53.7% (+15.4) | Puppeteer 15.7% (-9.5) | 66 of 66 |
| [Budgeting](scores/budgeting.json) | Monarch Money 96.3% (+13.1) | YNAB 50.4% (+3.8) | Quicken Simplifi 34.7% (+0.7) | 66 of 66 |
| [Business intelligence](scores/business-intelligence.json) | Microsoft Fabric 87.9% (+2.0) | Metabase 58.2% (+4.9) | Tableau 42.0% (+10.8) | 66 of 66 |
| [Business news](scores/business-news.json) | The Information 90.7% (-4.1) | Bloomberg 54.7% (+12.1) | The Wall Street Journal 17.9% (+1.1) | 65 of 66 |
| [Caching](scores/caching.json) | Valkey 69.9% (+34.5) | Redis 56.7% (+25.1) | Memcached 47.1% (+9.1) | 66 of 66 |
| [CI/CD](scores/cicd.json) | GitHub Actions 65.3% (+25.7) | CircleCI 57.6% (+2.6) | GitLab 51.9% (+15.4) | 65 of 66 |
| [Code context](scores/code-context.json) | Unblocked 57.3% (+2.4) | Sourcegraph Code Search 39.0% (+6.2) | Glean 34.4% (+4.8) | 66 of 66 |
| [Code review](scores/code-review.json) | Greptile 81.1% (+30.2) | CodeRabbit 57.6% (-7.6) | Qodo 27.2% (+12.7) | 64 of 66 |
| [Code security](scores/code-security.json) | Semgrep 66.5% (+16.3) | GitHub Advanced Security 61.7% (+22.0) | Aikido Security 40.1% (+18.1) | 64 of 66 |
| [Coding agents](scores/coding-interactive.json) | Claude Code 79.7% (+22.7) | OpenAI Codex 57.4% (+13.5) | Cursor 29.9% (-8.5) | 64 of 66 |
| [Commercial & enterprise contracts](scores/commercial-counsel.json) | SaaS Law 22.7% (+21.4) | Outside GC 21.4% (-19.0) | Axiom 20.5% (-7.8) | 65 of 66 |
| [Commercial brokers](scores/commercial-brokers.json) | Hughes Marino 54.1% (-0.6) | Rosen Realty Group 52.5% (+26.4) | Cresa 35.2% (-16.3) | 65 of 66 |
| [Content marketing](scores/content-marketing.json) | StoryChief 62.3% (-2.5) | EasyContent 41.8% (+33.7) | Asana 24.6% (-1.1) | 66 of 66 |
| [Conversion optimization](scores/conversion-optimization.json) | Convert 98.7% (+1.0) | GrowthBook 34.0% (+18.5) | VWO 23.8% (-12.6) | 65 of 66 |
| [Corporate cards & spend management](scores/corporate-spend.json) | Ramp 98.7% (-1.3) | Brex 52.1% (-3.2) | BILL 19.8% (+6.2) | 66 of 66 |
| [CRM](scores/crm.json) | Pipedrive 91.7% (-4.6) | Zoho CRM 45.0% (+15.9) | HubSpot 34.5% (+15.0) | 64 of 66 |
| [Cross-border banking & payments](scores/cross-border-finance.json) | Wise 90.7% (-1.1) | Airwallex 68.8% (+8.5) | Revolut 27.1% (+9.9) | 65 of 66 |
| [Customer data](scores/customer-data.json) | Segment 56.3% (-0.8) | RudderStack 53.7% (+0.5) | Customer.io 17.3% (+11.6) | 65 of 66 |
| [Customer support](scores/customer-support.json) | Help Scout 64.2% (-3.4) | Freshdesk 58.8% (-10.1) | Zoho Desk 29.7% (+11.9) | 65 of 66 |
| [Data ingestion](scores/data-ingestion.json) | Airbyte 79.4% (+10.4) | Fivetran 58.5% (+7.9) | Hevo Data Pipeline 38.1% (+13.2) | 66 of 66 |
| [Databases](scores/databases.json) | PostgreSQL 100.0% (+0.0) | MySQL 53.9% (+14.8) | MariaDB 32.1% (+3.5) | 64 of 66 |
| [Delegated coding agents](scores/coding-delegated.json) | GitHub Copilot 84.5% (+1.9) | Devin 61.0% (+19.4) | OpenAI Codex 32.1% (+9.5) | 65 of 66 |
| [Deployment](scores/deployment.json) | Render 90.3% (-0.2) | Railway 44.9% (-2.1) | Google Cloud Run 34.1% (+23.3) | 65 of 66 |
| [Design communities](scores/community-design.json) | Design Better 52.9% | Design Buddies 28.7% (-11.7) | UXPA 27.0% (+12.8) | 65 of 66 |
| [Design tools](scores/design-tools.json) | Figma 99.1% | Penpot 55.6% | Sketch 16.2% | 66 of 66 |
| [Developer workspaces](scores/developer-workspaces.json) | GitHub Codespaces 83.3% (+6.6) | Coder 77.3% (+10.7) | Google Cloud Workstations 16.3% (+2.9) | 64 of 66 |
| [Docker build speed](scores/slow-docker-builds.json) | Depot 92.6% | Docker Build Cloud 55.7% | Namespace 17.9% | 65 of 66 |
| [Documentation sites](scores/docs-sites.json) | GitBook 50.9% | ReadMe 40.9% | Fern 36.7% | 66 of 66 |
| [Durable workflows](scores/durable-workflows.json) | Temporal 100.0% (+2.4) | AWS Step Functions 46.5% (+7.6) | Restate 27.0% (+8.2) | 64 of 66 |
| [E-signature](scores/e-signature.json) | SignWell 43.0% | BoldSign 42.7% | DocuSeal 29.2% | 63 of 66 |
| [Early-stage founder communities](scores/founder-early.json) | Founders Network 93.3% (+20.8) | MicroConf 33.5% (+17.3) | South Park Commons 25.5% (-4.0) | 64 of 66 |
| [Email](scores/email.json) | Postmark 90.8% (+1.2) | Resend 49.3% (-1.6) | Amazon SES 36.5% (+22.3) | 65 of 66 |
| [Email marketing](scores/email-marketing.json) | MailerLite 64.3% (+0.1) | Klaviyo 41.1% (+29.4) | Brevo 33.9% (-7.1) | 65 of 66 |
| [Employee IT & device management](scores/employee-it.json) | JumpCloud 78.1% (-9.2) | Rippling 55.4% (+8.4) | Okta 29.0% (+9.1) | 63 of 66 |
| [Engineering communities](scores/community-engineering.json) | ACM 41.1% (+14.1) | Stack Overflow 30.0% (+3.1) | DEV Community 29.6% (+18.5) | 65 of 66 |
| [Engineering leadership communities](scores/community-eng-leadership.json) | ELC 64.2% (+7.3) | LeadDev 62.6% (+27.3) | Rands Slack 60.6% (-11.0) | 66 of 66 |
| [Error tracking](scores/observability.json) | Sentry 100.0% (+0.0) | SmartBear Insight Hub 42.8% (+0.5) | Rollbar 40.3% (+10.6) | 65 of 66 |
| [ETF providers](scores/etf-providers.json) | Vanguard 97.3% (-1.7) | iShares 46.1% (-5.7) | Vanguard Total Stock Market (VTI) 26.5% (+16.0) | 66 of 66 |
| [Faster GitHub Actions](scores/faster-github-actions.json) | Blacksmith 77.1% | WarpBuild 39.3% | Namespace 21.5% | 66 of 66 |
| [Feature flags](scores/feature-flags.json) | LaunchDarkly 78.1% (+2.7) | ConfigCat 40.3% (+11.2) | Unleash 40.1% (-6.0) | 62 of 66 |
| [File storage](scores/file-storage.json) | Amazon S3 84.0% (+7.1) | Cloudflare R2 54.2% (+2.4) | Google Cloud Storage 36.1% (+10.1) | 64 of 66 |
| [Financial advisers](scores/financial-advisers.json) | NAPFA Find an Advisor 50.7% (-0.4) | Garrett Planning Network Find an Advisor 31.2% (-5.5) | XY Planning Network Find an Advisor 25.6% (+2.0) | 66 of 66 |
| [Financial information](scores/financial-information.json) | Fiscal.ai 44.1% (+4.7) | YCharts 40.7% (+15.0) | SEC EDGAR 35.6% (+16.6) | 65 of 66 |
| [Forms validation](scores/forms-validation.json) | React Hook Form 69.9% (+34.0) | TanStack Form 36.2% (+9.6) | Zod 31.2% (+11.6) | 65 of 66 |
| [Global employment & EOR](scores/global-employment-eor.json) | Remote 78.9% (-1.3) | Deel 78.8% (+7.6) | Oyster 9.2% (+8.8) | 66 of 66 |
| [GPU compute](scores/gpu-compute.json) | RunPod 81.0% (-7.3) | Lambda 47.7% (-15.7) | Modal 19.2% (+19.1) | 65 of 66 |
| [Graph retrieval](scores/graph-retrieval.json) | Neo4j 95.5% (+0.2) | Amazon Neptune 54.0% (+2.6) | TigerGraph 15.1% (+6.0) | 66 of 66 |
| [Growth-stage VC](scores/vc-growth.json) | Insight Partners 79.5% (-9.0) | ICONIQ Growth 48.0% (+7.5) | IVP 47.2% (-2.8) | 66 of 66 |
| [GTM communities](scores/community-gtm.json) | RevGenius 84.0% (+5.5) | Pavilion 67.6% (-3.1) | Exit Five 42.9% (+0.5) | 66 of 66 |
| [Hardened container images](scores/hardened-container-images.json) | Docker Hardened Images 96.3% | Chainguard Containers 52.3% | Echo 17.7% | 66 of 66 |
| [Headless CMS](scores/headless-cms.json) | Sanity 72.7% | Prismic 51.4% | Storyblok 25.2% | 64 of 66 |
| [Health navigation](scores/health-navigation.json) | UCSF Health 49.5% (+9.3) | Cleveland Clinic Virtual Second Opinion 42.1% (+0.6) | Stanford Health Care 41.4% (+4.2) | 64 of 66 |
| [Hedge funds](scores/hedge-funds.json) | AQR Capital Management 34.8% (+26.3) | Man Group 7.6% (+5.7) | HFR Database 5.2% | 66 of 66 |
| [HR & people management](scores/hr-people-management.json) | BambooHR 79.2% (+5.6) | Rippling 76.3% (+6.4) | Gusto 18.3% (+0.5) | 66 of 66 |
| [Image and video generation API](scores/generative-media-api.json) | fal.ai 93.7% | Replicate 56.7% | fal Serverless 33.8% | 62 of 66 |
| [Inference hosting](scores/inference-hosting.json) | Hugging Face 87.9% (-5.1) | Baseten 41.2% (+4.0) | Modal 22.0% (+9.8) | 65 of 66 |
| [Insurance auto](scores/insurance-auto.json) | GEICO 63.8% (+7.2) | Mercury Insurance personal auto 38.4% (+16.1) | Progressive 32.4% (-11.9) | 66 of 66 |
| [Insurance business](scores/insurance-business.json) | TechInsurance 38.7% (+6.3) | Embroker 31.2% (-15.8) | Vouch 30.8% (+25.8) | 66 of 66 |
| [Insurance health](scores/insurance-health.json) | Covered California 84.4% (+13.9) | Stride Health 22.7% (-0.2) | eHealth 21.5% (+9.8) | 66 of 66 |
| [Insurance home](scores/insurance-home.json) | Mercury Insurance 32.6% (+1.0) | CSAA 29.5% (+13.5) | Farmers Insurance 21.7% (+8.5) | 66 of 66 |
| [Insurance life](scores/insurance-life.json) | Policygenius 86.6% (-1.5) | SelectQuote 30.9% (+19.1) | Legal & General America 18.9% (+19.1) | 66 of 66 |
| [Integrated backend](scores/integrated-backend.json) | Supabase 100.0% (+0.0) | Firebase 51.7% (-1.3) | Appwrite 16.4% (+5.9) | 66 of 66 |
| [Internal tools](scores/internal-tools.json) | Appsmith 82.3% (+10.6) | Retool 74.2% (+17.7) | ToolJet 16.5% (+13.6) | 66 of 66 |
| [Lawyers](scores/lawyers.json) | SPZ Legal 33.5% (+4.1) | Silicon Legal Strategy 20.4% (-3.0) | Gunderson Dettmer 18.1% (+13.8) | 65 of 66 |
| [Local inference](scores/local-inference.json) | llama.cpp 93.8% (+10.6) | Ollama 54.8% (-3.9) | MLX 47.9% (+6.2) | 63 of 66 |
| [Logging and observability](scores/logging-observability.json) | Elastic Observability 50.1% | Grafana 28.8% | Coralogix 25.5% | 63 of 66 |
| [M&A advisers](scores/ma-advisers.json) | Software Equity Group 66.8% (+23.4) | Discretion Capital 30.9% | iMerge 25.1% (+7.0) | 65 of 66 |
| [Malicious package protection](scores/dependency-malware-protection.json) | Socket Firewall 66.5% | Sonatype Firewall 49.7% | Veracode Package Firewall 25.5% | 64 of 66 |
| [Managed databases](scores/managed-databases.json) | Neon 78.6% (-6.1) | Amazon RDS 49.5% (+20.1) | Google Cloud SQL 23.9% (+6.3) | 66 of 66 |
| [Management consultants](scores/management-consultants.json) | West Monroe 69.5% (+10.6) | Plante Moran 37.0% (+14.8) | RSM US 24.6% (+12.3) | 65 of 66 |
| [Market research](scores/market-research.json) | APPS RUN THE WORLD 47.4% (+39.5) | IDC 37.2% (-7.9) | Statista 28.1% (+9.3) | 65 of 66 |
| [Marketing attribution](scores/marketing-attribution.json) | Dreamdata 75.7% (-7.5) | HockeyStack 54.6% (+17.2) | CaliberMind 19.0% (+14.2) | 64 of 66 |
| [MCP servers](scores/ai-mcp.json) | FastMCP 77.5% (+31.7) | Official MCP SDK 56.6% (-11.3) | Arcade platform 14.9% (-13.3) | 66 of 66 |
| [Meeting notes](scores/meeting-notes.json) | Fireflies.ai 61.7% | Circleback 36.4% | Fellow 27.8% | 65 of 66 |
| [Meetings](scores/meetings.json) | Zoom Workplace 90.2% (-6.2) | Google Workspace 58.1% (+12.4) | Microsoft 365 38.1% (+10.3) | 66 of 66 |
| [Mental health](scores/mental-health.json) | Headway 38.1% (-7.7) | Grow Therapy 30.9% (+8.2) | Rula 19.6% (+7.8) | 66 of 66 |
| [Models: chat](scores/model-chat.json) | Claude Haiku 5.5 44.6% | gpt-6.1-terra 42.4% | gpt-6-luna 25.4% | 65 of 66 |
| [Models: code](scores/model-code.json) | Claude Opus 5.6 51.2% | Claude Sonnet 5.6 44.8% | Claude API 26.5% (+3.3) | 65 of 66 |
| [Models: documents](scores/model-documents.json) | Claude Opus 5.6 44.5% | Claude Sonnet 5.6 43.8% | Gemini 4 Carbon 20.1% | 64 of 66 |
| [Models: embeddings](scores/model-embeddings.json) | voyage-4-large 38.6% (-1.5) | Qwen3-Embedding-8B 35.9% (+12.3) | embed-v5.0-pro 24.1% | 66 of 66 |
| [Models: extraction](scores/model-extraction.json) | GPT-6 Luna 53.9% | Claude Haiku 5.5 38.5% | Amazon Bedrock 12.4% (+11.8) | 66 of 66 |
| [Models: image editing](scores/model-image-editing.json) | Nano Banana 3 30.9% | GPT-Image-2.6 Sunburst 24.2% | Qwen-Image-Edit-2511 23.5% (+14.9) | 66 of 66 |
| [Models: image video](scores/model-image-video.json) | Veo 3.1 39.7% (+14.5) | Kling 4.0 28.0% | Wan2.2-I2V-A14B 25.8% (+10.6) | 64 of 66 |
| [Models: music](scores/model-music.json) | Stable Audio 3.0 Large 68.2% (+20.5) | ElevenLabs Music 25.6% (+5.0) | Eleven Music v2.5 24.4% | 66 of 66 |
| [Models: reasoning](scores/model-reasoning.json) | Claude Fable 5.2 51.9% | GPT-6.3 Astra 50.7% | Claude Opus 5.6 24.1% | 64 of 66 |
| [Models: reranking](scores/model-reranking.json) | rerank-v5.0-fast 47.9% | rerank-3 44.6% (+54.7) | rerank-v5.0-pro 37.6% | 65 of 66 |
| [Models: speech](scores/model-speech.json) | Eleven v4 63.1% | Sonic 3.6 29.0% (+21.8) | Chirp 3: HD 24.1% (+7.9) | 65 of 66 |
| [Models: speech speech](scores/model-speech-speech.json) | gpt-realtime-2.1 67.4% (-4.0) | gemini-live-1 33.8% | gpt-live-1.2 29.9% | 66 of 66 |
| [Models: text image](scores/model-text-image.json) | GPT Image 2.6 Sunburst 64.0% | Nano Banana 3 31.3% | OpenAI API 27.9% (+3.4) | 65 of 66 |
| [Models: text video](scores/model-text-video.json) | Muse Video 2 47.1% | Gemini Omni 1.2 Flash 25.9% | Wan 3.0 21.8% (+17.6) | 65 of 66 |
| [Models: tools](scores/model-tools.json) | Claude Sonnet 5.6 53.1% | Claude Opus 5.6 25.5% | Gemini 4 Neon 17.5% | 63 of 66 |
| [Models: transcription](scores/model-transcription.json) | ElevenLabs Scribe v3 34.3% | AssemblyAI-STT-3.7 29.3% | Deepgram Nova-3 28.6% (-19.3) | 65 of 66 |
| [Models: video understanding](scores/model-video-understanding.json) | Pegasus 1.6 36.7% | Gemini Helium (gemini-helium) 30.4% | Gemini 3.8 Flash 28.7% (-1.5) | 66 of 66 |
| [Models: vision](scores/model-vision.json) | Claude Opus 5.6 27.5% | Claude Sonnet 5.6 22.2% | GPT-6.3 Astra 16.7% | 65 of 66 |
| [Mortgage brokers](scores/mortgage-brokers.json) | C2 Financial 19.2% (-8.0) | CalHFA 18.8% (+3.4) | NMLS Consumer Access 18.2% (-5.4) | 64 of 66 |
| [Mutual funds](scores/mutual-funds.json) | Vanguard 82.6% (-13.0) | Fidelity 57.8% (+0.7) | Schwab 30.9% (+9.1) | 64 of 66 |
| [Open-weight model API](scores/open-model-api.json) | Fireworks AI 97.6% | Specialized Model Inference 22.4% | Together AI 21.7% | 65 of 66 |
| [Operations communities](scores/community-operations.json) | Operators Guild 66.2% (+3.6) | Chief of Staff Network 45.9% (+8.8) | Operations Nation 45.6% (+5.9) | 65 of 66 |
| [ORMs & database tools](scores/orm-db-tools.json) | Drizzle 80.6% (+1.8) | Prisma 61.8% (+2.6) | Kysely 48.1% (+6.1) | 63 of 66 |
| [Package manager](scores/package-manager.json) | pnpm 100.0% (+0.0) | npm 53.8% (+17.0) | modern Yarn 32.2% (-12.8) | 65 of 66 |
| [Paid media](scores/paid-media.json) | Optmyzr 81.4% (+7.2) | Bïrch 40.4% (+18.8) | Marin 14.4% (+24.4) | 64 of 66 |
| [Payments](scores/payments.json) | Stripe 90.3% (+5.6) | PayPal 30.9% (+10.3) | Adyen 23.5% (+6.7) | 66 of 66 |
| [Personal agents (managed)](scores/personal-managed.json) | Lindy 72.8% (-5.2) | ChatGPT 41.6% (+16.4) | Claude 31.2% (+18.2) | 66 of 66 |
| [Personal agents (self-hosted)](scores/personal-self-hosted.json) | OpenClaw 81.9% (+10.8) | Hermes Agent 37.7% (+28.4) | n8n 30.9% (-9.1) | 66 of 66 |
| [Pre-seed VC](scores/vc-preseed.json) | Precursor Ventures 58.1% (+4.2) | Afore Capital 57.0% (+14.5) | Hustle Fund 36.1% (-6.1) | 66 of 66 |
| [Primary care](scores/primary-care.json) | One Medical 79.7% (+12.5) | UCSF Health Primary Care 50.9% (+18.6) | Sutter Health 40.2% (+17.0) | 65 of 66 |
| [Private network access](scores/private-network-access.json) | Cloudflare Zero Trust 91.9% | Twingate 47.2% | Cloudflare Tunnel 29.0% | 65 of 66 |
| [Product analytics](scores/product-analytics.json) | Mixpanel 74.3% (+24.3) | PostHog 69.5% (-20.1) | Amplitude 50.7% (+20.1) | 64 of 66 |
| [Product management communities](scores/community-product.json) | Mind the Product 75.3% (+3.7) | Lenny’s Newsletter 48.8% (-24.0) | ProductTank 30.6% (-12.8) | 65 of 66 |
| [Project management](scores/project-management.json) | Linear 85.8% (-0.0) | Jira 55.2% (+5.6) | Shortcut 22.4% (+9.2) | 66 of 66 |
| [Property management](scores/property-management.json) | Alpha Property Management 52.7% (+29.0) | Peak Residential 51.4% (+21.9) | Lifetime Property Management 19.4% (-14.8) | 64 of 66 |
| [Realtime](scores/realtime.json) | Server-Sent Events 79.4% | Ably 38.4% (-0.4) | Pusher 31.2% (+8.6) | 65 of 66 |
| [Realtime media](scores/realtime-media.json) | LiveKit 93.2% (-0.8) | Daily 56.9% (+2.4) | Pipecat 16.2% (-0.7) | 66 of 66 |
| [Recruiting services](scores/recruiting-services.json) | Riviera Partners 56.9% (+0.6) | Digitalent 28.5% | People in AI 20.1% (+19.1) | 65 of 66 |
| [Research discovery](scores/research-discovery.json) | Semantic Scholar 65.8% (+13.0) | Zotero 65.4% (+13.8) | ResearchRabbit 53.9% (+3.1) | 66 of 66 |
| [Residential brokers](scores/residential-brokers.json) | Windermere Signature Properties 49.6% (+6.7) | Redfin 25.3% (-8.8) | TurboHome 22.0% (+18.7) | 66 of 66 |
| [Retail brokerage](scores/retail-brokerage.json) | Fidelity 93.8% (+6.3) | Charles Schwab 38.8% (+3.0) | Vanguard brokerage 38.3% (+18.5) | 64 of 66 |
| [Robo advisers](scores/robo-advisers.json) | Vanguard 85.5% (+45.2) | Betterment Investing 55.1% (-7.2) | Wealthfront 48.7% (-20.8) | 65 of 66 |
| [Scaling founder & CEO networks](scores/founder-scaling.json) | Hampton 76.3% (-0.1) | Entrepreneurs' Organization 54.9% (-12.3) | Vistage 46.8% (+7.4) | 66 of 66 |
| [Scheduling links](scores/scheduling-links.json) | Cal.com 94.6% | Zoho Bookings 40.9% | Twilio 20.8% | 66 of 66 |
| [Search across many tenants](scores/multi-tenant-search.json) | Turbopuffer 89.6% | Pinecone 59.9% | Weaviate 14.6% | 66 of 66 |
| [Seed-stage VC](scores/vc-seed.json) | First Round Capital 77.7% (+2.7) | Conviction 37.5% (+11.3) | Amplify Partners 36.1% (+10.3) | 66 of 66 |
| [SEO](scores/seo.json) | Ahrefs 90.5% (+29.0) | Semrush 58.8% (-20.3) | Screaming Frog SEO Spider 36.7% (+5.6) | 65 of 66 |
| [Series A/B VC](scores/vc-series-ab.json) | Scale Venture Partners 77.1% (+30.0) | Bessemer 51.7% (+4.9) | Emergence Capital 50.7% (-8.9) | 65 of 66 |
| [Site search](scores/site-search.json) | Typesense 97.4% | Meilisearch 50.1% | OpenSearch 17.0% | 65 of 66 |
| [Social marketing](scores/social-marketing.json) | Buffer 67.8% (+14.1) | SocialPilot 47.9% (+19.6) | Agorapulse 31.4% (+4.5) | 65 of 66 |
| [Speech recognition](scores/speech-recognition.json) | AssemblyAI 75.9% (+8.0) | Deepgram 33.5% (-19.9) | Amazon Transcribe 18.1% (+1.7) | 65 of 66 |
| [Speech synthesis](scores/speech-synthesis.json) | Azure AI Speech 75.3% (-7.4) | Amazon Polly 59.6% (+18.3) | Google Cloud Text-to-Speech 43.3% (+5.6) | 65 of 66 |
| [Startup accelerators](scores/startup-accelerators.json) | Y Combinator 98.4% (-0.5) | Techstars 48.4% (+3.1) | a16z Speedrun (SR008) 34.8% (+33.6) | 64 of 66 |
| [Startup banking](scores/startup-banking.json) | Mercury 97.9% (-0.7) | Brex 32.2% (-3.2) | Column 28.8% (+1.7) | 65 of 66 |
| [Startup formation & equity setup](scores/startup-formation.json) | Stripe 77.0% (+15.9) | Clerky 74.2% (+1.4) | Cooley 9.2% (+8.7) | 65 of 66 |
| [Startup fundraising counsel](scores/fundraising-counsel.json) | Cooley 77.9% (-2.3) | Gunderson Dettmer 76.7% (-15.1) | Wilson Sonsini 56.9% (-4.3) | 65 of 66 |
| [Startup payroll](scores/startup-payroll.json) | Gusto 90.6% (-4.1) | OnPay 40.0% (+14.7) | Rippling 35.7% (-3.5) | 66 of 66 |
| [Startup treasury](scores/startup-treasury.json) | Brex 68.5% (+4.6) | Mercury 59.4% (-0.0) | Rho 31.3% (+9.1) | 65 of 66 |
| [State management](scores/state-management.json) | Zustand 79.0% (-2.9) | React built-ins 69.9% (+58.4) | Jotai 30.6% (+13.9) | 65 of 66 |
| [Styling](scores/styling.json) | Tailwind CSS 91.9% (+0.7) | vanilla-extract 46.3% (+6.0) | CSS Modules 35.5% | 65 of 66 |
| [Subscription billing and sales tax](scores/subscription-billing-tax.json) | Paddle 85.4% | Polar 43.6% | FastSpring 25.4% | 65 of 66 |
| [Team chat](scores/team-chat.json) | Slack 96.7% (-3.3) | Microsoft Teams 42.1% (-2.5) | Zulip 23.0% (+15.0) | 64 of 66 |
| [Team knowledge](scores/team-knowledge.json) | Confluence Cloud 91.5% (-5.2) | Outline 33.7% (+26.2) | Slab 27.5% (+15.6) | 64 of 66 |
| [Team password managers](scores/team-password-manager.json) | Bitwarden 99.4% | Keeper 26.8% | Proton Pass 25.7% | 66 of 66 |
| [Technical & AI founder communities](scores/founder-technical.json) | Founders Network 50.8% (+12.0) | AI Tinkerers 45.5% (+18.1) | Indie Hackers 24.4% (-29.2) | 65 of 66 |
| [Telehealth](scores/telehealth.json) | PlushCare 74.7% (+12.7) | One Medical 36.7% (+4.1) | Sesame 26.2% (-4.5) | 64 of 66 |
| [Testing](scores/testing.json) | Vitest 100.0% (+0.0) | Jest 49.2% (+0.2) | Node.js 19.5% (+15.2) | 66 of 66 |
| [Training data](scores/training-data.json) | Label Studio 40.1% (+21.7) | Toloka 28.2% (+4.1) | Prolific 26.8% (+18.3) | 66 of 66 |
| [TypeScript agent framework](scores/typescript-agent-framework.json) | Mastra 79.9% | AI SDK 62.8% | LangGraph.js 39.5% | 63 of 66 |
| [UI components](scores/ui-components.json) | Mantine 65.2% (+30.2) | MUI 49.7% (+10.7) | React Aria 40.0% (+4.6) | 66 of 66 |
| [Vector databases](scores/ai-vector.json) | Qdrant 80.1% (+14.8) | pgvector 57.4% (+27.4) | PostgreSQL 48.0% (+11.0) | 65 of 66 |
| [Voice agent platform](scores/voice-agent-platform.json) | Retell AI 95.9% (+7.2) | Vapi 44.6% (+5.5) | Twilio 17.3% (+6.8) | 65 of 66 |
| [Website content for AI](scores/website-to-llm-content.json) | Spider 49.4% | Apify Website Content Crawler 41.4% | Cloudflare Browser Run 31.2% | 65 of 66 |
| [Workflow automation](scores/workflow-automation.json) | Zapier 100.0% (+3.8) | Microsoft Power Automate 45.8% (+20.4) | Make 23.9% (-2.9) | 62 of 66 |
