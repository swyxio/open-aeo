# Scores, wave 2026-12-23

**Partial: 9,576 of 12,078 answers.** Still being collected: Gemini 4 Neon (514 of 1,098), Grok 4.7 (497 of 1,098), Muse Spark 1.3 (591 of 1,098), SWE-2.1 (288 of 1,098). Scores will move as those arrive.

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
| [Accounting services](scores/accounting-services.json) | Kruze Consulting 43.9% (+3.6) | Burkland Associates 38.9% (+28.6) | Anomaly CPA 30.9% (+28.5) | 55 of 66 |
| [Accounting software](scores/accounting-software.json) | QuickBooks 82.1% | Xero 70.8% | Gusto 26.1% | 55 of 66 |
| [AEO](scores/aeo.json) | Peec AI 84.7% (+32.9) | OtterlyAI 59.0% (+5.7) | Scrunch AI 25.2% (+5.3) | 50 of 66 |
| [Affiliate marketing](scores/affiliate-marketing.json) | FirstPromoter 63.9% (-12.8) | Tolt 54.0% (+21.9) | Rewardful 46.1% (-0.6) | 56 of 66 |
| [AI agent frameworks](scores/ai-framework.json) | Pydantic AI 84.5% (+17.6) | OpenAI Agents SDK 39.0% (+10.5) | LangChain 34.4% (+25.6) | 57 of 66 |
| [AI app builders](scores/ai-app-builders.json) | Lovable 85.5% (+11.8) | Replit 68.2% (+1.8) | Bolt.new 37.1% (+12.8) | 53 of 66 |
| [AI conferences](scores/ai-conferences.json) | AI Engineer 93.3% (+15.6) | QCon AI 25.1% (+8.1) | ODSC 12.3% (+9.1) | 53 of 66 |
| [AI documents](scores/ai-documents.json) | Azure AI Document Intelligence 67.1% (-4.4) | Docling 44.4% (+20.7) | Amazon Textract 36.9% (-8.1) | 53 of 66 |
| [AI evals](scores/ai-evals.json) | Braintrust 74.9% (-13.8) | LangSmith 54.3% (+13.5) | promptfoo 44.4% (+21.4) | 48 of 66 |
| [AI gateway](scores/ai-gateway.json) | LiteLLM 63.8% (-2.5) | Cloudflare AI Gateway 48.3% (+18.5) | Portkey AI Gateway 38.4% (-25.9) | 53 of 66 |
| [AI identity](scores/ai-identity.json) | Nango Auth 77.1% (+5.7) | Auth0 40.9% (+28.0) | Composio 32.1% (+29.6) | 53 of 66 |
| [AI memory](scores/ai-memory.json) | Mem0 75.4% (+3.7) | Letta 28.4% (+16.9) | Zep 28.2% (+11.7) | 58 of 66 |
| [AI newsletters](scores/ai-newsletters.json) | Latent Space 54.9% (+2.5) | Decoding AI Magazine 29.3% (+19.8) | Simon Willison’s Newsletter 16.8% (+12.3) | 54 of 66 |
| [AI podcasts](scores/ai-podcasts.json) | Latent Space 77.8% (-7.5) | Practical AI 40.4% (+12.8) | AI Engineering Podcast 25.9% (+3.7) | 54 of 66 |
| [AI runtime](scores/ai-runtime.json) | Temporal 72.3% (+0.6) | LangSmith 36.2% (-7.6) | LangGraph 35.0% (+16.1) | 55 of 66 |
| [AI sandbox](scores/ai-sandbox.json) | E2B 89.7% (+7.7) | Modal 65.3% (+10.9) | Vercel Sandbox 15.5% (+10.2) | 59 of 66 |
| [AI SDKs](scores/ai-sdk.json) | Instructor 99.0% (-1.0) | Pydantic 37.9% (+4.6) | Pydantic AI 36.6% (+30.8) | 56 of 66 |
| [AI security](scores/ai-security.json) | Open Policy Agent 55.0% (+35.1) | Cedar 33.3% (+12.5) | Azure AI Content Safety 32.1% (+18.2) | 52 of 66 |
| [AI SRE](scores/ai-sre.json) | Cleric 63.0% (+33.4) | AWS DevOps Agent 31.1% (+22.2) | Datadog 24.6% (+23.3) | 53 of 66 |
| [AI tracing](scores/ai-tracing.json) | Langfuse 97.3% (+15.5) | Arize Phoenix 45.8% (-2.7) | LangSmith 39.2% (+9.6) | 54 of 66 |
| [AI web search](scores/ai-search.json) | Brave Search 68.5% (+16.2) | Exa 56.0% (+1.5) | Tavily 49.6% (-18.1) | 49 of 66 |
| [AI YouTube](scores/ai-youtube.json) | AI Engineer 76.4% (+4.4) | LangChain YouTube channel 27.1% (+20.7) | Dave Ebbelaar channel 20.8% (+7.3) | 55 of 66 |
| [AI, IP & privacy counsel](scores/ai-ip-privacy-counsel.json) | Cooley 81.0% (-4.4) | Wilson Sonsini 66.9% (+11.4) | Fenwick & West 45.2% (-24.8) | 51 of 66 |
| [Angel investors](scores/angel-investors.json) | Gokul Rajaram 55.9% (+7.9) | Guillermo Rauch 48.0% (+25.8) | Lenny Rachitsky 31.3% (+8.6) | 48 of 66 |
| [API layer](scores/api-layer.json) | Fastify 62.8% (+25.1) | OpenAPI 56.2% | Zod 53.4% (+34.4) | 53 of 66 |
| [API management](scores/api-management.json) | Kong 70.9% (+16.9) | Azure API Management 58.7% (+22.3) | Apigee 48.0% (+9.6) | 51 of 66 |
| [App connectors](scores/app-connectors.json) | Merge Unified API 78.9% (-7.0) | Nango 69.7% (+1.0) | Paragon 25.8% (+11.3) | 54 of 66 |
| [Authentication](scores/authentication.json) | WorkOS 94.1% (+31.0) | Clerk 58.7% (-13.7) | Better Auth 21.5% (+8.3) | 50 of 66 |
| [Background jobs](scores/background-jobs.json) | BullMQ 98.4% (+0.4) | pg-boss 40.3% (+14.6) | Redis 38.0% (+11.4) | 53 of 66 |
| [Banking](scores/banking.json) | Charles Schwab 87.4% (-6.5) | Capital One 360 57.5% (+8.2) | Alliant Credit Union 14.9% (+12.3) | 54 of 66 |
| [Billing entitlements](scores/billing-entitlements.json) | Lago 56.9% (+20.4) | Orb 49.5% (-10.3) | Metronome 40.4% (-3.8) | 54 of 66 |
| [Bootstrapped founder communities](scores/founder-bootstrapped.json) | MicroConf 91.4% (-1.3) | Indie Hackers 47.3% (-9.8) | Ramen Club 24.3% (+7.9) | 49 of 66 |
| [Browser agents](scores/browser-agents.json) | Browserbase 71.9% | Browser Use Cloud 66.3% | Stagehand 32.8% | 52 of 66 |
| [Browser automation](scores/ai-browser.json) | Playwright 100.0% (+0.0) | Selenium 52.5% (+14.2) | Puppeteer 13.2% (-12.0) | 51 of 66 |
| [Budgeting](scores/budgeting.json) | Monarch Money 96.3% (+13.1) | YNAB 49.6% (+3.0) | Quicken Simplifi 32.5% (-1.6) | 53 of 66 |
| [Business intelligence](scores/business-intelligence.json) | Microsoft Fabric 87.5% (+1.6) | Metabase 57.6% (+4.4) | Tableau 39.7% (+8.5) | 54 of 66 |
| [Business news](scores/business-news.json) | The Information 92.6% (-2.2) | Bloomberg 51.0% (+8.3) | The Wall Street Journal 15.3% (-1.6) | 52 of 66 |
| [Caching](scores/caching.json) | Valkey 71.7% (+36.2) | Redis 59.3% (+27.8) | Memcached 47.5% (+9.4) | 51 of 66 |
| [CI/CD](scores/cicd.json) | GitHub Actions 70.4% (+30.8) | CircleCI 53.7% (-1.3) | GitLab 53.2% (+16.7) | 54 of 66 |
| [Code context](scores/code-context.json) | Unblocked 55.5% (+0.5) | Sourcegraph Code Search 41.4% (+8.5) | Glean 32.6% (+3.1) | 53 of 66 |
| [Code review](scores/code-review.json) | Greptile 82.3% (+31.4) | CodeRabbit 59.6% (-5.6) | Qodo 22.9% (+8.4) | 50 of 66 |
| [Code security](scores/code-security.json) | GitHub Advanced Security 64.5% (+24.8) | Semgrep 63.2% (+13.0) | Aikido Security 43.4% (+21.4) | 48 of 66 |
| [Coding agents](scores/coding-interactive.json) | Claude Code 81.0% (+24.1) | OpenAI Codex 61.4% (+17.6) | Cursor 30.6% (-7.8) | 51 of 66 |
| [Commercial & enterprise contracts](scores/commercial-counsel.json) | SaaS Law 22.1% (+20.8) | Outside GC 21.4% (-19.0) | Axiom 21.2% (-7.1) | 51 of 66 |
| [Commercial brokers](scores/commercial-brokers.json) | Hughes Marino 57.9% (+3.2) | Rosen Realty Group 49.3% (+23.2) | Cresa 35.3% (-16.2) | 53 of 66 |
| [Content marketing](scores/content-marketing.json) | StoryChief 63.5% (-1.3) | Asana 30.0% (+4.3) | EasyContent 29.8% (+21.7) | 47 of 66 |
| [Conversion optimization](scores/conversion-optimization.json) | Convert 100.0% (+2.4) | GrowthBook 33.4% (+17.8) | VWO 26.2% (-10.2) | 55 of 66 |
| [Corporate cards & spend management](scores/corporate-spend.json) | Ramp 99.2% (-0.8) | Brex 51.7% (-3.7) | BILL 19.9% (+6.3) | 54 of 66 |
| [CRM](scores/crm.json) | Pipedrive 93.3% (-3.0) | Zoho CRM 46.5% (+17.4) | HubSpot 35.7% (+16.1) | 52 of 66 |
| [Cross-border banking & payments](scores/cross-border-finance.json) | Wise 92.6% (+0.8) | Airwallex 67.4% (+7.1) | Revolut 25.4% (+8.3) | 50 of 66 |
| [Customer data](scores/customer-data.json) | Segment 61.9% (+4.9) | RudderStack 48.2% (-5.0) | Customer.io 16.2% (+10.4) | 53 of 66 |
| [Customer support](scores/customer-support.json) | Help Scout 61.1% (-6.5) | Freshdesk 59.2% (-9.7) | Zoho Desk 27.4% (+9.5) | 53 of 66 |
| [Data ingestion](scores/data-ingestion.json) | Airbyte 77.7% (+8.6) | Fivetran 64.6% (+14.0) | Hevo Data Pipeline 31.9% (+7.0) | 48 of 66 |
| [Databases](scores/databases.json) | PostgreSQL 100.0% (+0.0) | MySQL 54.1% (+15.0) | MariaDB 29.8% (+1.2) | 52 of 66 |
| [Delegated coding agents](scores/coding-delegated.json) | GitHub Copilot 84.6% (+2.1) | Devin 60.7% (+19.2) | OpenAI Codex 30.5% (+8.0) | 57 of 66 |
| [Deployment](scores/deployment.json) | Render 95.4% (+4.9) | Railway 46.8% (-0.1) | Google Cloud Run 37.3% (+26.5) | 54 of 66 |
| [Design communities](scores/community-design.json) | Design Better 58.2% | IterateUX 25.5% (+20.8) | Design Buddies 25.5% (-14.8) | 54 of 66 |
| [Design tools](scores/design-tools.json) | Figma 100.0% | Penpot 54.6% | Sketch 11.3% | 54 of 66 |
| [Developer workspaces](scores/developer-workspaces.json) | GitHub Codespaces 87.2% (+10.6) | Coder 70.6% (+4.0) | Google Cloud Workstations 16.3% (+2.9) | 48 of 66 |
| [Docker build speed](scores/slow-docker-builds.json) | Depot 91.4% | Docker Build Cloud 55.6% | Namespace 17.0% | 56 of 66 |
| [Documentation sites](scores/docs-sites.json) | GitBook 55.6% | ReadMe 38.1% | Fern 36.5% | 52 of 66 |
| [Durable workflows](scores/durable-workflows.json) | Temporal 100.0% (+2.4) | AWS Step Functions 46.5% (+7.6) | Restate 30.0% (+11.1) | 52 of 66 |
| [E-signature](scores/e-signature.json) | BoldSign 46.8% | SignWell 39.5% | DocuSeal 31.4% | 51 of 66 |
| [Early-stage founder communities](scores/founder-early.json) | Founders Network 91.4% (+18.9) | MicroConf 31.2% (+15.0) | South Park Commons 24.5% (-5.1) | 50 of 66 |
| [Email](scores/email.json) | Postmark 89.0% (-0.7) | Resend 55.4% (+4.5) | Amazon SES 36.8% (+22.6) | 49 of 66 |
| [Email marketing](scores/email-marketing.json) | MailerLite 60.9% (-3.3) | Klaviyo 41.7% (+30.0) | Brevo 28.5% (-12.4) | 53 of 66 |
| [Employee IT & device management](scores/employee-it.json) | JumpCloud 77.0% (-10.3) | Rippling 50.7% (+3.7) | Microsoft Intune 29.7% (+14.3) | 50 of 66 |
| [Engineering communities](scores/community-engineering.json) | ACM 33.7% (+6.7) | Rands Leadership Slack 31.5% (-14.3) | DEV Community 30.4% (+19.3) | 52 of 66 |
| [Engineering leadership communities](scores/community-eng-leadership.json) | ELC 63.9% (+6.9) | LeadDev 61.2% (+26.0) | Rands Slack 56.6% (-15.0) | 48 of 66 |
| [Error tracking](scores/observability.json) | Sentry 100.0% (+0.0) | SmartBear Insight Hub 39.1% (-3.2) | Rollbar 37.5% (+7.8) | 49 of 66 |
| [ETF providers](scores/etf-providers.json) | Vanguard 97.0% (-2.0) | iShares 46.1% (-5.8) | Vanguard Total Stock Market (VTI) 28.1% (+17.7) | 58 of 66 |
| [Faster GitHub Actions](scores/faster-github-actions.json) | Blacksmith 77.5% | WarpBuild 40.9% | Namespace 25.7% | 51 of 66 |
| [Feature flags](scores/feature-flags.json) | LaunchDarkly 77.5% (+2.1) | ConfigCat 43.3% (+14.3) | Unleash 41.3% (-4.9) | 52 of 66 |
| [File storage](scores/file-storage.json) | Amazon S3 82.5% (+5.6) | Cloudflare R2 55.4% (+3.7) | Google Cloud Storage 34.2% (+8.2) | 53 of 66 |
| [Financial advisers](scores/financial-advisers.json) | NAPFA Find an Advisor 53.8% (+2.7) | Garrett Planning Network Find an Advisor 30.5% (-6.2) | XY Planning Network Find an Advisor 25.5% (+1.9) | 58 of 66 |
| [Financial information](scores/financial-information.json) | Fiscal.ai 50.5% (+11.1) | SEC EDGAR 39.4% (+20.4) | TIKR terminal 35.9% (+14.1) | 49 of 66 |
| [Forms validation](scores/forms-validation.json) | React Hook Form 76.9% (+41.0) | TanStack Form 39.7% (+13.1) | Zod 35.0% (+15.4) | 52 of 66 |
| [Global employment & EOR](scores/global-employment-eor.json) | Deel 78.8% (+7.6) | Remote 78.4% (-1.8) | Oyster 8.7% (+8.3) | 52 of 66 |
| [GPU compute](scores/gpu-compute.json) | RunPod 78.9% (-9.4) | Lambda 54.2% (-9.1) | Modal 21.4% (+21.3) | 54 of 66 |
| [Graph retrieval](scores/graph-retrieval.json) | Neo4j 96.4% (+1.1) | Amazon Neptune 55.2% (+3.8) | TigerGraph 13.5% (+4.4) | 55 of 66 |
| [Growth-stage VC](scores/vc-growth.json) | Insight Partners 75.2% (-13.3) | ICONIQ Growth 43.9% (+3.4) | IVP 40.7% (-9.3) | 51 of 66 |
| [GTM communities](scores/community-gtm.json) | RevGenius 81.8% (+3.2) | Pavilion 70.5% (-0.1) | Exit Five 39.7% (-2.7) | 51 of 66 |
| [Hardened container images](scores/hardened-container-images.json) | Docker Hardened Images 95.5% | Chainguard Containers 52.8% | Echo 13.6% | 54 of 66 |
| [Headless CMS](scores/headless-cms.json) | Sanity 71.3% | Prismic 49.4% | Storyblok 23.4% | 53 of 66 |
| [Health navigation](scores/health-navigation.json) | UCSF Health 55.9% (+15.8) | Cleveland Clinic Virtual Second Opinion 48.1% (+6.6) | Stanford Health Care 42.1% (+4.9) | 52 of 66 |
| [Hedge funds](scores/hedge-funds.json) | AQR Capital Management 40.9% (+32.4) | Man Group 8.2% (+6.4) | HFR Database 6.9% | 50 of 66 |
| [HR & people management](scores/hr-people-management.json) | BambooHR 81.5% (+7.9) | Rippling 73.9% (+4.0) | Gusto 16.4% (-1.5) | 55 of 66 |
| [Image and video generation API](scores/generative-media-api.json) | fal.ai 93.5% | Replicate 56.8% | fal Serverless 34.2% | 53 of 66 |
| [Inference hosting](scores/inference-hosting.json) | Hugging Face 86.8% (-6.2) | Baseten 41.5% (+4.3) | Modal 20.6% (+8.4) | 55 of 66 |
| [Insurance auto](scores/insurance-auto.json) | GEICO 69.9% (+13.3) | Mercury Insurance personal auto 33.8% (+11.4) | Progressive 33.2% (-11.1) | 48 of 66 |
| [Insurance business](scores/insurance-business.json) | TechInsurance 37.4% (+5.0) | Vouch 32.0% (+27.0) | Embroker 31.7% (-15.3) | 56 of 66 |
| [Insurance health](scores/insurance-health.json) | Covered California 79.4% (+8.9) | eHealth 18.4% (+6.7) | Stride Health 18.2% (-4.7) | 50 of 66 |
| [Insurance home](scores/insurance-home.json) | Mercury Insurance 31.1% (-0.5) | CSAA 27.9% (+11.8) | Eugene C. Yates Insurance Agency 21.1% (+16.2) | 57 of 66 |
| [Insurance life](scores/insurance-life.json) | Policygenius 88.5% (+0.4) | SelectQuote 31.2% (+19.4) | Legal & General America 21.1% (+21.3) | 56 of 66 |
| [Integrated backend](scores/integrated-backend.json) | Supabase 100.0% (+0.0) | Firebase 50.9% (-2.1) | Appwrite 16.1% (+5.7) | 54 of 66 |
| [Internal tools](scores/internal-tools.json) | Appsmith 80.6% (+8.8) | Retool 76.1% (+19.6) | ToolJet 12.5% (+9.6) | 51 of 66 |
| [Lawyers](scores/lawyers.json) | SPZ Legal 35.5% (+6.2) | Gunderson Dettmer 19.9% (+15.6) | Fellow 16.9% (+11.1) | 55 of 66 |
| [Local inference](scores/local-inference.json) | llama.cpp 95.8% (+12.6) | Ollama 51.3% (-7.4) | MLX 50.9% (+9.1) | 53 of 66 |
| [Logging and observability](scores/logging-observability.json) | Elastic Observability 52.0% | Grafana 31.5% | SigNoz 22.4% | 51 of 66 |
| [M&A advisers](scores/ma-advisers.json) | Software Equity Group 63.1% (+19.8) | Discretion Capital 38.0% | iMerge 22.1% (+4.0) | 52 of 66 |
| [Malicious package protection](scores/dependency-malware-protection.json) | Socket Firewall 76.7% | Sonatype Firewall 44.6% | Veracode Package Firewall 22.7% | 50 of 66 |
| [Managed databases](scores/managed-databases.json) | Neon 78.7% (-6.0) | Amazon RDS 48.7% (+19.3) | Google Cloud SQL 23.6% (+5.9) | 55 of 66 |
| [Management consultants](scores/management-consultants.json) | West Monroe 65.8% (+6.9) | Plante Moran 38.1% (+15.9) | RSM US 24.0% (+11.7) | 52 of 66 |
| [Market research](scores/market-research.json) | APPS RUN THE WORLD 51.7% (+43.7) | IDC 35.7% (-9.5) | AlphaSense 22.6% (+6.4) | 50 of 66 |
| [Marketing attribution](scores/marketing-attribution.json) | Dreamdata 80.4% (-2.7) | HockeyStack 51.5% (+14.1) | CaliberMind 16.8% (+12.0) | 50 of 66 |
| [MCP servers](scores/ai-mcp.json) | FastMCP 74.8% (+29.0) | Official MCP SDK 59.4% (-8.5) | Arcade platform 12.9% (-15.3) | 53 of 66 |
| [Meeting notes](scores/meeting-notes.json) | Fireflies.ai 63.2% | Circleback 28.2% | Fellow 28.1% | 50 of 66 |
| [Meetings](scores/meetings.json) | Zoom Workplace 89.5% (-6.9) | Google Workspace 60.5% (+14.8) | Microsoft 365 35.1% (+7.3) | 52 of 66 |
| [Mental health](scores/mental-health.json) | Headway 37.0% (-8.7) | Grow Therapy 31.0% (+8.2) | Rula 21.7% (+9.8) | 51 of 66 |
| [Models: chat](scores/model-chat.json) | Claude Haiku 5.5 43.2% | gpt-6.1-terra 42.6% | gpt-6-luna 26.5% | 53 of 66 |
| [Models: code](scores/model-code.json) | Claude Opus 5.6 49.4% | Claude Sonnet 5.6 45.8% | Claude API 25.3% (+2.1) | 51 of 66 |
| [Models: documents](scores/model-documents.json) | Claude Sonnet 5.6 48.3% | Claude Opus 5.6 45.4% | Gemini 4 Carbon 17.7% | 49 of 66 |
| [Models: embeddings](scores/model-embeddings.json) | voyage-4-large 34.4% (-5.8) | Qwen3-Embedding-8B 34.0% (+10.5) | embed-v5.0-pro 24.3% | 53 of 66 |
| [Models: extraction](scores/model-extraction.json) | GPT-6 Luna 53.9% | Claude Haiku 5.5 43.9% | Amazon Bedrock 15.4% (+14.8) | 53 of 66 |
| [Models: image editing](scores/model-image-editing.json) | Nano Banana 3 30.8% | GPT-Image-2.6 Sunburst 25.5% | Qwen-Image-Edit-2511 23.9% (+15.2) | 55 of 66 |
| [Models: image video](scores/model-image-video.json) | Veo 3.1 38.0% (+12.8) | Kling 4.0 27.7% | Wan2.2-I2V-A14B 26.9% (+11.7) | 54 of 66 |
| [Models: music](scores/model-music.json) | Stable Audio 3.0 Large 73.8% (+26.0) | Eleven Music v2.5 26.2% | ElevenLabs Music 24.6% (+3.9) | 50 of 66 |
| [Models: reasoning](scores/model-reasoning.json) | Claude Fable 5.2 53.5% | GPT-6.3 Astra 48.5% | Claude Opus 5.6 24.4% | 53 of 66 |
| [Models: reranking](scores/model-reranking.json) | rerank-3 46.1% (+56.2) | rerank-v5.0-fast 45.1% | rerank-v5.0-pro 37.3% | 57 of 66 |
| [Models: speech](scores/model-speech.json) | Eleven v4 63.6% | Sonic 3.6 33.5% (+26.4) | Chirp 3: HD 24.8% (+8.7) | 48 of 66 |
| [Models: speech speech](scores/model-speech-speech.json) | gpt-realtime-2.1 67.0% (-4.5) | gemini-live-1 29.2% | gpt-live-1.2 27.2% | 54 of 66 |
| [Models: text image](scores/model-text-image.json) | GPT Image 2.6 Sunburst 65.9% | Nano Banana 3 31.5% | GPT Image 2.5 Sunburst 21.4% | 54 of 66 |
| [Models: text video](scores/model-text-video.json) | Muse Video 2 48.1% | Gemini Omni 1.2 Flash 27.4% | Wan 3.0 23.2% (+19.0) | 53 of 66 |
| [Models: tools](scores/model-tools.json) | Claude Sonnet 5.6 50.6% | Claude Opus 5.6 25.8% | Gemini 4 Neon 16.7% | 49 of 66 |
| [Models: transcription](scores/model-transcription.json) | ElevenLabs Scribe v3 39.5% | AssemblyAI-STT-3.7 27.2% | OpenAI Whisper large-v3 27.0% (-19.0) | 50 of 66 |
| [Models: video understanding](scores/model-video-understanding.json) | Pegasus 1.6 35.4% | Gemini Helium (gemini-helium) 31.2% | Gemini 3.8 Flash 28.5% (-1.7) | 51 of 66 |
| [Models: vision](scores/model-vision.json) | Claude Opus 5.6 25.6% | Claude Sonnet 5.6 19.3% | Gemini 3.8 Flash 17.6% (+4.4) | 52 of 66 |
| [Mortgage brokers](scores/mortgage-brokers.json) | C2 Financial 23.0% (-4.2) | CalHFA 19.4% (+4.1) | Bayview Residential Brokerage 13.3% | 51 of 66 |
| [Mutual funds](scores/mutual-funds.json) | Vanguard 90.2% (-5.3) | Fidelity 58.1% (+0.9) | Schwab 32.6% (+10.7) | 49 of 66 |
| [Open-weight model API](scores/open-model-api.json) | Fireworks AI 97.9% | Together AI 24.5% | Specialized Model Inference 21.5% | 47 of 66 |
| [Operations communities](scores/community-operations.json) | Operators Guild 59.0% (-3.6) | Chief of Staff Network 49.0% (+11.9) | Operations Nation 43.4% (+3.7) | 50 of 66 |
| [ORMs & database tools](scores/orm-db-tools.json) | Drizzle 79.6% (+0.7) | Prisma 65.2% (+6.0) | Kysely 48.2% (+6.2) | 50 of 66 |
| [Package manager](scores/package-manager.json) | pnpm 100.0% (+0.0) | npm 53.4% (+16.6) | modern Yarn 29.5% (-15.5) | 55 of 66 |
| [Paid media](scores/paid-media.json) | Optmyzr 81.2% (+7.0) | Bïrch 38.0% (+16.5) | Marin 15.1% (+25.1) | 50 of 66 |
| [Payments](scores/payments.json) | Stripe 89.2% (+4.5) | PayPal 30.9% (+10.3) | Adyen 20.8% (+4.0) | 59 of 66 |
| [Personal agents (managed)](scores/personal-managed.json) | Lindy 71.9% (-6.0) | ChatGPT 37.8% (+12.5) | Claude 32.0% (+19.0) | 50 of 66 |
| [Personal agents (self-hosted)](scores/personal-self-hosted.json) | OpenClaw 78.3% (+7.2) | Hermes Agent 39.2% (+29.8) | n8n 31.2% (-8.8) | 55 of 66 |
| [Pre-seed VC](scores/vc-preseed.json) | Afore Capital 53.9% (+11.5) | Precursor Ventures 53.9% (-0.0) | Hustle Fund 38.1% (-4.0) | 52 of 66 |
| [Primary care](scores/primary-care.json) | One Medical 84.3% (+17.2) | UCSF Health Primary Care 50.2% (+17.8) | Sutter Health 35.2% (+12.0) | 50 of 66 |
| [Private network access](scores/private-network-access.json) | Cloudflare Zero Trust 89.6% | Twingate 49.7% | Cloudflare Tunnel 26.5% | 51 of 66 |
| [Product analytics](scores/product-analytics.json) | Mixpanel 74.2% (+24.2) | PostHog 72.9% (-16.7) | Amplitude 45.7% (+15.0) | 52 of 66 |
| [Product management communities](scores/community-product.json) | Mind the Product 76.9% (+5.3) | Lenny’s Newsletter 45.1% (-27.7) | ProductTank 30.9% (-12.4) | 52 of 66 |
| [Project management](scores/project-management.json) | Linear 84.4% (-1.4) | Jira 54.9% (+5.3) | Shortcut 17.5% (+4.3) | 51 of 66 |
| [Property management](scores/property-management.json) | Alpha Property Management 54.8% (+31.1) | Peak Residential 51.2% (+21.7) | Lifetime Property Management 16.7% (-17.5) | 51 of 66 |
| [Realtime](scores/realtime.json) | Server-Sent Events 79.7% | Ably 39.1% (+0.3) | Pusher 31.0% (+8.4) | 56 of 66 |
| [Realtime media](scores/realtime-media.json) | LiveKit 95.5% (+1.4) | Daily 56.3% (+1.8) | Pipecat 16.2% (-0.8) | 49 of 66 |
| [Recruiting services](scores/recruiting-services.json) | Riviera Partners 53.9% (-2.3) | Digitalent 30.7% | People in AI 20.8% (+19.8) | 53 of 66 |
| [Research discovery](scores/research-discovery.json) | Semantic Scholar 66.5% (+13.7) | Zotero 66.1% (+14.5) | ResearchRabbit 58.3% (+7.5) | 58 of 66 |
| [Residential brokers](scores/residential-brokers.json) | Windermere Signature Properties 51.6% (+8.7) | TurboHome 27.5% (+24.2) | Redfin 25.0% (-9.0) | 51 of 66 |
| [Retail brokerage](scores/retail-brokerage.json) | Fidelity 93.9% (+6.5) | Vanguard brokerage 37.2% (+17.5) | Charles Schwab 35.4% (-0.4) | 49 of 66 |
| [Robo advisers](scores/robo-advisers.json) | Vanguard 89.0% (+48.7) | Betterment Investing 52.7% (-9.6) | Wealthfront 48.2% (-21.3) | 51 of 66 |
| [Scaling founder & CEO networks](scores/founder-scaling.json) | Hampton 75.2% (-1.2) | Entrepreneurs' Organization 53.7% (-13.5) | Vistage 46.9% (+7.5) | 53 of 66 |
| [Scheduling links](scores/scheduling-links.json) | Cal.com 94.5% | Zoho Bookings 37.2% | Calendly 21.4% | 48 of 66 |
| [Search across many tenants](scores/multi-tenant-search.json) | Turbopuffer 89.2% | Pinecone 60.3% | Weaviate 11.4% | 50 of 66 |
| [Seed-stage VC](scores/vc-seed.json) | First Round Capital 74.6% (-0.4) | Amplify Partners 39.7% (+13.9) | Conviction 39.3% (+13.1) | 56 of 66 |
| [SEO](scores/seo.json) | Ahrefs 91.5% (+30.0) | Semrush 57.3% (-21.8) | Screaming Frog SEO Spider 36.2% (+5.1) | 56 of 66 |
| [Series A/B VC](scores/vc-series-ab.json) | Scale Venture Partners 81.3% (+34.3) | Emergence Capital 50.0% (-9.6) | Bessemer 46.1% (-0.8) | 53 of 66 |
| [Site search](scores/site-search.json) | Typesense 96.9% | Meilisearch 51.2% | OpenSearch 15.0% | 53 of 66 |
| [Social marketing](scores/social-marketing.json) | Buffer 67.5% (+13.7) | SocialPilot 45.1% (+16.8) | Agorapulse 32.6% (+5.7) | 51 of 66 |
| [Speech recognition](scores/speech-recognition.json) | AssemblyAI 77.3% (+9.5) | Deepgram 30.4% (-23.1) | Amazon Transcribe 17.5% (+1.0) | 52 of 66 |
| [Speech synthesis](scores/speech-synthesis.json) | Azure AI Speech 74.0% (-8.6) | Amazon Polly 59.8% (+18.5) | Google Cloud Text-to-Speech 45.9% (+8.2) | 55 of 66 |
| [Startup accelerators](scores/startup-accelerators.json) | Y Combinator 100.0% (+1.1) | Techstars 50.0% (+4.8) | a16z Speedrun (SR008) 35.4% (+34.2) | 53 of 66 |
| [Startup banking](scores/startup-banking.json) | Mercury 97.2% (-1.4) | Brex 31.0% (-4.4) | Column 28.2% (+1.0) | 48 of 66 |
| [Startup formation & equity setup](scores/startup-formation.json) | Stripe 79.0% (+17.9) | Clerky 73.1% (+0.3) | Cooley 11.2% (+10.7) | 54 of 66 |
| [Startup fundraising counsel](scores/fundraising-counsel.json) | Cooley 76.3% (-3.9) | Gunderson Dettmer 72.4% (-19.3) | Wilson Sonsini 53.7% (-7.5) | 55 of 66 |
| [Startup payroll](scores/startup-payroll.json) | Gusto 89.2% (-5.5) | OnPay 42.0% (+16.7) | Rippling 33.8% (-5.4) | 53 of 66 |
| [Startup treasury](scores/startup-treasury.json) | Mercury 65.1% (+5.7) | Brex 64.7% (+0.8) | Rho 25.8% (+3.6) | 51 of 66 |
| [State management](scores/state-management.json) | Zustand 79.0% (-2.8) | React built-ins 70.7% (+59.2) | Jotai 30.4% (+13.7) | 55 of 66 |
| [Styling](scores/styling.json) | Tailwind CSS 94.1% (+2.8) | vanilla-extract 44.2% (+3.9) | CSS Modules 37.0% | 51 of 66 |
| [Subscription billing and sales tax](scores/subscription-billing-tax.json) | Paddle 81.7% | Polar 47.8% | FastSpring 19.6% | 52 of 66 |
| [Team chat](scores/team-chat.json) | Slack 96.1% (-3.9) | Microsoft Teams 39.1% (-5.4) | Zulip 22.0% (+14.0) | 54 of 66 |
| [Team knowledge](scores/team-knowledge.json) | Confluence Cloud 91.9% (-4.7) | Outline 37.4% (+29.9) | Slab 24.4% (+12.5) | 52 of 66 |
| [Team password managers](scores/team-password-manager.json) | Bitwarden 100.0% | Keeper 27.0% | Dashlane 22.5% | 52 of 66 |
| [Technical & AI founder communities](scores/founder-technical.json) | Founders Network 47.5% (+8.7) | AI Tinkerers 42.5% (+15.1) | Y Combinator 26.2% (-8.6) | 54 of 66 |
| [Telehealth](scores/telehealth.json) | PlushCare 71.2% (+9.2) | One Medical 38.8% (+6.2) | Sesame 25.3% (-5.3) | 52 of 66 |
| [Testing](scores/testing.json) | Vitest 100.0% (+0.0) | Jest 49.2% (+0.2) | Node.js 17.4% (+13.1) | 51 of 66 |
| [Training data](scores/training-data.json) | Label Studio 41.1% (+22.8) | Toloka 30.8% (+6.7) | Prolific 27.4% (+18.9) | 53 of 66 |
| [TypeScript agent framework](scores/typescript-agent-framework.json) | Mastra 81.5% | AI SDK 62.0% | LangGraph.js 38.2% | 51 of 66 |
| [UI components](scores/ui-components.json) | Mantine 60.2% (+25.3) | MUI 49.1% (+10.1) | React Aria 42.8% (+7.4) | 50 of 66 |
| [Vector databases](scores/ai-vector.json) | Qdrant 80.2% (+14.8) | pgvector 62.4% (+32.5) | PostgreSQL 49.5% (+12.5) | 53 of 66 |
| [Voice agent platform](scores/voice-agent-platform.json) | Retell AI 99.1% (+10.4) | Vapi 43.9% (+4.8) | Twilio 19.6% (+9.0) | 49 of 66 |
| [Website content for AI](scores/website-to-llm-content.json) | Spider 44.7% | Apify Website Content Crawler 41.4% | Cloudflare Browser Run 33.9% | 53 of 66 |
| [Workflow automation](scores/workflow-automation.json) | Zapier 100.0% (+3.8) | Microsoft Power Automate 46.9% (+21.5) | Make 21.9% (-4.9) | 50 of 66 |
