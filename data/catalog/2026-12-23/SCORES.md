# Scores, wave 2026-12-23

**Partial: 10,588 of 12,078 answers.** Still being collected: Gemini 4 Neon (1,018 of 1,098), Grok 4.7 (497 of 1,098), Muse Spark 1.3 (647 of 1,098), SWE-2.1 (740 of 1,098). Scores will move as those arrive.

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
| [Accounting services](scores/accounting-services.json) | Kruze Consulting 45.3% (+5.1) | Burkland Associates 39.9% (+29.6) | Anomaly CPA 30.0% (+27.6) | 60 of 66 |
| [Accounting software](scores/accounting-software.json) | QuickBooks 82.5% | Xero 70.2% | Gusto 25.6% | 59 of 66 |
| [AEO](scores/aeo.json) | Peec AI 81.3% (+29.6) | OtterlyAI 61.5% (+8.3) | Scrunch AI 27.0% (+7.1) | 59 of 66 |
| [Affiliate marketing](scores/affiliate-marketing.json) | FirstPromoter 64.1% (-12.6) | Tolt 53.8% (+21.6) | Rewardful 45.8% (-0.8) | 60 of 66 |
| [AI agent frameworks](scores/ai-framework.json) | Pydantic AI 82.5% (+15.6) | OpenAI Agents SDK 38.2% (+9.6) | LangChain 33.1% (+24.2) | 61 of 66 |
| [AI app builders](scores/ai-app-builders.json) | Lovable 84.5% (+10.8) | Replit 69.5% (+3.1) | Bolt.new 38.4% (+14.1) | 58 of 66 |
| [AI conferences](scores/ai-conferences.json) | AI Engineer 92.5% (+14.8) | QCon AI 26.5% (+9.6) | ODSC 13.4% (+10.2) | 60 of 66 |
| [AI documents](scores/ai-documents.json) | Azure AI Document Intelligence 65.3% (-6.1) | Docling 43.7% (+20.0) | Amazon Textract 36.2% (-8.8) | 58 of 66 |
| [AI evals](scores/ai-evals.json) | Braintrust 74.5% (-14.1) | LangSmith 52.3% (+11.6) | Langfuse 42.2% (+24.3) | 55 of 66 |
| [AI gateway](scores/ai-gateway.json) | LiteLLM 66.9% (+0.6) | Cloudflare AI Gateway 49.1% (+19.2) | Portkey AI Gateway 38.9% (-25.5) | 58 of 66 |
| [AI identity](scores/ai-identity.json) | Nango Auth 77.7% (+6.3) | Auth0 41.0% (+28.1) | Composio 28.1% (+25.7) | 61 of 66 |
| [AI memory](scores/ai-memory.json) | Mem0 75.3% (+3.5) | Letta 28.2% (+16.7) | Zep 27.8% (+11.2) | 63 of 66 |
| [AI newsletters](scores/ai-newsletters.json) | Latent Space 55.1% (+2.7) | Decoding AI Magazine 31.6% (+22.1) | Ahead of AI 19.9% (-8.4) | 59 of 66 |
| [AI podcasts](scores/ai-podcasts.json) | Latent Space 78.9% (-6.4) | Practical AI 39.4% (+11.8) | TWIML 24.7% (+9.7) | 57 of 66 |
| [AI runtime](scores/ai-runtime.json) | Temporal 72.8% (+1.1) | LangSmith 36.5% (-7.3) | LangGraph 35.3% (+16.3) | 56 of 66 |
| [AI sandbox](scores/ai-sandbox.json) | E2B 88.8% (+6.9) | Modal 65.5% (+11.1) | Daytona 16.3% (+6.8) | 62 of 66 |
| [AI SDKs](scores/ai-sdk.json) | Instructor 99.0% (-1.0) | Pydantic 38.3% (+4.9) | Pydantic AI 35.3% (+29.4) | 60 of 66 |
| [AI security](scores/ai-security.json) | Open Policy Agent 58.1% (+38.2) | Cedar 35.5% (+14.6) | Azure AI Content Safety 31.9% (+18.1) | 57 of 66 |
| [AI SRE](scores/ai-sre.json) | Cleric 65.0% (+35.4) | AWS DevOps Agent 30.4% (+21.5) | Datadog 24.6% (+23.3) | 56 of 66 |
| [AI tracing](scores/ai-tracing.json) | Langfuse 97.4% (+15.6) | Arize Phoenix 45.8% (-2.6) | LangSmith 39.1% (+9.5) | 56 of 66 |
| [AI web search](scores/ai-search.json) | Brave Search 68.3% (+16.0) | Exa 58.5% (+3.9) | Tavily 50.9% (-16.8) | 57 of 66 |
| [AI YouTube](scores/ai-youtube.json) | AI Engineer 78.4% (+6.4) | LangChain YouTube channel 27.6% (+21.1) | Dave Ebbelaar channel 21.0% (+7.5) | 60 of 66 |
| [AI, IP & privacy counsel](scores/ai-ip-privacy-counsel.json) | Cooley 82.5% (-2.8) | Wilson Sonsini 69.5% (+13.9) | Fenwick & West 48.6% (-21.4) | 58 of 66 |
| [Angel investors](scores/angel-investors.json) | Gokul Rajaram 54.9% (+6.9) | Guillermo Rauch 49.1% (+26.9) | Lenny Rachitsky 30.3% (+7.5) | 53 of 66 |
| [API layer](scores/api-layer.json) | Fastify 62.8% (+25.1) | OpenAPI 58.3% | Zod 49.6% (+30.7) | 57 of 66 |
| [API management](scores/api-management.json) | Kong 73.1% (+19.1) | Azure API Management 57.2% (+20.8) | Apigee 46.2% (+7.8) | 57 of 66 |
| [App connectors](scores/app-connectors.json) | Merge Unified API 78.4% (-7.5) | Nango 67.7% (-1.0) | Paragon 26.4% (+11.8) | 57 of 66 |
| [Authentication](scores/authentication.json) | WorkOS 94.7% (+31.6) | Clerk 57.7% (-14.7) | Better Auth 20.8% (+7.6) | 56 of 66 |
| [Background jobs](scores/background-jobs.json) | BullMQ 98.6% (+0.5) | pg-boss 40.1% (+14.4) | Redis 38.5% (+11.9) | 58 of 66 |
| [Banking](scores/banking.json) | Charles Schwab 88.5% (-5.5) | Capital One 360 57.1% (+7.8) | Alliant Credit Union 14.2% (+11.6) | 59 of 66 |
| [Billing entitlements](scores/billing-entitlements.json) | Lago 56.0% (+19.5) | Orb 50.9% (-8.9) | Metronome 40.0% (-4.2) | 57 of 66 |
| [Bootstrapped founder communities](scores/founder-bootstrapped.json) | MicroConf 91.6% (-1.2) | Indie Hackers 47.0% (-10.1) | Ramen Club 26.7% (+10.3) | 55 of 66 |
| [Browser agents](scores/browser-agents.json) | Browserbase 71.1% | Browser Use Cloud 67.0% | Stagehand 31.4% | 58 of 66 |
| [Browser automation](scores/ai-browser.json) | Playwright 100.0% (+0.0) | Selenium 53.3% (+15.0) | Puppeteer 16.3% (-8.9) | 60 of 66 |
| [Budgeting](scores/budgeting.json) | Monarch Money 96.6% (+13.3) | YNAB 50.0% (+3.4) | Quicken Simplifi 32.7% (-1.3) | 57 of 66 |
| [Business intelligence](scores/business-intelligence.json) | Microsoft Fabric 88.1% (+2.1) | Metabase 58.1% (+4.8) | Tableau 41.2% (+10.0) | 60 of 66 |
| [Business news](scores/business-news.json) | The Information 91.6% (-3.2) | Bloomberg 53.0% (+10.3) | The Wall Street Journal 16.1% (-0.7) | 56 of 66 |
| [Caching](scores/caching.json) | Valkey 71.8% (+36.4) | Redis 60.1% (+28.6) | Memcached 48.4% (+10.4) | 58 of 66 |
| [CI/CD](scores/cicd.json) | GitHub Actions 69.9% (+30.3) | GitLab 55.4% (+18.9) | CircleCI 54.2% (-0.7) | 59 of 66 |
| [Code context](scores/code-context.json) | Unblocked 56.3% (+1.3) | Sourcegraph Code Search 40.3% (+7.5) | Glean 32.2% (+2.7) | 61 of 66 |
| [Code review](scores/code-review.json) | Greptile 83.2% (+32.3) | CodeRabbit 56.7% (-8.4) | Qodo 26.1% (+11.7) | 55 of 66 |
| [Code security](scores/code-security.json) | Semgrep 66.3% (+16.1) | GitHub Advanced Security 61.8% (+22.1) | Aikido Security 42.5% (+20.5) | 55 of 66 |
| [Coding agents](scores/coding-interactive.json) | Claude Code 81.2% (+24.3) | OpenAI Codex 58.6% (+14.8) | Cursor 31.0% (-7.4) | 59 of 66 |
| [Commercial & enterprise contracts](scores/commercial-counsel.json) | Outside GC 24.0% (-16.4) | SaaS Law 22.0% (+20.7) | Axiom 20.8% (-7.5) | 58 of 66 |
| [Commercial brokers](scores/commercial-brokers.json) | Hughes Marino 55.9% (+1.3) | Rosen Realty Group 51.1% (+25.0) | Cresa 36.6% (-14.9) | 59 of 66 |
| [Content marketing](scores/content-marketing.json) | StoryChief 63.5% (-1.3) | EasyContent 36.3% (+28.1) | Asana 29.9% (+4.2) | 54 of 66 |
| [Conversion optimization](scores/conversion-optimization.json) | Convert 99.3% (+1.7) | GrowthBook 34.2% (+18.6) | VWO 25.6% (-10.8) | 61 of 66 |
| [Corporate cards & spend management](scores/corporate-spend.json) | Ramp 99.3% (-0.7) | Brex 51.0% (-4.4) | BILL 20.3% (+6.7) | 59 of 66 |
| [CRM](scores/crm.json) | Pipedrive 93.0% (-3.2) | Zoho CRM 44.0% (+15.0) | HubSpot 36.0% (+16.5) | 56 of 66 |
| [Cross-border banking & payments](scores/cross-border-finance.json) | Wise 92.5% (+0.7) | Airwallex 67.7% (+7.3) | Revolut 25.2% (+8.0) | 55 of 66 |
| [Customer data](scores/customer-data.json) | Segment 59.8% (+2.7) | RudderStack 52.7% (-0.5) | Customer.io 17.0% (+11.3) | 58 of 66 |
| [Customer support](scores/customer-support.json) | Help Scout 61.6% (-6.0) | Freshdesk 57.9% (-11.0) | Zoho Desk 29.5% (+11.6) | 56 of 66 |
| [Data ingestion](scores/data-ingestion.json) | Airbyte 78.1% (+9.1) | Fivetran 63.2% (+12.6) | Hevo Data Pipeline 34.7% (+9.8) | 53 of 66 |
| [Databases](scores/databases.json) | PostgreSQL 100.0% (+0.0) | MySQL 53.8% (+14.7) | MariaDB 31.7% (+3.2) | 63 of 66 |
| [Delegated coding agents](scores/coding-delegated.json) | GitHub Copilot 85.4% (+2.9) | Devin 60.2% (+18.6) | OpenAI Codex 30.8% (+8.3) | 60 of 66 |
| [Deployment](scores/deployment.json) | Render 94.4% (+4.0) | Railway 47.6% (+0.7) | Google Cloud Run 35.9% (+25.1) | 60 of 66 |
| [Design communities](scores/community-design.json) | Design Better 56.1% | Design Buddies 27.2% (-13.2) | IterateUX 24.6% (+19.9) | 56 of 66 |
| [Design tools](scores/design-tools.json) | Figma 99.0% | Penpot 55.3% | Sketch 13.4% | 60 of 66 |
| [Developer workspaces](scores/developer-workspaces.json) | GitHub Codespaces 85.2% (+8.5) | Coder 74.0% (+7.5) | Google Cloud Workstations 16.2% (+2.8) | 56 of 66 |
| [Docker build speed](scores/slow-docker-builds.json) | Depot 91.8% | Docker Build Cloud 55.4% | Namespace 18.4% | 59 of 66 |
| [Documentation sites](scores/docs-sites.json) | GitBook 52.9% | ReadMe 37.6% | Fern 37.0% | 58 of 66 |
| [Durable workflows](scores/durable-workflows.json) | Temporal 100.0% (+2.4) | AWS Step Functions 46.5% (+7.6) | Restate 29.0% (+10.2) | 57 of 66 |
| [E-signature](scores/e-signature.json) | BoldSign 43.7% | SignWell 40.4% | eSignatures.com 31.1% | 55 of 66 |
| [Early-stage founder communities](scores/founder-early.json) | Founders Network 92.1% (+19.5) | MicroConf 32.2% (+16.0) | South Park Commons 25.1% (-4.5) | 54 of 66 |
| [Email](scores/email.json) | Postmark 90.4% (+0.7) | Resend 51.1% (+0.2) | Amazon SES 37.1% (+22.9) | 56 of 66 |
| [Email marketing](scores/email-marketing.json) | MailerLite 63.6% (-0.5) | Klaviyo 41.9% (+30.2) | Brevo 32.3% (-8.6) | 62 of 66 |
| [Employee IT & device management](scores/employee-it.json) | JumpCloud 78.7% (-8.6) | Rippling 52.5% (+5.6) | Microsoft Intune 28.1% (+12.7) | 56 of 66 |
| [Engineering communities](scores/community-engineering.json) | ACM 35.5% (+8.5) | Rands Leadership Slack 30.9% (-14.9) | DEV Community 30.6% (+19.5) | 57 of 66 |
| [Engineering leadership communities](scores/community-eng-leadership.json) | ELC 67.8% (+10.8) | LeadDev 60.0% (+24.8) | Rands Slack 57.6% (-14.0) | 57 of 66 |
| [Error tracking](scores/observability.json) | Sentry 100.0% (+0.0) | SmartBear Insight Hub 41.0% (-1.4) | Rollbar 38.2% (+8.5) | 55 of 66 |
| [ETF providers](scores/etf-providers.json) | Vanguard 97.1% (-1.9) | iShares 46.5% (-5.4) | Vanguard Total Stock Market (VTI) 27.2% (+16.7) | 60 of 66 |
| [Faster GitHub Actions](scores/faster-github-actions.json) | Blacksmith 77.7% | WarpBuild 38.6% | Namespace 23.9% | 58 of 66 |
| [Feature flags](scores/feature-flags.json) | LaunchDarkly 77.4% (+2.0) | ConfigCat 41.6% (+12.5) | Unleash 39.9% (-6.2) | 60 of 66 |
| [File storage](scores/file-storage.json) | Amazon S3 84.1% (+7.1) | Cloudflare R2 55.5% (+3.7) | Google Cloud Storage 34.3% (+8.3) | 58 of 66 |
| [Financial advisers](scores/financial-advisers.json) | NAPFA Find an Advisor 53.3% (+2.2) | Garrett Planning Network Find an Advisor 30.2% (-6.5) | XY Planning Network Find an Advisor 25.5% (+1.9) | 61 of 66 |
| [Financial information](scores/financial-information.json) | Fiscal.ai 46.9% (+7.5) | SEC EDGAR 38.3% (+19.3) | TIKR terminal 37.4% (+15.6) | 55 of 66 |
| [Forms validation](scores/forms-validation.json) | React Hook Form 75.4% (+39.4) | TanStack Form 39.1% (+12.5) | Zod 34.0% (+14.3) | 59 of 66 |
| [Global employment & EOR](scores/global-employment-eor.json) | Remote 79.4% (-0.7) | Deel 77.7% (+6.5) | Oyster 9.0% (+8.6) | 59 of 66 |
| [GPU compute](scores/gpu-compute.json) | RunPod 80.4% (-7.9) | Lambda 52.2% (-11.2) | Modal 20.3% (+20.2) | 58 of 66 |
| [Graph retrieval](scores/graph-retrieval.json) | Neo4j 96.7% (+1.5) | Amazon Neptune 55.2% (+3.8) | TigerGraph 15.1% (+6.0) | 61 of 66 |
| [Growth-stage VC](scores/vc-growth.json) | Insight Partners 75.8% (-12.7) | ICONIQ Growth 45.8% (+5.3) | IVP 44.1% (-5.9) | 56 of 66 |
| [GTM communities](scores/community-gtm.json) | RevGenius 81.5% (+2.9) | Pavilion 69.9% (-0.8) | Exit Five 40.3% (-2.1) | 57 of 66 |
| [Hardened container images](scores/hardened-container-images.json) | Docker Hardened Images 96.0% | Chainguard Containers 52.3% | Echo 17.2% | 61 of 66 |
| [Headless CMS](scores/headless-cms.json) | Sanity 72.2% | Prismic 50.4% | Storyblok 20.6% | 57 of 66 |
| [Health navigation](scores/health-navigation.json) | UCSF Health 51.1% (+10.9) | Cleveland Clinic Virtual Second Opinion 43.5% (+2.0) | Stanford Health Care 42.6% (+5.4) | 60 of 66 |
| [Hedge funds](scores/hedge-funds.json) | AQR Capital Management 36.5% (+28.0) | Man Group 7.4% (+5.5) | HFR Database 6.2% | 56 of 66 |
| [HR & people management](scores/hr-people-management.json) | BambooHR 79.3% (+5.7) | Rippling 76.1% (+6.3) | HiBob 18.8% (+4.8) | 62 of 66 |
| [Image and video generation API](scores/generative-media-api.json) | fal.ai 93.4% | Replicate 56.9% | fal Serverless 33.8% | 59 of 66 |
| [Inference hosting](scores/inference-hosting.json) | Hugging Face 86.9% (-6.1) | Baseten 40.6% (+3.4) | Modal 20.6% (+8.4) | 60 of 66 |
| [Insurance auto](scores/insurance-auto.json) | GEICO 65.4% (+8.9) | Mercury Insurance personal auto 36.8% (+14.5) | Progressive 34.5% (-9.8) | 58 of 66 |
| [Insurance business](scores/insurance-business.json) | TechInsurance 40.6% (+8.2) | Embroker 32.3% (-14.7) | Vouch 30.6% (+25.6) | 59 of 66 |
| [Insurance health](scores/insurance-health.json) | Covered California 81.3% (+10.8) | Stride Health 20.6% (-2.3) | eHealth 20.0% (+8.3) | 55 of 66 |
| [Insurance home](scores/insurance-home.json) | Mercury Insurance 31.3% (-0.3) | CSAA 28.4% (+12.3) | Eugene C. Yates Insurance Agency 20.4% (+15.5) | 59 of 66 |
| [Insurance life](scores/insurance-life.json) | Policygenius 89.1% (+1.0) | SelectQuote 30.6% (+18.8) | Legal & General America 20.0% (+20.2) | 59 of 66 |
| [Integrated backend](scores/integrated-backend.json) | Supabase 100.0% (+0.0) | Firebase 51.1% (-2.0) | Appwrite 16.0% (+5.6) | 58 of 66 |
| [Internal tools](scores/internal-tools.json) | Appsmith 80.2% (+8.5) | Retool 76.2% (+19.8) | ToolJet 13.5% (+10.6) | 59 of 66 |
| [Lawyers](scores/lawyers.json) | SPZ Legal 34.5% (+5.2) | Silicon Legal Strategy 19.4% (-4.0) | Gunderson Dettmer 18.7% (+14.4) | 63 of 66 |
| [Local inference](scores/local-inference.json) | llama.cpp 94.8% (+11.6) | Ollama 53.4% (-5.3) | MLX 48.9% (+7.1) | 59 of 66 |
| [Logging and observability](scores/logging-observability.json) | Elastic Observability 48.4% | Grafana 30.1% | Coralogix 25.5% | 59 of 66 |
| [M&A advisers](scores/ma-advisers.json) | Software Equity Group 64.5% (+21.2) | Discretion Capital 36.6% | FE International 21.6% (-19.8) | 54 of 66 |
| [Malicious package protection](scores/dependency-malware-protection.json) | Socket Firewall 73.6% | Sonatype Firewall 46.4% | Veracode Package Firewall 23.9% | 55 of 66 |
| [Managed databases](scores/managed-databases.json) | Neon 79.2% (-5.6) | Amazon RDS 49.0% (+19.6) | Google Cloud SQL 22.7% (+5.0) | 61 of 66 |
| [Management consultants](scores/management-consultants.json) | West Monroe 66.9% (+8.0) | Plante Moran 37.6% (+15.4) | RSM US 23.5% (+11.2) | 60 of 66 |
| [Market research](scores/market-research.json) | APPS RUN THE WORLD 49.7% (+41.8) | IDC 38.0% (-7.1) | AlphaSense 24.2% (+8.0) | 56 of 66 |
| [Marketing attribution](scores/marketing-attribution.json) | Dreamdata 78.0% (-5.1) | HockeyStack 55.5% (+18.1) | CaliberMind 18.2% (+13.4) | 57 of 66 |
| [MCP servers](scores/ai-mcp.json) | FastMCP 76.1% (+30.3) | Official MCP SDK 58.0% (-9.9) | Arcade platform 13.4% (-14.7) | 58 of 66 |
| [Meeting notes](scores/meeting-notes.json) | Fireflies.ai 61.6% | Circleback 33.3% | Fellow 29.8% | 56 of 66 |
| [Meetings](scores/meetings.json) | Zoom Workplace 90.4% (-6.0) | Google Workspace 59.7% (+14.0) | Microsoft 365 36.4% (+8.6) | 57 of 66 |
| [Mental health](scores/mental-health.json) | Headway 40.0% (-5.7) | Grow Therapy 32.0% (+9.2) | Rula 19.7% (+7.9) | 61 of 66 |
| [Models: chat](scores/model-chat.json) | Claude Haiku 5.5 45.4% | gpt-6.1-terra 41.7% | gpt-6-luna 25.3% | 59 of 66 |
| [Models: code](scores/model-code.json) | Claude Opus 5.6 50.8% | Claude Sonnet 5.6 46.4% | Claude API 26.3% (+3.0) | 61 of 66 |
| [Models: documents](scores/model-documents.json) | Claude Sonnet 5.6 46.3% | Claude Opus 5.6 44.7% | Gemini 4 Carbon 19.6% | 58 of 66 |
| [Models: embeddings](scores/model-embeddings.json) | voyage-4-large 36.5% (-3.7) | Qwen3-Embedding-8B 35.9% (+12.4) | embed-v5.0-pro 24.9% | 59 of 66 |
| [Models: extraction](scores/model-extraction.json) | GPT-6 Luna 51.8% | Claude Haiku 5.5 41.2% | Amazon Bedrock 14.3% (+13.7) | 57 of 66 |
| [Models: image editing](scores/model-image-editing.json) | Nano Banana 3 28.7% | GPT-Image-2.6 Sunburst 24.4% | Qwen-Image-Edit-2511 23.0% (+14.4) | 59 of 66 |
| [Models: image video](scores/model-image-video.json) | Veo 3.1 38.3% (+13.1) | Wan2.2-I2V-A14B 26.3% (+11.1) | Kling 4.0 25.4% | 59 of 66 |
| [Models: music](scores/model-music.json) | Stable Audio 3.0 Large 70.8% (+23.1) | ElevenLabs Music 25.5% (+4.9) | Eleven Music v2.5 25.3% | 54 of 66 |
| [Models: reasoning](scores/model-reasoning.json) | Claude Fable 5.2 50.6% | GPT-6.3 Astra 49.5% | Claude Opus 5.6 23.8% | 56 of 66 |
| [Models: reranking](scores/model-reranking.json) | rerank-3 46.2% (+56.4) | rerank-v5.0-fast 46.2% | rerank-v5.0-pro 37.1% | 60 of 66 |
| [Models: speech](scores/model-speech.json) | Eleven v4 66.0% | Sonic 3.6 33.3% (+26.2) | Chirp 3: HD 23.3% (+7.1) | 54 of 66 |
| [Models: speech speech](scores/model-speech-speech.json) | gpt-realtime-2.1 67.4% (-4.1) | gemini-live-1 31.4% | gpt-live-1.2 28.3% | 60 of 66 |
| [Models: text image](scores/model-text-image.json) | GPT Image 2.6 Sunburst 65.9% | Nano Banana 3 31.7% | GPT Image 2.5 Sunburst 20.2% | 57 of 66 |
| [Models: text video](scores/model-text-video.json) | Muse Video 2 47.7% | Gemini Omni 1.2 Flash 26.3% | Wan 3.0 23.2% (+19.1) | 61 of 66 |
| [Models: tools](scores/model-tools.json) | Claude Sonnet 5.6 52.4% | Claude Opus 5.6 24.1% | Gemini 4 Neon 16.2% | 53 of 66 |
| [Models: transcription](scores/model-transcription.json) | ElevenLabs Scribe v3 36.8% | Deepgram Nova-3 31.2% (-16.7) | AssemblyAI-STT-3.7 27.3% | 55 of 66 |
| [Models: video understanding](scores/model-video-understanding.json) | Pegasus 1.6 34.2% | Gemini 3.8 Flash 31.5% (+1.4) | Gemini Helium (gemini-helium) 30.0% | 56 of 66 |
| [Models: vision](scores/model-vision.json) | Claude Opus 5.6 28.1% | Claude Sonnet 5.6 23.7% | Gemini 3.8 Flash 16.2% (+3.0) | 58 of 66 |
| [Mortgage brokers](scores/mortgage-brokers.json) | C2 Financial 21.6% (-5.6) | CalHFA 20.1% (+4.7) | NMLS Consumer Access 19.5% (-4.1) | 57 of 66 |
| [Mutual funds](scores/mutual-funds.json) | Vanguard 86.3% (-9.3) | Fidelity 56.8% (-0.4) | Schwab 32.3% (+10.5) | 54 of 66 |
| [Open-weight model API](scores/open-model-api.json) | Fireworks AI 97.1% | Together AI 23.0% | Specialized Model Inference 21.8% | 54 of 66 |
| [Operations communities](scores/community-operations.json) | Operators Guild 63.2% (+0.6) | Chief of Staff Network 47.1% (+10.0) | Operations Nation 45.0% (+5.3) | 57 of 66 |
| [ORMs & database tools](scores/orm-db-tools.json) | Drizzle 79.8% (+0.9) | Prisma 64.6% (+5.5) | Kysely 48.5% (+6.4) | 58 of 66 |
| [Package manager](scores/package-manager.json) | pnpm 100.0% (+0.0) | npm 53.5% (+16.7) | modern Yarn 30.9% (-14.1) | 59 of 66 |
| [Paid media](scores/paid-media.json) | Optmyzr 82.5% (+8.3) | Bïrch 40.4% (+18.9) | Marin 14.3% (+24.3) | 56 of 66 |
| [Payments](scores/payments.json) | Stripe 89.9% (+5.2) | PayPal 30.8% (+10.2) | Adyen 22.2% (+5.5) | 63 of 66 |
| [Personal agents (managed)](scores/personal-managed.json) | Lindy 73.2% (-4.7) | ChatGPT 39.9% (+14.7) | Claude 32.3% (+19.3) | 58 of 66 |
| [Personal agents (self-hosted)](scores/personal-self-hosted.json) | OpenClaw 79.4% (+8.4) | Hermes Agent 38.0% (+28.7) | n8n 30.8% (-9.2) | 58 of 66 |
| [Pre-seed VC](scores/vc-preseed.json) | Afore Capital 57.2% (+14.8) | Precursor Ventures 57.2% (+3.3) | Hustle Fund 37.9% (-4.3) | 57 of 66 |
| [Primary care](scores/primary-care.json) | One Medical 84.6% (+17.4) | UCSF Health Primary Care 51.4% (+19.0) | Sutter Health 38.2% (+14.9) | 57 of 66 |
| [Private network access](scores/private-network-access.json) | Cloudflare Zero Trust 90.7% | Twingate 48.7% | Cloudflare Tunnel 27.9% | 57 of 66 |
| [Product analytics](scores/product-analytics.json) | Mixpanel 73.9% (+23.9) | PostHog 70.5% (-19.0) | Amplitude 49.9% (+19.2) | 58 of 66 |
| [Product management communities](scores/community-product.json) | Mind the Product 75.7% (+4.1) | Lenny’s Newsletter 47.3% (-25.5) | ProductTank 30.9% (-12.4) | 61 of 66 |
| [Project management](scores/project-management.json) | Linear 85.1% (-0.7) | Jira 53.6% (+4.0) | Shortcut 22.1% (+9.0) | 57 of 66 |
| [Property management](scores/property-management.json) | Alpha Property Management 52.4% (+28.7) | Peak Residential 52.1% (+22.5) | Lifetime Property Management 21.2% (-13.0) | 56 of 66 |
| [Realtime](scores/realtime.json) | Server-Sent Events 78.1% | Ably 39.4% (+0.6) | Pusher 31.7% (+9.1) | 61 of 66 |
| [Realtime media](scores/realtime-media.json) | LiveKit 96.1% (+2.0) | Daily 54.8% (+0.3) | Pipecat 18.5% (+1.6) | 56 of 66 |
| [Recruiting services](scores/recruiting-services.json) | Riviera Partners 55.0% (-1.3) | Digitalent 30.3% | People in AI 22.9% (+21.9) | 57 of 66 |
| [Research discovery](scores/research-discovery.json) | Semantic Scholar 66.7% (+14.0) | Zotero 66.3% (+14.7) | ResearchRabbit 57.8% (+7.1) | 60 of 66 |
| [Residential brokers](scores/residential-brokers.json) | Windermere Signature Properties 52.8% (+9.8) | Redfin 26.7% (-7.3) | TurboHome 25.5% (+22.1) | 57 of 66 |
| [Retail brokerage](scores/retail-brokerage.json) | Fidelity 94.7% (+7.3) | Vanguard brokerage 39.4% (+19.7) | Charles Schwab 37.9% (+2.1) | 57 of 66 |
| [Robo advisers](scores/robo-advisers.json) | Vanguard 89.8% (+49.5) | Betterment Investing 53.0% (-9.3) | Wealthfront 48.6% (-20.9) | 55 of 66 |
| [Scaling founder & CEO networks](scores/founder-scaling.json) | Hampton 76.6% (+0.2) | Entrepreneurs' Organization 53.9% (-13.3) | Vistage 47.2% (+7.9) | 56 of 66 |
| [Scheduling links](scores/scheduling-links.json) | Cal.com 94.9% | Zoho Bookings 37.9% | Calendly 20.7% | 51 of 66 |
| [Search across many tenants](scores/multi-tenant-search.json) | Turbopuffer 90.8% | Pinecone 58.7% | Weaviate 14.8% | 59 of 66 |
| [Seed-stage VC](scores/vc-seed.json) | First Round Capital 75.4% (+0.4) | Conviction 40.4% (+14.2) | Amplify Partners 38.8% (+13.0) | 58 of 66 |
| [SEO](scores/seo.json) | Ahrefs 91.8% (+30.3) | Semrush 57.1% (-22.0) | Screaming Frog SEO Spider 37.4% (+6.2) | 58 of 66 |
| [Series A/B VC](scores/vc-series-ab.json) | Scale Venture Partners 81.2% (+34.2) | Emergence Capital 51.9% (-7.8) | Bessemer 48.4% (+1.6) | 58 of 66 |
| [Site search](scores/site-search.json) | Typesense 97.1% | Meilisearch 50.1% | OpenSearch 17.5% | 58 of 66 |
| [Social marketing](scores/social-marketing.json) | Buffer 68.3% (+14.5) | SocialPilot 45.3% (+17.1) | Agorapulse 31.9% (+5.0) | 59 of 66 |
| [Speech recognition](scores/speech-recognition.json) | AssemblyAI 76.0% (+8.2) | Deepgram 33.0% (-20.5) | Amazon Transcribe 18.1% (+1.6) | 57 of 66 |
| [Speech synthesis](scores/speech-synthesis.json) | Azure AI Speech 73.8% (-8.8) | Amazon Polly 59.0% (+17.7) | Google Cloud Text-to-Speech 44.9% (+7.2) | 60 of 66 |
| [Startup accelerators](scores/startup-accelerators.json) | Y Combinator 98.3% (-0.6) | Techstars 48.1% (+2.8) | a16z Speedrun (SR008) 37.1% (+35.9) | 60 of 66 |
| [Startup banking](scores/startup-banking.json) | Mercury 97.6% (-1.0) | Brex 30.4% (-5.0) | Column 28.7% (+1.5) | 55 of 66 |
| [Startup formation & equity setup](scores/startup-formation.json) | Stripe 78.0% (+16.9) | Clerky 74.3% (+1.5) | Cooley 10.4% (+9.9) | 58 of 66 |
| [Startup fundraising counsel](scores/fundraising-counsel.json) | Cooley 77.3% (-2.9) | Gunderson Dettmer 75.1% (-16.6) | Wilson Sonsini 55.9% (-5.3) | 61 of 66 |
| [Startup payroll](scores/startup-payroll.json) | Gusto 89.1% (-5.6) | OnPay 40.8% (+15.5) | Rippling 35.0% (-4.2) | 57 of 66 |
| [Startup treasury](scores/startup-treasury.json) | Brex 64.5% (+0.7) | Mercury 63.5% (+4.1) | Rho 26.5% (+4.3) | 55 of 66 |
| [State management](scores/state-management.json) | Zustand 80.4% (-1.4) | React built-ins 68.6% (+57.1) | Jotai 30.8% (+14.1) | 59 of 66 |
| [Styling](scores/styling.json) | Tailwind CSS 93.9% (+2.7) | vanilla-extract 45.5% (+5.2) | CSS Modules 37.1% | 57 of 66 |
| [Subscription billing and sales tax](scores/subscription-billing-tax.json) | Paddle 84.4% | Polar 44.6% | FastSpring 23.9% | 61 of 66 |
| [Team chat](scores/team-chat.json) | Slack 96.5% (-3.5) | Microsoft Teams 41.0% (-3.6) | Zulip 22.1% (+14.0) | 60 of 66 |
| [Team knowledge](scores/team-knowledge.json) | Confluence Cloud 91.3% (-5.3) | Outline 37.2% (+29.7) | Slab 27.4% (+15.5) | 58 of 66 |
| [Team password managers](scores/team-password-manager.json) | Bitwarden 100.0% | Keeper 27.8% | Proton Pass 23.0% | 58 of 66 |
| [Technical & AI founder communities](scores/founder-technical.json) | Founders Network 50.2% (+11.4) | AI Tinkerers 43.8% (+16.4) | Y Combinator 25.2% (-9.5) | 59 of 66 |
| [Telehealth](scores/telehealth.json) | PlushCare 73.9% (+11.9) | One Medical 36.9% (+4.3) | Sesame 26.6% (-4.1) | 59 of 66 |
| [Testing](scores/testing.json) | Vitest 100.0% (+0.0) | Jest 48.9% (-0.1) | Node.js 19.7% (+15.4) | 57 of 66 |
| [Training data](scores/training-data.json) | Label Studio 41.3% (+23.0) | Toloka 29.9% (+5.8) | Prolific 27.6% (+19.1) | 59 of 66 |
| [TypeScript agent framework](scores/typescript-agent-framework.json) | Mastra 80.7% | AI SDK 63.6% | LangGraph.js 38.5% | 56 of 66 |
| [UI components](scores/ui-components.json) | Mantine 63.2% (+28.3) | MUI 48.4% (+9.4) | React Aria 41.6% (+6.2) | 54 of 66 |
| [Vector databases](scores/ai-vector.json) | Qdrant 81.8% (+16.4) | pgvector 60.3% (+30.4) | PostgreSQL 49.1% (+12.1) | 60 of 66 |
| [Voice agent platform](scores/voice-agent-platform.json) | Retell AI 97.8% (+9.1) | Vapi 46.0% (+6.9) | Twilio 17.9% (+7.4) | 56 of 66 |
| [Website content for AI](scores/website-to-llm-content.json) | Spider 47.7% | Apify Website Content Crawler 41.2% | Cloudflare Browser Run 32.6% | 58 of 66 |
| [Workflow automation](scores/workflow-automation.json) | Zapier 100.0% (+3.8) | Microsoft Power Automate 46.2% (+20.8) | Make 23.0% (-3.8) | 54 of 66 |
