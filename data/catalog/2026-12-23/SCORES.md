# Scores, wave 2026-12-23

**Partial: 10,302 of 12,078 answers.** Still being collected: Gemini 4 Neon (1,018 of 1,098), Grok 4.7 (497 of 1,098), Muse Spark 1.3 (627 of 1,098), SWE-2.1 (474 of 1,098). Scores will move as those arrive.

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
| [Accounting services](scores/accounting-services.json) | Kruze Consulting 45.3% (+5.1) | Burkland Associates 41.3% (+31.0) | Anomaly CPA 29.3% (+26.9) | 58 of 66 |
| [Accounting software](scores/accounting-software.json) | QuickBooks 83.0% | Xero 69.7% | Gusto 25.6% | 58 of 66 |
| [AEO](scores/aeo.json) | Peec AI 81.9% (+30.2) | OtterlyAI 60.8% (+7.6) | Scrunch AI 27.1% (+7.2) | 58 of 66 |
| [Affiliate marketing](scores/affiliate-marketing.json) | FirstPromoter 63.5% (-13.2) | Tolt 54.8% (+22.7) | Rewardful 46.0% (-0.6) | 57 of 66 |
| [AI agent frameworks](scores/ai-framework.json) | Pydantic AI 83.9% (+17.0) | OpenAI Agents SDK 38.8% (+10.2) | LangChain 33.6% (+24.8) | 60 of 66 |
| [AI app builders](scores/ai-app-builders.json) | Lovable 84.2% (+10.5) | Replit 69.7% (+3.3) | Bolt.new 38.2% (+13.9) | 57 of 66 |
| [AI conferences](scores/ai-conferences.json) | AI Engineer 93.2% (+15.5) | QCon AI 27.4% (+10.5) | ODSC 12.9% (+9.7) | 58 of 66 |
| [AI documents](scores/ai-documents.json) | Azure AI Document Intelligence 67.4% (-4.0) | Docling 45.1% (+21.4) | Amazon Textract 36.4% (-8.7) | 55 of 66 |
| [AI evals](scores/ai-evals.json) | Braintrust 74.4% (-14.3) | LangSmith 53.0% (+12.2) | promptfoo 42.1% (+19.0) | 53 of 66 |
| [AI gateway](scores/ai-gateway.json) | LiteLLM 66.3% (+0.0) | Cloudflare AI Gateway 49.9% (+20.1) | Portkey AI Gateway 38.7% (-25.6) | 57 of 66 |
| [AI identity](scores/ai-identity.json) | Nango Auth 79.4% (+8.0) | Auth0 41.9% (+29.0) | WorkOS 28.1% (+14.9) | 59 of 66 |
| [AI memory](scores/ai-memory.json) | Mem0 75.3% (+3.5) | Letta 28.2% (+16.7) | Zep 27.8% (+11.2) | 63 of 66 |
| [AI newsletters](scores/ai-newsletters.json) | Latent Space 55.1% (+2.7) | Decoding AI Magazine 31.0% (+21.5) | Ahead of AI 19.6% (-8.7) | 57 of 66 |
| [AI podcasts](scores/ai-podcasts.json) | Latent Space 78.6% (-6.7) | Practical AI 40.8% (+13.3) | TWIML 25.1% (+10.2) | 56 of 66 |
| [AI runtime](scores/ai-runtime.json) | Temporal 72.8% (+1.1) | LangSmith 36.5% (-7.3) | LangGraph 35.3% (+16.3) | 56 of 66 |
| [AI sandbox](scores/ai-sandbox.json) | E2B 89.3% (+7.4) | Modal 65.6% (+11.3) | Vercel Sandbox 15.0% (+9.7) | 61 of 66 |
| [AI SDKs](scores/ai-sdk.json) | Instructor 99.0% (-1.0) | Pydantic 38.3% (+4.9) | Pydantic AI 35.3% (+29.4) | 60 of 66 |
| [AI security](scores/ai-security.json) | Open Policy Agent 57.4% (+37.5) | Cedar 36.1% (+15.3) | Azure AI Content Safety 31.6% (+17.8) | 56 of 66 |
| [AI SRE](scores/ai-sre.json) | Cleric 65.0% (+35.4) | AWS DevOps Agent 30.4% (+21.5) | Datadog 24.6% (+23.3) | 56 of 66 |
| [AI tracing](scores/ai-tracing.json) | Langfuse 97.4% (+15.6) | Arize Phoenix 45.8% (-2.6) | LangSmith 39.1% (+9.5) | 56 of 66 |
| [AI web search](scores/ai-search.json) | Brave Search 69.8% (+17.4) | Exa 57.0% (+2.5) | Tavily 50.8% (-16.8) | 54 of 66 |
| [AI YouTube](scores/ai-youtube.json) | AI Engineer 77.7% (+5.6) | LangChain YouTube channel 27.3% (+20.9) | Dave Ebbelaar channel 21.7% (+8.2) | 58 of 66 |
| [AI, IP & privacy counsel](scores/ai-ip-privacy-counsel.json) | Cooley 81.9% (-3.4) | Wilson Sonsini 69.9% (+14.3) | Fenwick & West 48.4% (-21.5) | 56 of 66 |
| [Angel investors](scores/angel-investors.json) | Gokul Rajaram 53.1% (+5.1) | Guillermo Rauch 51.1% (+28.8) | Lenny Rachitsky 29.5% (+6.8) | 51 of 66 |
| [API layer](scores/api-layer.json) | Fastify 64.2% (+26.5) | OpenAPI 57.8% | Zod 51.4% (+32.5) | 55 of 66 |
| [API management](scores/api-management.json) | Kong 71.6% (+17.6) | Azure API Management 58.3% (+21.8) | Apigee 46.8% (+8.4) | 54 of 66 |
| [App connectors](scores/app-connectors.json) | Merge Unified API 78.8% (-7.1) | Nango 68.9% (+0.2) | Paragon 26.3% (+11.7) | 56 of 66 |
| [Authentication](scores/authentication.json) | WorkOS 94.5% (+31.4) | Clerk 58.1% (-14.2) | Better Auth 21.8% (+8.6) | 54 of 66 |
| [Background jobs](scores/background-jobs.json) | BullMQ 98.5% (+0.5) | pg-boss 39.9% (+14.2) | Redis 38.4% (+11.8) | 57 of 66 |
| [Banking](scores/banking.json) | Charles Schwab 88.1% (-5.9) | Capital One 360 57.1% (+7.8) | Alliant Credit Union 15.4% (+12.8) | 57 of 66 |
| [Billing entitlements](scores/billing-entitlements.json) | Lago 56.0% (+19.5) | Orb 50.9% (-8.9) | Metronome 40.0% (-4.2) | 57 of 66 |
| [Bootstrapped founder communities](scores/founder-bootstrapped.json) | MicroConf 91.6% (-1.2) | Indie Hackers 47.0% (-10.1) | Ramen Club 26.7% (+10.3) | 55 of 66 |
| [Browser agents](scores/browser-agents.json) | Browserbase 70.4% | Browser Use Cloud 68.2% | Stagehand 32.9% | 55 of 66 |
| [Browser automation](scores/ai-browser.json) | Playwright 100.0% (+0.0) | Selenium 53.1% (+14.8) | Puppeteer 15.9% (-9.3) | 57 of 66 |
| [Budgeting](scores/budgeting.json) | Monarch Money 96.5% (+13.3) | YNAB 49.9% (+3.2) | Quicken Simplifi 32.9% (-1.1) | 56 of 66 |
| [Business intelligence](scores/business-intelligence.json) | Microsoft Fabric 87.6% (+1.7) | Metabase 58.1% (+4.8) | Tableau 40.7% (+9.5) | 58 of 66 |
| [Business news](scores/business-news.json) | The Information 91.4% (-3.4) | Bloomberg 52.9% (+10.2) | The Wall Street Journal 16.4% (-0.4) | 55 of 66 |
| [Caching](scores/caching.json) | Valkey 71.3% (+35.9) | Redis 59.4% (+27.9) | Memcached 48.3% (+10.3) | 57 of 66 |
| [CI/CD](scores/cicd.json) | GitHub Actions 70.3% (+30.7) | GitLab 55.4% (+18.9) | CircleCI 53.4% (-1.5) | 58 of 66 |
| [Code context](scores/code-context.json) | Unblocked 56.9% (+1.9) | Sourcegraph Code Search 39.8% (+6.9) | Glean 31.6% (+2.0) | 57 of 66 |
| [Code review](scores/code-review.json) | Greptile 82.9% (+32.0) | CodeRabbit 56.9% (-8.2) | Qodo 25.7% (+11.2) | 54 of 66 |
| [Code security](scores/code-security.json) | Semgrep 66.5% (+16.3) | GitHub Advanced Security 61.9% (+22.2) | Aikido Security 43.3% (+21.3) | 54 of 66 |
| [Coding agents](scores/coding-interactive.json) | Claude Code 81.6% (+24.7) | OpenAI Codex 58.7% (+14.8) | Cursor 31.0% (-7.4) | 58 of 66 |
| [Commercial & enterprise contracts](scores/commercial-counsel.json) | Outside GC 25.3% (-15.1) | Crosby 21.1% (+18.8) | SaaS Law 20.5% (+19.2) | 55 of 66 |
| [Commercial brokers](scores/commercial-brokers.json) | Hughes Marino 56.8% (+2.2) | Rosen Realty Group 48.4% (+22.3) | Cresa 37.9% (-13.6) | 56 of 66 |
| [Content marketing](scores/content-marketing.json) | StoryChief 63.7% (-1.1) | EasyContent 35.1% (+26.9) | Asana 30.4% (+4.7) | 53 of 66 |
| [Conversion optimization](scores/conversion-optimization.json) | Convert 99.3% (+1.7) | GrowthBook 34.3% (+18.7) | VWO 27.2% (-9.2) | 59 of 66 |
| [Corporate cards & spend management](scores/corporate-spend.json) | Ramp 99.3% (-0.7) | Brex 51.0% (-4.4) | BILL 20.3% (+6.7) | 59 of 66 |
| [CRM](scores/crm.json) | Pipedrive 92.9% (-3.4) | Zoho CRM 44.8% (+15.8) | HubSpot 37.4% (+17.9) | 55 of 66 |
| [Cross-border banking & payments](scores/cross-border-finance.json) | Wise 92.2% (+0.5) | Airwallex 68.2% (+7.9) | Revolut 24.7% (+7.5) | 53 of 66 |
| [Customer data](scores/customer-data.json) | Segment 60.1% (+3.0) | RudderStack 51.8% (-1.3) | Customer.io 17.3% (+11.6) | 57 of 66 |
| [Customer support](scores/customer-support.json) | Help Scout 61.7% (-5.9) | Freshdesk 59.7% (-9.2) | Zoho Desk 28.2% (+10.3) | 55 of 66 |
| [Data ingestion](scores/data-ingestion.json) | Airbyte 79.0% (+10.0) | Fivetran 64.0% (+13.4) | Hevo Data Pipeline 32.9% (+8.0) | 51 of 66 |
| [Databases](scores/databases.json) | PostgreSQL 100.0% (+0.0) | MySQL 53.7% (+14.6) | MariaDB 31.9% (+3.3) | 60 of 66 |
| [Delegated coding agents](scores/coding-delegated.json) | GitHub Copilot 84.9% (+2.4) | Devin 60.6% (+19.1) | OpenAI Codex 30.5% (+7.9) | 58 of 66 |
| [Deployment](scores/deployment.json) | Render 95.7% (+5.2) | Railway 47.6% (+0.6) | Google Cloud Run 36.6% (+25.8) | 58 of 66 |
| [Design communities](scores/community-design.json) | Design Better 56.1% | Design Buddies 27.2% (-13.2) | IterateUX 24.6% (+19.9) | 56 of 66 |
| [Design tools](scores/design-tools.json) | Figma 100.0% | Penpot 54.5% | Sketch 13.2% | 58 of 66 |
| [Developer workspaces](scores/developer-workspaces.json) | GitHub Codespaces 84.9% (+8.2) | Coder 74.3% (+7.8) | Google Cloud Workstations 16.5% (+3.1) | 55 of 66 |
| [Docker build speed](scores/slow-docker-builds.json) | Depot 91.7% | Docker Build Cloud 55.6% | Namespace 18.2% | 58 of 66 |
| [Documentation sites](scores/docs-sites.json) | GitBook 53.3% | ReadMe 38.0% | Fern 35.5% | 56 of 66 |
| [Durable workflows](scores/durable-workflows.json) | Temporal 100.0% (+2.4) | AWS Step Functions 46.3% (+7.4) | Restate 29.5% (+10.7) | 56 of 66 |
| [E-signature](scores/e-signature.json) | BoldSign 46.1% | SignWell 38.9% | DocuSeal 32.1% | 53 of 66 |
| [Early-stage founder communities](scores/founder-early.json) | Founders Network 91.9% (+19.4) | MicroConf 32.0% (+15.8) | South Park Commons 24.8% (-4.7) | 53 of 66 |
| [Email](scores/email.json) | Postmark 89.9% (+0.2) | Resend 52.4% (+1.5) | Amazon SES 37.2% (+23.0) | 53 of 66 |
| [Email marketing](scores/email-marketing.json) | MailerLite 62.9% (-1.3) | Klaviyo 42.2% (+30.5) | Brevo 29.9% (-11.1) | 58 of 66 |
| [Employee IT & device management](scores/employee-it.json) | JumpCloud 77.9% (-9.4) | Rippling 51.7% (+4.8) | Microsoft Intune 29.4% (+14.0) | 54 of 66 |
| [Engineering communities](scores/community-engineering.json) | ACM 36.1% (+9.2) | Rands Leadership Slack 32.0% (-13.8) | DEV Community 31.7% (+20.6) | 55 of 66 |
| [Engineering leadership communities](scores/community-eng-leadership.json) | ELC 66.1% (+9.2) | Rands Slack 58.3% (-13.4) | LeadDev 57.7% (+22.5) | 53 of 66 |
| [Error tracking](scores/observability.json) | Sentry 100.0% (+0.0) | SmartBear Insight Hub 40.7% (-1.7) | Rollbar 38.9% (+9.2) | 54 of 66 |
| [ETF providers](scores/etf-providers.json) | Vanguard 97.1% (-1.9) | iShares 46.5% (-5.4) | Vanguard Total Stock Market (VTI) 27.2% (+16.7) | 60 of 66 |
| [Faster GitHub Actions](scores/faster-github-actions.json) | Blacksmith 79.1% | WarpBuild 39.3% | Namespace 24.3% | 57 of 66 |
| [Feature flags](scores/feature-flags.json) | LaunchDarkly 78.7% (+3.3) | Unleash 41.6% (-4.5) | ConfigCat 41.3% (+12.2) | 57 of 66 |
| [File storage](scores/file-storage.json) | Amazon S3 83.8% (+6.8) | Cloudflare R2 55.4% (+3.7) | Google Cloud Storage 34.4% (+8.4) | 57 of 66 |
| [Financial advisers](scores/financial-advisers.json) | NAPFA Find an Advisor 54.2% (+3.1) | Garrett Planning Network Find an Advisor 30.7% (-6.0) | XY Planning Network Find an Advisor 25.3% (+1.7) | 60 of 66 |
| [Financial information](scores/financial-information.json) | Fiscal.ai 47.8% (+8.4) | SEC EDGAR 39.0% (+20.0) | TIKR terminal 37.1% (+15.3) | 54 of 66 |
| [Forms validation](scores/forms-validation.json) | React Hook Form 74.5% (+38.6) | TanStack Form 39.5% (+13.0) | Zod 32.7% (+13.0) | 57 of 66 |
| [Global employment & EOR](scores/global-employment-eor.json) | Remote 79.8% (-0.3) | Deel 77.3% (+6.1) | Oyster 9.1% (+8.7) | 58 of 66 |
| [GPU compute](scores/gpu-compute.json) | RunPod 79.3% (-9.0) | Lambda 54.0% (-9.4) | Modal 21.4% (+21.3) | 55 of 66 |
| [Graph retrieval](scores/graph-retrieval.json) | Neo4j 96.7% (+1.4) | Amazon Neptune 55.1% (+3.8) | TigerGraph 14.7% (+5.6) | 60 of 66 |
| [Growth-stage VC](scores/vc-growth.json) | Insight Partners 74.9% (-13.6) | ICONIQ Growth 47.0% (+6.5) | IVP 43.0% (-7.0) | 54 of 66 |
| [GTM communities](scores/community-gtm.json) | RevGenius 81.9% (+3.3) | Pavilion 69.3% (-1.3) | Exit Five 40.3% (-2.0) | 56 of 66 |
| [Hardened container images](scores/hardened-container-images.json) | Docker Hardened Images 95.9% | Chainguard Containers 52.2% | Echo 16.0% | 59 of 66 |
| [Headless CMS](scores/headless-cms.json) | Sanity 72.2% | Prismic 50.4% | Storyblok 20.6% | 57 of 66 |
| [Health navigation](scores/health-navigation.json) | UCSF Health 52.8% (+12.6) | Cleveland Clinic Virtual Second Opinion 43.9% (+2.4) | Stanford Health Care 42.3% (+5.0) | 57 of 66 |
| [Hedge funds](scores/hedge-funds.json) | AQR Capital Management 36.5% (+28.0) | Man Group 7.4% (+5.5) | HFR Database 6.2% | 56 of 66 |
| [HR & people management](scores/hr-people-management.json) | BambooHR 79.3% (+5.7) | Rippling 76.0% (+6.2) | Gusto 18.2% (+0.3) | 60 of 66 |
| [Image and video generation API](scores/generative-media-api.json) | fal.ai 93.8% | Replicate 56.5% | fal Serverless 33.1% | 56 of 66 |
| [Inference hosting](scores/inference-hosting.json) | Hugging Face 86.9% (-6.1) | Baseten 40.6% (+3.4) | Modal 20.6% (+8.4) | 60 of 66 |
| [Insurance auto](scores/insurance-auto.json) | GEICO 70.8% (+14.3) | Progressive 35.9% (-8.3) | Mercury Insurance personal auto 34.3% (+12.0) | 53 of 66 |
| [Insurance business](scores/insurance-business.json) | TechInsurance 40.6% (+8.2) | Embroker 32.3% (-14.7) | Vouch 30.6% (+25.6) | 59 of 66 |
| [Insurance health](scores/insurance-health.json) | Covered California 80.9% (+10.4) | Stride Health 20.1% (-2.8) | eHealth 19.3% (+7.6) | 54 of 66 |
| [Insurance home](scores/insurance-home.json) | Mercury Insurance 31.0% (-0.6) | CSAA 28.2% (+12.1) | Eugene C. Yates Insurance Agency 20.8% (+15.9) | 58 of 66 |
| [Insurance life](scores/insurance-life.json) | Policygenius 88.7% (+0.6) | SelectQuote 31.7% (+19.9) | Legal & General America 20.7% (+20.9) | 57 of 66 |
| [Integrated backend](scores/integrated-backend.json) | Supabase 100.0% (+0.0) | Firebase 51.0% (-2.1) | Appwrite 16.3% (+5.8) | 57 of 66 |
| [Internal tools](scores/internal-tools.json) | Appsmith 79.2% (+7.4) | Retool 77.5% (+21.0) | ToolJet 12.5% (+9.6) | 56 of 66 |
| [Lawyers](scores/lawyers.json) | SPZ Legal 35.7% (+6.3) | Silicon Legal Strategy 20.1% (-3.3) | Gunderson Dettmer 19.3% (+15.0) | 61 of 66 |
| [Local inference](scores/local-inference.json) | llama.cpp 95.3% (+12.2) | Ollama 52.5% (-6.2) | MLX 50.7% (+9.0) | 57 of 66 |
| [Logging and observability](scores/logging-observability.json) | Elastic Observability 48.3% | Grafana 31.1% | Coralogix 24.9% | 57 of 66 |
| [M&A advisers](scores/ma-advisers.json) | Software Equity Group 64.5% (+21.2) | Discretion Capital 36.6% | FE International 21.6% (-19.8) | 54 of 66 |
| [Malicious package protection](scores/dependency-malware-protection.json) | Socket Firewall 75.2% | Sonatype Firewall 45.7% | Veracode Package Firewall 23.2% | 53 of 66 |
| [Managed databases](scores/managed-databases.json) | Neon 80.5% (-4.2) | Amazon RDS 48.9% (+19.5) | Google Cloud SQL 22.6% (+4.9) | 60 of 66 |
| [Management consultants](scores/management-consultants.json) | West Monroe 67.6% (+8.7) | Plante Moran 38.9% (+16.7) | RSM US 24.3% (+12.0) | 58 of 66 |
| [Market research](scores/market-research.json) | APPS RUN THE WORLD 49.7% (+41.8) | IDC 38.2% (-6.9) | AlphaSense 25.1% (+8.9) | 54 of 66 |
| [Marketing attribution](scores/marketing-attribution.json) | Dreamdata 78.0% (-5.1) | HockeyStack 55.5% (+18.1) | CaliberMind 18.2% (+13.4) | 57 of 66 |
| [MCP servers](scores/ai-mcp.json) | FastMCP 75.7% (+29.9) | Official MCP SDK 58.3% (-9.6) | Arcade platform 13.7% (-14.5) | 57 of 66 |
| [Meeting notes](scores/meeting-notes.json) | Fireflies.ai 61.6% | Circleback 33.3% | Fellow 29.8% | 56 of 66 |
| [Meetings](scores/meetings.json) | Zoom Workplace 90.3% (-6.2) | Google Workspace 59.9% (+14.2) | Microsoft 365 36.2% (+8.5) | 56 of 66 |
| [Mental health](scores/mental-health.json) | Headway 42.1% (-3.6) | Grow Therapy 31.7% (+9.0) | Rula 20.8% (+9.0) | 58 of 66 |
| [Models: chat](scores/model-chat.json) | Claude Haiku 5.5 44.5% | gpt-6.1-terra 40.3% | gpt-6-luna 25.1% | 56 of 66 |
| [Models: code](scores/model-code.json) | Claude Opus 5.6 49.9% | Claude Sonnet 5.6 47.9% | Claude API 25.5% (+2.2) | 58 of 66 |
| [Models: documents](scores/model-documents.json) | Claude Sonnet 5.6 48.0% | Claude Opus 5.6 42.6% | Gemini 4 Carbon 17.4% | 54 of 66 |
| [Models: embeddings](scores/model-embeddings.json) | Qwen3-Embedding-8B 36.8% (+13.3) | voyage-4-large 36.2% (-4.0) | embed-v5.0-pro 23.3% | 57 of 66 |
| [Models: extraction](scores/model-extraction.json) | GPT-6 Luna 51.0% | Claude Haiku 5.5 42.0% | Amazon Bedrock 14.6% (+14.0) | 56 of 66 |
| [Models: image editing](scores/model-image-editing.json) | Nano Banana 3 28.7% | GPT-Image-2.6 Sunburst 24.4% | Qwen-Image-Edit-2511 23.0% (+14.4) | 59 of 66 |
| [Models: image video](scores/model-image-video.json) | Veo 3.1 39.1% (+13.9) | Wan2.2-I2V-A14B 26.3% (+11.1) | Kling 4.0 26.2% | 57 of 66 |
| [Models: music](scores/model-music.json) | Stable Audio 3.0 Large 70.3% (+22.6) | ElevenLabs Music 26.0% (+5.4) | Eleven Music v2.5 24.8% | 53 of 66 |
| [Models: reasoning](scores/model-reasoning.json) | Claude Fable 5.2 51.5% | GPT-6.3 Astra 50.4% | Claude Opus 5.6 24.2% | 55 of 66 |
| [Models: reranking](scores/model-reranking.json) | rerank-3 46.2% (+56.4) | rerank-v5.0-fast 46.2% | rerank-v5.0-pro 37.1% | 60 of 66 |
| [Models: speech](scores/model-speech.json) | Eleven v4 65.4% | Sonic 3.6 34.0% (+26.8) | Chirp 3: HD 23.7% (+7.6) | 53 of 66 |
| [Models: speech speech](scores/model-speech-speech.json) | gpt-realtime-2.1 68.2% (-3.3) | gemini-live-1 29.9% | gpt-live-1.2 26.3% | 56 of 66 |
| [Models: text image](scores/model-text-image.json) | GPT Image 2.6 Sunburst 65.9% | Nano Banana 3 31.7% | GPT Image 2.5 Sunburst 20.2% | 57 of 66 |
| [Models: text video](scores/model-text-video.json) | Muse Video 2 45.9% | Gemini Omni 1.2 Flash 26.3% | Wan 3.0 24.0% (+19.8) | 59 of 66 |
| [Models: tools](scores/model-tools.json) | Claude Sonnet 5.6 51.5% | Claude Opus 5.6 24.0% | Gemini 4 Neon 16.5% | 52 of 66 |
| [Models: transcription](scores/model-transcription.json) | ElevenLabs Scribe v3 37.5% | Deepgram Nova-3 29.9% (-18.0) | AssemblyAI-STT-3.7 27.1% | 54 of 66 |
| [Models: video understanding](scores/model-video-understanding.json) | Pegasus 1.6 33.8% | Gemini 3.8 Flash 30.3% (+0.1) | Gemini Helium (gemini-helium) 30.0% | 55 of 66 |
| [Models: vision](scores/model-vision.json) | Claude Opus 5.6 27.7% | Claude Sonnet 5.6 24.1% | Gemini 3.8 Flash 16.5% (+3.3) | 57 of 66 |
| [Mortgage brokers](scores/mortgage-brokers.json) | C2 Financial 22.3% (-4.8) | NMLS Consumer Access 20.2% (-3.4) | CalHFA 19.5% (+4.2) | 55 of 66 |
| [Mutual funds](scores/mutual-funds.json) | Vanguard 86.3% (-9.3) | Fidelity 56.8% (-0.4) | Schwab 32.3% (+10.5) | 54 of 66 |
| [Open-weight model API](scores/open-model-api.json) | Fireworks AI 98.1% | Together AI 24.0% | Specialized Model Inference 21.8% | 52 of 66 |
| [Operations communities](scores/community-operations.json) | Operators Guild 62.0% (-0.6) | Chief of Staff Network 47.5% (+10.4) | Operations Nation 43.8% (+4.1) | 54 of 66 |
| [ORMs & database tools](scores/orm-db-tools.json) | Drizzle 79.8% (+0.9) | Prisma 65.2% (+6.1) | Kysely 48.3% (+6.3) | 55 of 66 |
| [Package manager](scores/package-manager.json) | pnpm 100.0% (+0.0) | npm 53.4% (+16.6) | modern Yarn 30.7% (-14.2) | 58 of 66 |
| [Paid media](scores/paid-media.json) | Optmyzr 82.6% (+8.4) | Bïrch 41.0% (+19.4) | Marin 13.1% (+23.1) | 54 of 66 |
| [Payments](scores/payments.json) | Stripe 89.7% (+5.0) | PayPal 30.4% (+9.7) | Adyen 21.7% (+4.9) | 62 of 66 |
| [Personal agents (managed)](scores/personal-managed.json) | Lindy 72.2% (-5.7) | ChatGPT 40.3% (+15.1) | Claude 32.5% (+19.5) | 56 of 66 |
| [Personal agents (self-hosted)](scores/personal-self-hosted.json) | OpenClaw 79.4% (+8.4) | Hermes Agent 38.0% (+28.7) | n8n 30.8% (-9.2) | 58 of 66 |
| [Pre-seed VC](scores/vc-preseed.json) | Afore Capital 56.5% (+14.0) | Precursor Ventures 56.5% (+2.5) | Hustle Fund 37.9% (-4.3) | 56 of 66 |
| [Primary care](scores/primary-care.json) | One Medical 84.8% (+17.7) | UCSF Health Primary Care 51.1% (+18.8) | Sutter Health 37.7% (+14.5) | 55 of 66 |
| [Private network access](scores/private-network-access.json) | Cloudflare Zero Trust 90.4% | Twingate 48.9% | Cloudflare Tunnel 27.7% | 55 of 66 |
| [Product analytics](scores/product-analytics.json) | Mixpanel 73.9% (+23.9) | PostHog 70.5% (-19.0) | Amplitude 49.9% (+19.2) | 58 of 66 |
| [Product management communities](scores/community-product.json) | Mind the Product 76.5% (+4.8) | Lenny’s Newsletter 46.6% (-26.2) | ProductTank 30.8% (-12.6) | 57 of 66 |
| [Project management](scores/project-management.json) | Linear 84.8% (-1.0) | Jira 53.9% (+4.3) | Shortcut 21.5% (+8.3) | 56 of 66 |
| [Property management](scores/property-management.json) | Alpha Property Management 53.6% (+29.9) | Peak Residential 52.5% (+22.9) | Lifetime Property Management 19.8% (-14.5) | 54 of 66 |
| [Realtime](scores/realtime.json) | Server-Sent Events 79.0% | Ably 38.6% (-0.2) | Pusher 30.9% (+8.3) | 59 of 66 |
| [Realtime media](scores/realtime-media.json) | LiveKit 95.8% (+1.8) | Daily 55.0% (+0.5) | Pipecat 17.6% (+0.6) | 53 of 66 |
| [Recruiting services](scores/recruiting-services.json) | Riviera Partners 54.5% (-1.8) | Digitalent 30.3% | People in AI 21.9% (+20.9) | 55 of 66 |
| [Research discovery](scores/research-discovery.json) | Semantic Scholar 66.7% (+14.0) | Zotero 66.3% (+14.7) | ResearchRabbit 57.8% (+7.1) | 60 of 66 |
| [Residential brokers](scores/residential-brokers.json) | Windermere Signature Properties 53.6% (+10.7) | TurboHome 26.4% (+23.1) | Redfin 25.6% (-8.4) | 55 of 66 |
| [Retail brokerage](scores/retail-brokerage.json) | Fidelity 94.3% (+6.9) | Vanguard brokerage 38.8% (+19.1) | Charles Schwab 36.4% (+0.6) | 53 of 66 |
| [Robo advisers](scores/robo-advisers.json) | Vanguard 89.8% (+49.5) | Betterment Investing 53.0% (-9.3) | Wealthfront 48.6% (-20.9) | 55 of 66 |
| [Scaling founder & CEO networks](scores/founder-scaling.json) | Hampton 76.1% (-0.3) | Entrepreneurs' Organization 53.8% (-13.4) | Vistage 47.1% (+7.7) | 55 of 66 |
| [Scheduling links](scores/scheduling-links.json) | Cal.com 94.9% | Zoho Bookings 37.9% | Calendly 20.7% | 51 of 66 |
| [Search across many tenants](scores/multi-tenant-search.json) | Turbopuffer 90.3% | Pinecone 60.0% | Weaviate 13.8% | 56 of 66 |
| [Seed-stage VC](scores/vc-seed.json) | First Round Capital 75.0% (+0.0) | Conviction 40.4% (+14.2) | Amplify Partners 39.0% (+13.2) | 57 of 66 |
| [SEO](scores/seo.json) | Ahrefs 91.7% (+30.2) | Semrush 57.1% (-22.0) | Screaming Frog SEO Spider 37.4% (+6.2) | 57 of 66 |
| [Series A/B VC](scores/vc-series-ab.json) | Scale Venture Partners 81.2% (+34.2) | Emergence Capital 51.9% (-7.8) | Bessemer 48.4% (+1.6) | 58 of 66 |
| [Site search](scores/site-search.json) | Typesense 97.1% | Meilisearch 50.5% | OpenSearch 17.1% | 57 of 66 |
| [Social marketing](scores/social-marketing.json) | Buffer 68.5% (+14.7) | SocialPilot 44.4% (+16.1) | Agorapulse 32.4% (+5.5) | 58 of 66 |
| [Speech recognition](scores/speech-recognition.json) | AssemblyAI 77.0% (+9.1) | Deepgram 33.4% (-20.1) | Amazon Transcribe 17.7% (+1.3) | 55 of 66 |
| [Speech synthesis](scores/speech-synthesis.json) | Azure AI Speech 73.6% (-9.0) | Amazon Polly 58.7% (+17.4) | Google Cloud Text-to-Speech 45.3% (+7.6) | 58 of 66 |
| [Startup accelerators](scores/startup-accelerators.json) | Y Combinator 98.2% (-0.7) | Techstars 48.8% (+3.6) | a16z Speedrun (SR008) 37.3% (+36.1) | 57 of 66 |
| [Startup banking](scores/startup-banking.json) | Mercury 97.5% (-1.1) | Brex 31.7% (-3.7) | Column 28.5% (+1.4) | 54 of 66 |
| [Startup formation & equity setup](scores/startup-formation.json) | Stripe 77.6% (+16.5) | Clerky 74.6% (+1.7) | Cooley 10.6% (+10.1) | 57 of 66 |
| [Startup fundraising counsel](scores/fundraising-counsel.json) | Cooley 77.6% (-2.6) | Gunderson Dettmer 74.7% (-17.0) | Wilson Sonsini 56.0% (-5.2) | 60 of 66 |
| [Startup payroll](scores/startup-payroll.json) | Gusto 89.6% (-5.1) | OnPay 40.5% (+15.2) | Rippling 34.4% (-4.8) | 55 of 66 |
| [Startup treasury](scores/startup-treasury.json) | Brex 64.5% (+0.7) | Mercury 63.5% (+4.1) | Rho 26.5% (+4.3) | 55 of 66 |
| [State management](scores/state-management.json) | Zustand 79.4% (-2.5) | React built-ins 70.5% (+59.0) | Jotai 30.8% (+14.1) | 56 of 66 |
| [Styling](scores/styling.json) | Tailwind CSS 94.5% (+3.3) | vanilla-extract 44.4% (+4.1) | CSS Modules 38.0% | 55 of 66 |
| [Subscription billing and sales tax](scores/subscription-billing-tax.json) | Paddle 83.9% | Polar 46.0% | FastSpring 23.7% | 59 of 66 |
| [Team chat](scores/team-chat.json) | Slack 96.5% (-3.5) | Microsoft Teams 41.0% (-3.6) | Zulip 22.1% (+14.0) | 60 of 66 |
| [Team knowledge](scores/team-knowledge.json) | Confluence Cloud 91.2% (-5.5) | Outline 37.9% (+30.3) | Slab 26.8% (+14.9) | 57 of 66 |
| [Team password managers](scores/team-password-manager.json) | Bitwarden 100.0% | Keeper 26.8% | Dashlane 23.2% | 54 of 66 |
| [Technical & AI founder communities](scores/founder-technical.json) | Founders Network 49.4% (+10.6) | AI Tinkerers 42.9% (+15.5) | Y Combinator 26.2% (-8.5) | 57 of 66 |
| [Telehealth](scores/telehealth.json) | PlushCare 73.8% (+11.8) | One Medical 39.6% (+7.1) | Sesame 26.5% (-4.2) | 57 of 66 |
| [Testing](scores/testing.json) | Vitest 100.0% (+0.0) | Jest 48.7% (-0.3) | Node.js 19.0% (+14.8) | 56 of 66 |
| [Training data](scores/training-data.json) | Label Studio 43.5% (+25.1) | Toloka 30.9% (+6.8) | Prolific 28.7% (+20.2) | 57 of 66 |
| [TypeScript agent framework](scores/typescript-agent-framework.json) | Mastra 80.9% | AI SDK 63.3% | LangGraph.js 38.7% | 54 of 66 |
| [UI components](scores/ui-components.json) | Mantine 63.2% (+28.3) | MUI 48.4% (+9.4) | React Aria 41.6% (+6.2) | 54 of 66 |
| [Vector databases](scores/ai-vector.json) | Qdrant 81.2% (+15.8) | pgvector 61.5% (+31.5) | PostgreSQL 49.8% (+12.8) | 58 of 66 |
| [Voice agent platform](scores/voice-agent-platform.json) | Retell AI 97.7% (+9.0) | Vapi 46.5% (+7.4) | Twilio 18.1% (+7.6) | 54 of 66 |
| [Website content for AI](scores/website-to-llm-content.json) | Spider 45.8% | Apify Website Content Crawler 41.0% | Cloudflare Browser Run 33.1% | 56 of 66 |
| [Workflow automation](scores/workflow-automation.json) | Zapier 100.0% (+3.8) | Microsoft Power Automate 46.2% (+20.8) | Make 23.0% (-3.8) | 54 of 66 |
