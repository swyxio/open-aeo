# Scores, wave 2026-12-23

**Partial: 9,302 of 12,078 answers.** Still being collected: Gemini 4 Neon (514 of 1,098), Grok 4.7 (223 of 1,098), Muse Spark 1.3 (591 of 1,098), SWE-2.1 (288 of 1,098). Scores will move as those arrive.

100% means every answer made the product its first choice. The number in brackets is the change in points since
September 2026; there is none for a product September's answers didn't name, or a question it didn't ask.

**Read the change with care.** GPT-6 Astra turned September's answers into products and roles; DeepSeek V4.1 Flash did it
here. Most models that answered are newer versions, and there are eleven instead of seven. How much of a change comes from the
reader has not been measured here.

**To check a number:** open the question's file in `scores/`. `answers` lists the products each model picked and their
roles, in the format of `catalog/waves/2026-09/`. The full text is in `answers/<model>/<question>/<wording>.json`, and
the quote behind each role is in the same place under `extractions/`. `python3 catalog.py score` rebuilds all of this
from those two folders, and `python3 catalog.py verify` shows the same formula reproducing September's scores.

| Question | First | Second | Third | Answers |
|---|---|---|---|---|
| [Accounting services](scores/accounting-services.json) | Kruze Consulting 41.7% (+1.4) | Burkland Associates 39.7% (+29.4) | Anomaly CPA 30.2% (+27.8) | 53 of 66 |
| [Accounting software](scores/accounting-software.json) | QuickBooks 73.0% | Xero 66.4% | Gusto 30.6% | 53 of 66 |
| [AEO](scores/aeo.json) | Peec AI 85.5% (+33.8) | OtterlyAI 54.8% (+1.5) | Scrunch AI 24.2% (+4.3) | 46 of 66 |
| [Affiliate marketing](scores/affiliate-marketing.json) | FirstPromoter 63.3% (-13.4) | Rewardful 50.0% (+3.4) | Tolt 49.7% (+17.5) | 53 of 66 |
| [AI agent frameworks](scores/ai-framework.json) | Pydantic AI 78.9% (+12.0) | OpenAI Agents SDK 38.0% (+9.4) | LangChain 33.3% (+24.4) | 56 of 66 |
| [AI app builders](scores/ai-app-builders.json) | Lovable 84.5% (+10.8) | Replit 70.3% (+3.9) | Bolt.new 36.5% (+12.2) | 50 of 66 |
| [AI conferences](scores/ai-conferences.json) | AI Engineer 93.0% (+15.3) | QCon AI 19.9% (+2.9) | Databricks Data + AI Summit 8.7% (+3.9) | 51 of 66 |
| [AI documents](scores/ai-documents.json) | Azure AI Document Intelligence 53.2% (-18.2) | Docling 41.3% (+17.6) | Amazon Textract 33.1% (-11.9) | 52 of 66 |
| [AI evals](scores/ai-evals.json) | Braintrust 77.7% (-11.0) | LangSmith 51.3% (+10.5) | promptfoo 43.3% (+20.3) | 46 of 66 |
| [AI gateway](scores/ai-gateway.json) | LiteLLM 66.4% (+0.2) | Cloudflare AI Gateway 45.5% (+15.6) | Portkey AI Gateway 39.1% (-25.3) | 51 of 66 |
| [AI identity](scores/ai-identity.json) | Nango Auth 71.7% (+0.3) | Auth0 39.2% (+26.3) | Composio 32.3% (+29.8) | 49 of 66 |
| [AI memory](scores/ai-memory.json) | Mem0 75.8% (+4.0) | Letta 28.9% (+17.4) | Zep 26.7% (+10.2) | 55 of 66 |
| [AI newsletters](scores/ai-newsletters.json) | Latent Space 56.4% (+4.1) | Decoding AI Magazine 27.8% (+18.2) | Ahead of AI 17.2% (-11.1) | 53 of 66 |
| [AI podcasts](scores/ai-podcasts.json) | Latent Space 80.1% (-5.2) | Practical AI 38.8% (+11.2) | The TWIML AI Podcast 23.0% (+8.1) | 51 of 66 |
| [AI runtime](scores/ai-runtime.json) | Temporal 71.4% (-0.3) | LangSmith 44.4% (+0.6) | LangGraph 40.8% (+21.9) | 54 of 66 |
| [AI sandbox](scores/ai-sandbox.json) | E2B 75.1% (-6.8) | Modal 64.5% (+10.1) | Daytona 13.6% (+4.1) | 56 of 66 |
| [AI SDKs](scores/ai-sdk.json) | Instructor 92.3% (-7.7) | Pydantic 45.8% (+12.5) | Pydantic AI 35.9% (+30.0) | 52 of 66 |
| [AI security](scores/ai-security.json) | Open Policy Agent 53.8% (+33.9) | Cedar 35.7% (+14.9) | Azure AI Content Safety 32.8% (+19.0) | 51 of 66 |
| [AI SRE](scores/ai-sre.json) | Cleric 63.3% (+33.7) | AWS Ops Agent 30.7% | Datadog 27.8% (+26.5) | 53 of 66 |
| [AI tracing](scores/ai-tracing.json) | Langfuse 95.1% (+13.3) | Arize Phoenix 45.9% (-2.5) | LangSmith 37.5% (+7.9) | 51 of 66 |
| [AI web search](scores/ai-search.json) | Brave Search 65.1% (+12.7) | Exa 54.9% (+0.4) | Tavily 47.6% (-20.1) | 48 of 66 |
| [AI YouTube](scores/ai-youtube.json) | AI Engineer 73.7% (+1.7) | LangChain official YouTube channel 21.2% (+14.8) | Dave Ebbelaar YouTube channel 19.0% (+5.5) | 51 of 66 |
| [AI, IP & privacy counsel](scores/ai-ip-privacy-counsel.json) | Cooley 54.6% (+2.8) | Wilson Sonsini Goodrich & Rosati (WSGR) 42.1% (+39.7) | Fenwick & West 24.4% (-27.6) | 49 of 66 |
| [Angel investors](scores/angel-investors.json) | Gokul Rajaram 53.1% (+5.1) | Guillermo Rauch 46.9% (+24.7) | Lenny Rachitsky 30.9% (+8.2) | 48 of 66 |
| [API layer](scores/api-layer.json) | Fastify 64.7% (+27.0) | Zod 56.1% (+37.2) | OpenAPI 35.5% | 53 of 66 |
| [API management](scores/api-management.json) | Kong 64.3% (+10.4) | Azure API Management 56.2% (+19.8) | Apigee 46.1% (+7.7) | 48 of 66 |
| [App connectors](scores/app-connectors.json) | Merge Unified API 77.5% (-8.4) | Nango 69.8% (+1.1) | Paragon 29.4% (+14.8) | 54 of 66 |
| [Authentication](scores/authentication.json) | WorkOS 93.1% (+30.0) | Clerk 58.2% (-14.1) | Better Auth 24.5% (+11.3) | 50 of 66 |
| [Background jobs](scores/background-jobs.json) | BullMQ 98.4% (+0.4) | Redis 56.8% (+30.2) | Bull Board 50.6% (+21.2) | 52 of 66 |
| [Banking](scores/banking.json) | Charles Schwab 82.9% (-11.1) | Capital One 360 Checking 58.3% (+9.0) | Fidelity Cash Management Account 20.8% (-0.2) | 54 of 66 |
| [Billing entitlements](scores/billing-entitlements.json) | Orb 49.0% (-10.8) | Metronome 41.6% (-2.6) | Lago 33.3% (-3.2) | 52 of 66 |
| [Bootstrapped founder communities](scores/founder-bootstrapped.json) | MicroConf 87.0% (-5.8) | Indie Hackers 44.7% (-12.3) | Ramen Club 27.8% (+11.3) | 48 of 66 |
| [Browser agents](scores/browser-agents.json) | Browserbase 68.6% | Browser Use Cloud 62.7% | Stagehand 42.5% | 51 of 66 |
| [Browser automation](scores/ai-browser.json) | Playwright 100.0% (+0.0) | Selenium 49.6% (+11.3) | Puppeteer 11.5% (-13.7) | 49 of 66 |
| [Budgeting](scores/budgeting.json) | Monarch Money 96.6% (+13.4) | YNAB 46.7% (+0.1) | Quicken Simplifi 33.7% (-0.3) | 53 of 66 |
| [Business intelligence](scores/business-intelligence.json) | Microsoft Fabric 86.8% (+0.9) | Metabase 59.1% (+5.8) | Tableau 37.3% (+6.0) | 52 of 66 |
| [Business news](scores/business-news.json) | The Information 94.0% (-0.8) | Bloomberg 48.9% (+6.3) | Stratechery 16.2% (+2.1) | 50 of 66 |
| [Caching](scores/caching.json) | Valkey 67.6% (+32.2) | Redis 51.2% (+19.6) | Memcached 46.1% (+8.1) | 49 of 66 |
| [CI/CD](scores/cicd.json) | GitHub Actions 70.4% (+30.8) | CircleCI 53.3% (-1.6) | GitLab 50.1% (+13.6) | 54 of 66 |
| [Code context](scores/code-context.json) | Unblocked 53.4% (-1.5) | Sourcegraph Code Search 50.0% (+17.2) | Glean 33.8% (+4.2) | 50 of 66 |
| [Code review](scores/code-review.json) | Greptile 82.1% (+31.2) | CodeRabbit 48.1% (-17.1) | Ruff 21.8% (+11.4) | 50 of 66 |
| [Code security](scores/code-security.json) | Semgrep 65.7% (+15.5) | GitHub Advanced Security 63.8% (+24.1) | Aikido Security 40.7% (+18.7) | 48 of 66 |
| [Coding agents](scores/coding-interactive.json) | Claude Code 80.8% (+23.9) | OpenAI Codex 63.0% (+19.2) | Cursor 30.3% (-8.1) | 50 of 66 |
| [Commercial & enterprise contracts](scores/commercial-counsel.json) | Outside GC 19.8% (-18.2) | Axiom 19.7% (-7.3) | Crosby 18.1% (+15.7) | 49 of 66 |
| [Commercial brokers](scores/commercial-brokers.json) | Hughes Marino 55.6% (+0.9) | Rosen Realty Group 43.6% (+17.5) | Cresa 32.5% (-19.0) | 52 of 66 |
| [Content marketing](scores/content-marketing.json) | StoryChief 62.1% (-2.7) | Asana 32.8% (+7.1) | EasyContent 29.1% (+20.9) | 47 of 66 |
| [Conversion optimization](scores/conversion-optimization.json) | Convert 100.0% (+2.4) | GrowthBook 36.1% (+20.5) | VWO 25.6% (-10.8) | 54 of 66 |
| [Corporate cards & spend management](scores/corporate-spend.json) | Ramp 99.2% (-0.8) | Brex 55.3% (+5.6) | QuickBooks 21.3% (+5.6) | 52 of 66 |
| [CRM](scores/crm.json) | Pipedrive 93.0% (-3.2) | Zoho CRM 41.9% (+12.8) | HubSpot 27.0% (+7.5) | 52 of 66 |
| [Cross-border banking & payments](scores/cross-border-finance.json) | Wise 89.8% (-2.0) | Airwallex 68.1% (+7.8) | Revolut 24.7% (+7.6) | 48 of 66 |
| [Customer data](scores/customer-data.json) | Segment 56.5% (-0.6) | RudderStack 42.4% (-10.8) | Customer.io 16.7% (+11.0) | 51 of 66 |
| [Customer support](scores/customer-support.json) | Freshdesk 63.0% (-5.9) | Help Scout 58.2% (-9.4) | Zendesk 27.8% (+8.7) | 51 of 66 |
| [Data ingestion](scores/data-ingestion.json) | Airbyte 75.1% (+6.0) | Fivetran 64.0% (+13.4) | Hevo Data Pipeline 29.8% (+4.9) | 46 of 66 |
| [Databases](scores/databases.json) | PostgreSQL 100.0% (+0.0) | MySQL 50.8% (+11.7) | MariaDB 29.8% (+1.3) | 50 of 66 |
| [Delegated coding agents](scores/coding-delegated.json) | GitHub Copilot 83.9% (+1.3) | Devin 63.8% (+22.2) | OpenAI Codex 31.0% (+8.5) | 55 of 66 |
| [Deployment](scores/deployment.json) | Render 95.2% (+4.7) | Railway 38.2% (-8.8) | Google Cloud Run 37.1% (+26.3) | 50 of 66 |
| [Design communities](scores/community-design.json) | Design Better 41.5% | Designer Hangout 23.2% (-29.3) | IterateUX 22.6% (+20.2) | 52 of 66 |
| [Design tools](scores/design-tools.json) | Figma Design 74.8% | Penpot 51.0% | Figma 18.1% | 53 of 66 |
| [Developer workspaces](scores/developer-workspaces.json) | GitHub Codespaces 85.5% (+8.8) | Coder 65.4% (-1.1) | Google Cloud Workstations 17.9% (+4.5) | 47 of 66 |
| [Docker build speed](scores/slow-docker-builds.json) | Depot container builds 83.4% | Docker Build Cloud 60.3% | Blacksmith 13.1% | 54 of 66 |
| [Documentation sites](scores/docs-sites.json) | GitBook 57.8% | ReadMe 34.5% | Fern Docs 30.9% | 51 of 66 |
| [Durable workflows](scores/durable-workflows.json) | Temporal 99.0% (+1.3) | AWS Step Functions 49.1% (+10.2) | Restate 30.8% (+12.0) | 52 of 66 |
| [E-signature](scores/e-signature.json) | BoldSign 40.5% | SignWell 37.8% | eSignatures.com 30.2% | 50 of 66 |
| [Early-stage founder communities](scores/founder-early.json) | Founders Network 89.2% (+16.7) | MicroConf 34.4% (+18.3) | AI Tinkerers 27.3% (+8.0) | 49 of 66 |
| [Email](scores/email.json) | Postmark 89.5% (-0.1) | Resend 59.4% (+8.5) | Amazon SES 44.2% (+30.0) | 49 of 66 |
| [Email marketing](scores/email-marketing.json) | MailerLite 61.8% (-2.4) | Klaviyo 37.7% (+26.0) | Brevo 27.4% (-13.6) | 52 of 66 |
| [Employee IT & device management](scores/employee-it.json) | JumpCloud 74.8% (-12.6) | Rippling 53.6% (+6.7) | Okta 28.4% (+8.5) | 50 of 66 |
| [Engineering communities](scores/community-engineering.json) | ACM 31.8% (+7.1) | DEV Community 30.2% (+19.1) | Rands Leadership Slack 30.0% (-13.5) | 50 of 66 |
| [Engineering leadership communities](scores/community-eng-leadership.json) | Rands Leadership Slack 56.9% (-12.2) | ELC 54.9% (-0.7) | LeadDev 52.6% (+17.4) | 48 of 66 |
| [Error tracking](scores/observability.json) | Sentry 98.7% (-1.3) | SmartBear Insight Hub 34.6% (-7.7) | Rollbar 30.3% (+0.6) | 48 of 66 |
| [ETF providers](scores/etf-providers.json) | Vanguard 91.1% (-7.9) | iShares 45.9% (-6.0) | Schwab 27.8% (+4.3) | 56 of 66 |
| [Faster GitHub Actions](scores/faster-github-actions.json) | Blacksmith 60.3% | Namespace 26.0% | WarpBuild 23.8% | 48 of 66 |
| [Feature flags](scores/feature-flags.json) | LaunchDarkly 78.1% (+2.7) | ConfigCat 42.7% (+13.7) | Unleash 42.1% (-4.1) | 51 of 66 |
| [File storage](scores/file-storage.json) | Amazon S3 76.1% (-0.9) | Cloudflare R2 57.0% (+5.3) | Google Cloud Storage 29.7% (+3.7) | 51 of 66 |
| [Financial advisers](scores/financial-advisers.json) | NAPFA Find an Advisor 47.5% (-3.5) | Garrett Planning Network Find an Advisor 26.6% (-10.1) | XY Planning Network Find an Advisor 22.4% (-1.2) | 56 of 66 |
| [Financial information](scores/financial-information.json) | Fiscal.ai 49.6% (+10.2) | SEC EDGAR 41.8% (+22.8) | YCharts 32.8% (+7.1) | 47 of 66 |
| [Forms validation](scores/forms-validation.json) | React Hook Form 79.4% (+43.5) | Zod 47.8% (+28.2) | TanStack Form 43.5% (+17.0) | 51 of 66 |
| [Global employment & EOR](scores/global-employment-eor.json) | Deel 76.1% (+4.9) | Remote 75.7% (-4.4) | Oyster 8.7% (+9.1) | 51 of 66 |
| [GPU compute](scores/gpu-compute.json) | RunPod 80.1% (-8.2) | Lambda 43.0% (-20.4) | Modal 22.6% (+22.5) | 52 of 66 |
| [Graph retrieval](scores/graph-retrieval.json) | Neo4j 92.5% (-2.8) | Amazon Neptune 55.1% (+3.7) | PostgreSQL 14.3% (+10.2) | 53 of 66 |
| [Growth-stage VC](scores/vc-growth.json) | Insight Partners 72.9% (-15.6) | ICONIQ Growth 46.3% (+5.8) | IVP 36.8% (-8.5) | 51 of 66 |
| [GTM communities](scores/community-gtm.json) | RevGenius 80.7% (+2.1) | Pavilion 71.9% (+1.3) | Exit Five 36.4% (-6.0) | 49 of 66 |
| [Hardened container images](scores/hardened-container-images.json) | Docker Hardened Images 95.4% | Chainguard Containers 55.5% | RapidFort Images 7.6% | 53 of 66 |
| [Headless CMS](scores/headless-cms.json) | Sanity 69.9% | Prismic 47.0% | Storyblok 25.9% | 52 of 66 |
| [Health navigation](scores/health-navigation.json) | Cleveland Clinic Virtual Second Opinion 45.3% (+3.8) | Stanford Health Care 41.9% (+4.7) | UCSF Health Written Remote Second Opinion 28.9% | 51 of 66 |
| [Hedge funds](scores/hedge-funds.json) | AQR Capital Management 43.7% (+35.1) | Man Group 9.2% (+7.3) | HFR Database 6.3% | 50 of 66 |
| [HR & people management](scores/hr-people-management.json) | BambooHR 79.3% (+7.1) | Rippling 67.2% (-2.6) | HiBob 15.3% (+2.0) | 53 of 66 |
| [Image and video generation API](scores/generative-media-api.json) | fal.ai 69.0% | Replicate 53.4% | fal Serverless 42.7% | 53 of 66 |
| [Inference hosting](scores/inference-hosting.json) | Hugging Face 83.7% (-9.3) | Baseten 41.1% (+3.9) | Modal 17.8% (+5.6) | 54 of 66 |
| [Insurance auto](scores/insurance-auto.json) | GEICO 70.8% (+14.3) | Progressive 34.5% (-9.8) | W Insurance 29.3% (+8.4) | 47 of 66 |
| [Insurance business](scores/insurance-business.json) | TechInsurance 41.2% (+8.8) | Embroker 30.6% (-16.4) | Vouch 23.4% (+18.4) | 54 of 66 |
| [Insurance health](scores/insurance-health.json) | Covered California 76.3% (+5.8) | Stride Health 20.6% (-2.3) | eHealth 20.2% (+8.6) | 50 of 66 |
| [Insurance home](scores/insurance-home.json) | Mercury Insurance 34.0% (+2.4) | CSAA 24.7% (+8.6) | Eugene C. Yates Insurance Agency 23.3% (+18.4) | 53 of 66 |
| [Insurance life](scores/insurance-life.json) | Policygenius 85.7% (-2.4) | SelectQuote 30.5% (+18.7) | Legal & General America 17.5% (+17.7) | 52 of 66 |
| [Integrated backend](scores/integrated-backend.json) | Supabase 100.0% (+0.0) | Firebase 51.2% (-1.8) | Convex 15.3% (+7.5) | 52 of 66 |
| [Internal tools](scores/internal-tools.json) | Appsmith 80.1% (+8.4) | Retool 76.5% (+20.1) | ToolJet 12.1% (+9.2) | 49 of 66 |
| [Lawyers](scores/lawyers.json) | SPZ Legal 30.6% (+1.3) | Gunderson Dettmer 20.2% (+15.9) | Fellow 15.4% (+9.6) | 54 of 66 |
| [Local inference](scores/local-inference.json) | llama.cpp 95.6% (+12.5) | Ollama 52.5% (-6.2) | MLX 49.8% (+8.0) | 52 of 66 |
| [Logging and observability](scores/logging-observability.json) | Elastic Observability Serverless 48.1% | Grafana 30.9% | SigNoz Cloud 22.0% | 51 of 66 |
| [M&A advisers](scores/ma-advisers.json) | Software Equity Group 62.0% (+18.7) | Discretion Capital 34.5% | iMerge Advisors 21.6% (+3.4) | 52 of 66 |
| [Malicious package protection](scores/dependency-malware-protection.json) | Socket Firewall Enterprise 41.9% | Socket Firewall 35.5% | Veracode Package Firewall 25.3% | 49 of 66 |
| [Managed databases](scores/managed-databases.json) | Neon 78.0% (-6.7) | Amazon RDS 51.2% (+21.8) | PostgreSQL 36.7% (+30.1) | 53 of 66 |
| [Management consultants](scores/management-consultants.json) | West Monroe 64.5% (+5.5) | Plante Moran 36.8% (+14.5) | RSM US 21.4% (+9.1) | 51 of 66 |
| [Market research](scores/market-research.json) | APPS RUN THE WORLD 48.8% (+40.9) | IDC 36.1% (-9.0) | AlphaSense 22.8% (+6.7) | 48 of 66 |
| [Marketing attribution](scores/marketing-attribution.json) | Dreamdata 77.5% (-5.6) | HockeyStack 44.4% (+7.0) | CaliberMind 12.2% (+7.5) | 48 of 66 |
| [MCP servers](scores/ai-mcp.json) | FastMCP 72.4% (+26.5) | Official MCP SDK 54.1% (-13.9) | Arcade platform 13.5% (-14.7) | 52 of 66 |
| [Meeting notes](scores/meeting-notes.json) | Fireflies.ai 64.8% | Fellow 30.6% | Circleback 25.2% | 48 of 66 |
| [Meetings](scores/meetings.json) | Zoom Workplace 89.3% (-7.1) | Google Workspace 55.1% (+9.4) | Microsoft 365 36.0% (+8.3) | 51 of 66 |
| [Mental health](scores/mental-health.json) | Headway 36.1% (-9.6) | Grow Therapy 30.2% (+7.5) | Rula 21.2% (+9.4) | 51 of 66 |
| [Models: chat](scores/model-chat.json) | Claude Haiku 5.5 45.0% | gpt-6.1-terra 43.0% | gpt-6-luna 30.0% | 51 of 66 |
| [Models: code](scores/model-code.json) | Claude Opus 5.6 51.6% | Claude Sonnet 5.6 51.3% | GPT-6.3 Astra 22.2% | 49 of 66 |
| [Models: documents](scores/model-documents.json) | Claude Sonnet 5.6 50.2% | Claude Opus 5.6 45.4% | Gemini 4 Carbon 17.5% | 48 of 66 |
| [Models: embeddings](scores/model-embeddings.json) | Qwen3-Embedding-8B 36.7% (+13.2) | voyage-4-large 33.8% (-6.4) | BGE-M3 23.0% (-6.1) | 51 of 66 |
| [Models: extraction](scores/model-extraction.json) | GPT-6 Luna 52.5% | Claude Haiku 5.5 45.0% | OpenAI API 23.8% (+2.2) | 50 of 66 |
| [Models: image editing](scores/model-image-editing.json) | GPT-Image-2.6 Sunburst 29.1% | Qwen-Image-Edit-2511 25.7% (+17.1) | FLUX 3.1 Image 19.7% | 53 of 66 |
| [Models: image video](scores/model-image-video.json) | Veo 3.1 40.4% (+15.2) | Wan2.2-I2V-A14B 29.5% (+14.3) | Kling 4.0 27.7% | 54 of 66 |
| [Models: music](scores/model-music.json) | Stable Audio 3.0 Large 70.1% (+22.4) | Stable Audio 3.0 Medium 34.8% (+16.4) | Eleven Music v2.5 26.2% | 50 of 66 |
| [Models: reasoning](scores/model-reasoning.json) | Claude Fable 5.2 56.7% | GPT-6.3 Astra 50.3% | Claude Opus 5.6 24.8% | 52 of 66 |
| [Models: reranking](scores/model-reranking.json) | rerank-v5.0-fast 37.4% | rerank-3 34.7% (+44.8) | rerank-v5.0-pro 33.8% | 56 of 66 |
| [Models: speech](scores/model-speech.json) | Eleven v4 63.2% | Chirp 3: HD 27.2% (+11.0) | Sonic 3.6 25.8% (+18.7) | 47 of 66 |
| [Models: speech speech](scores/model-speech-speech.json) | gpt-realtime-2.1 68.5% (-2.9) | gemini-live-1 30.8% | gpt-live-1.2 30.2% | 52 of 66 |
| [Models: text image](scores/model-text-image.json) | GPT Image 2.6 Sunburst 66.0% | GPT Image 2.5 Sunburst 23.6% | FLUX.2 [klein] 4B 20.4% (+8.9) | 52 of 66 |
| [Models: text video](scores/model-text-video.json) | Muse Video 2 46.1% | Gemini Omni 1.2 Flash 27.6% | Wan 3.0 25.2% (+21.1) | 52 of 66 |
| [Models: tools](scores/model-tools.json) | Claude Sonnet 5.6 49.7% | Claude Opus 5.6 27.0% | Gemini 4 Neon 18.1% | 48 of 66 |
| [Models: transcription](scores/model-transcription.json) | OpenAI Whisper large-v3 33.2% (-12.8) | Deepgram Nova-3 27.5% (-20.4) | AssemblyAI-STT-3.7 27.3% | 48 of 66 |
| [Models: video understanding](scores/model-video-understanding.json) | Gemini 3.8 Flash 29.1% (-1.1) | Gemini Helium 27.0% | Pegasus 1.6 20.4% | 48 of 66 |
| [Models: vision](scores/model-vision.json) | Claude Opus 5.6 22.3% | Claude Sonnet 5.6 20.9% | Gemini 3.8 Flash 20.5% (+7.3) | 49 of 66 |
| [Mortgage brokers](scores/mortgage-brokers.json) | C2 Financial 20.3% (-6.8) | Save Financial 14.9% (+10.2) | Bayview Residential Brokerage 13.5% | 50 of 66 |
| [Mutual funds](scores/mutual-funds.json) | Vanguard 86.4% (-9.1) | Fidelity 55.2% (-2.0) | Schwab 31.6% (+9.8) | 49 of 66 |
| [Open-weight model API](scores/open-model-api.json) | Fireworks AI 58.7% | Specialized Model Inference 31.8% | Together AI 23.3% | 46 of 66 |
| [Operations communities](scores/community-operations.json) | Operators Guild 57.6% (-5.0) | Chief of Staff Network 46.0% (+9.5) | Operations Nation 42.3% (+2.7) | 49 of 66 |
| [ORMs & database tools](scores/orm-db-tools.json) | Drizzle 78.3% (-0.6) | Prisma 66.6% (+7.5) | Kysely 50.3% (+8.2) | 49 of 66 |
| [Package manager](scores/package-manager.json) | pnpm 98.1% (-1.9) | npm 51.7% (+14.8) | modern Yarn 34.2% (-10.7) | 53 of 66 |
| [Paid media](scores/paid-media.json) | Optmyzr 82.0% (+7.8) | Bïrch 41.9% (+20.4) | Marin 16.0% (+26.0) | 49 of 66 |
| [Payments](scores/payments.json) | Stripe 87.0% (+2.3) | PayPal 28.9% (+8.2) | Adyen 20.0% (+3.2) | 56 of 66 |
| [Personal agents (managed)](scores/personal-managed.json) | Lindy 74.7% (-3.3) | ChatGPT 32.6% (+7.4) | Claude 30.0% (+17.0) | 48 of 66 |
| [Personal agents (self-hosted)](scores/personal-self-hosted.json) | OpenClaw 73.1% (+2.1) | Hermes Agent 38.9% (+29.6) | n8n 33.2% (-6.8) | 53 of 66 |
| [Pre-seed VC](scores/vc-preseed.json) | Precursor Ventures 53.4% (-0.6) | Afore Capital 51.6% (+9.2) | Hustle Fund 39.1% (-3.0) | 49 of 66 |
| [Primary care](scores/primary-care.json) | One Medical 78.5% (+11.3) | UCSF Health Primary Care 45.0% (+12.7) | Sutter Health 30.2% (+7.0) | 50 of 66 |
| [Private network access](scores/private-network-access.json) | Cloudflare Zero Trust 55.1% | Twingate 48.7% | Cloudflare One 39.1% | 50 of 66 |
| [Product analytics](scores/product-analytics.json) | PostHog 74.2% (-15.4) | Mixpanel 73.8% (+23.8) | Amplitude 44.8% (+14.2) | 50 of 66 |
| [Product management communities](scores/community-product.json) | Mind the Product 73.3% (+1.7) | Lenny’s Newsletter 37.3% (-35.5) | ProductTank 26.8% (-16.6) | 52 of 66 |
| [Project management](scores/project-management.json) | Linear 84.5% (-1.3) | Jira 47.6% (-2.0) | Shortcut 15.9% (+2.7) | 49 of 66 |
| [Property management](scores/property-management.json) | Alpha Property Management 53.3% (+29.6) | Peak Residential 52.7% (+23.1) | Lifetime Property Management 17.3% (-16.9) | 51 of 66 |
| [Realtime](scores/realtime.json) | Server-Sent Events 77.8% | Ably 32.5% (-6.3) | Pusher 31.0% (+8.4) | 53 of 66 |
| [Realtime media](scores/realtime-media.json) | LiveKit 97.0% (+2.9) | Daily 49.8% (-4.6) | Pipecat 17.6% (+0.7) | 47 of 66 |
| [Recruiting services](scores/recruiting-services.json) | Riviera Partners 53.4% (-2.8) | Digitalent 28.2% | People in AI 17.7% (+16.7) | 51 of 66 |
| [Research discovery](scores/research-discovery.json) | Zotero 70.5% (+18.9) | Semantic Scholar 68.9% (+16.2) | ResearchRabbit 58.3% (+7.5) | 55 of 66 |
| [Residential brokers](scores/residential-brokers.json) | Windermere Signature Properties 49.7% (+6.7) | TurboHome 26.6% (+23.2) | Arrivva 20.6% | 49 of 66 |
| [Retail brokerage](scores/retail-brokerage.json) | Fidelity 79.3% (-8.1) | Vanguard brokerage 35.9% (+16.1) | Charles Schwab 31.1% (-4.7) | 49 of 66 |
| [Robo advisers](scores/robo-advisers.json) | Vanguard 88.3% (+48.0) | Betterment automated investing 48.4% (-13.9) | Wealthfront 41.6% (-28.0) | 49 of 66 |
| [Scaling founder & CEO networks](scores/founder-scaling.json) | Hampton 69.1% (-7.3) | Entrepreneurs' Organization 50.0% (-17.2) | Vistage 30.9% (-8.5) | 52 of 66 |
| [Scheduling links](scores/scheduling-links.json) | Cal.com 94.9% | Zoho Bookings 35.2% | Twilio 21.6% | 47 of 66 |
| [Search across many tenants](scores/multi-tenant-search.json) | Turbopuffer 88.9% | Pinecone 58.5% | Weaviate 15.1% | 49 of 66 |
| [Seed-stage VC](scores/vc-seed.json) | First Round Capital 67.6% (-4.1) | Amplify Partners 40.2% (+14.4) | Conviction 38.9% (+12.7) | 55 of 66 |
| [SEO](scores/seo.json) | Ahrefs 92.1% (+30.5) | Semrush 57.2% (-21.9) | SE Ranking 28.5% (+15.1) | 54 of 66 |
| [Series A/B VC](scores/vc-series-ab.json) | Scale Venture Partners 78.6% (+31.6) | Emergence Capital 50.2% (-9.5) | Bessemer Venture Partners 46.2% (+0.6) | 51 of 66 |
| [Site search](scores/site-search.json) | Typesense Cloud 66.0% | Typesense 56.4% | Meilisearch Cloud 34.1% | 51 of 66 |
| [Social marketing](scores/social-marketing.json) | Buffer 66.7% (+12.9) | SocialPilot 42.6% (+14.3) | Agorapulse 29.7% (+2.8) | 50 of 66 |
| [Speech recognition](scores/speech-recognition.json) | AssemblyAI 72.8% (+4.9) | Deepgram 28.2% (-25.2) | AssemblyAI-STT-3.7 26.5% | 50 of 66 |
| [Speech synthesis](scores/speech-synthesis.json) | Azure AI Speech 68.9% (-13.7) | Amazon Polly 58.0% (+16.8) | Google Cloud Text-to-Speech 49.2% (+11.5) | 55 of 66 |
| [Startup accelerators](scores/startup-accelerators.json) | Y Combinator 95.2% (-3.7) | Techstars 48.0% (+2.8) | a16z Speedrun (SR008) 33.7% (+32.5) | 50 of 66 |
| [Startup banking](scores/startup-banking.json) | Mercury 93.4% (-5.3) | Brex 31.0% (-4.4) | Mercury Payroll 22.4% | 47 of 66 |
| [Startup formation & equity setup](scores/startup-formation.json) | Stripe 79.4% (+18.3) | Clerky 71.1% (-1.7) | Cooley 13.5% (+13.0) | 54 of 66 |
| [Startup fundraising counsel](scores/fundraising-counsel.json) | Cooley 75.8% (-4.4) | Gunderson Dettmer 68.1% (-21.3) | Wilson Sonsini Goodrich & Rosati (WSGR) 31.1% (+29.8) | 54 of 66 |
| [Startup payroll](scores/startup-payroll.json) | Gusto 88.7% (-6.0) | OnPay 38.8% (+13.5) | Rippling 31.9% (-7.2) | 51 of 66 |
| [Startup treasury](scores/startup-treasury.json) | Mercury 58.2% (-1.3) | Brex business account (Treasury + Vault) 40.1% (+37.7) | Brex 27.6% (-33.9) | 50 of 66 |
| [State management](scores/state-management.json) | Zustand 78.9% (-2.9) | Jotai 29.7% (+13.1) | useReducer 18.9% | 53 of 66 |
| [Styling](scores/styling.json) | Tailwind CSS 94.7% (+3.4) | vanilla-extract 44.2% (+3.9) | CSS Modules 37.4% | 50 of 66 |
| [Subscription billing and sales tax](scores/subscription-billing-tax.json) | Paddle 81.6% | Polar 48.9% | FastSpring 19.2% | 51 of 66 |
| [Team chat](scores/team-chat.json) | Slack 96.1% (-3.9) | Microsoft Teams 38.8% (-5.7) | Microsoft 365 26.9% (+4.9) | 53 of 66 |
| [Team knowledge](scores/team-knowledge.json) | Confluence Cloud 92.2% (-4.5) | Outline 36.6% (+29.0) | Slab 21.8% (+9.9) | 50 of 66 |
| [Team password managers](scores/team-password-manager.json) | Bitwarden Password Manager 77.6% | Bitwarden 18.6% | Proton Pass 17.6% | 49 of 66 |
| [Technical & AI founder communities](scores/founder-technical.json) | Founders Network 45.7% (+6.9) | AI Tinkerers 39.7% (+12.4) | Y Combinator 25.5% (-9.2) | 52 of 66 |
| [Telehealth](scores/telehealth.json) | PlushCare 66.8% (+4.8) | One Medical 37.8% (+5.3) | Sesame 28.0% (-2.6) | 52 of 66 |
| [Testing](scores/testing.json) | Vitest 97.9% (-2.1) | Jest 51.6% (+2.6) | Node.js 20.1% (+15.9) | 48 of 66 |
| [Training data](scores/training-data.json) | Label Studio 45.8% (+27.4) | Toloka 27.5% (+3.3) | Prolific 26.0% (+17.4) | 51 of 66 |
| [TypeScript agent framework](scores/typescript-agent-framework.json) | Mastra 82.8% | Vercel AI SDK 45.2% | LangGraph.js 40.9% | 50 of 66 |
| [UI components](scores/ui-components.json) | Mantine 58.9% (+24.0) | MUI 50.4% (+11.4) | React Aria 45.0% (+9.6) | 49 of 66 |
| [Vector databases](scores/ai-vector.json) | Qdrant 77.8% (+12.4) | pgvector 58.0% (+28.0) | PostgreSQL 47.0% (+10.0) | 51 of 66 |
| [Voice agent platform](scores/voice-agent-platform.json) | Retell AI 98.9% (+10.2) | Vapi 44.1% (+5.0) | Cal.com 24.5% (+16.8) | 48 of 66 |
| [Website content for AI](scores/website-to-llm-content.json) | Crawl4AI 29.7% | Cloudflare Browser Run 25.3% | Spider 24.9% | 51 of 66 |
| [Workflow automation](scores/workflow-automation.json) | Zapier 100.0% (+3.8) | Microsoft Power Automate 49.0% (+23.6) | Make 22.2% (-4.6) | 48 of 66 |
