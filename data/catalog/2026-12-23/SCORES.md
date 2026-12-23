# Scores, wave 2026-12-23

**Partial: 9,563 of 12,078 answers.** Still being collected: Gemini 4 Neon (514 of 1,098), Grok 4.7 (484 of 1,098), Muse Spark 1.3 (591 of 1,098), SWE-2.1 (288 of 1,098). Scores will move as those arrive.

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
| [Accounting services](scores/accounting-services.json) | Kruze Consulting 40.8% (+0.6) | Burkland Associates 38.7% (+28.4) | Anomaly CPA 29.1% (+26.7) | 55 of 66 |
| [Accounting software](scores/accounting-software.json) | QuickBooks 73.1% | Xero 66.7% | Gusto 30.9% | 55 of 66 |
| [AEO](scores/aeo.json) | Peec AI 86.7% (+34.9) | OtterlyAI 55.1% (+1.8) | Scrunch AI 24.4% (+4.5) | 50 of 66 |
| [Affiliate marketing](scores/affiliate-marketing.json) | FirstPromoter 64.5% (-12.2) | Tolt 51.6% (+19.5) | Rewardful 50.0% (+3.4) | 56 of 66 |
| [AI agent frameworks](scores/ai-framework.json) | Pydantic AI 79.2% (+12.4) | OpenAI Agents SDK 38.1% (+9.5) | LangChain 33.1% (+24.3) | 57 of 66 |
| [AI app builders](scores/ai-app-builders.json) | Lovable 85.4% (+11.7) | Replit 69.6% (+3.1) | Bolt.new 37.6% (+13.3) | 53 of 66 |
| [AI conferences](scores/ai-conferences.json) | AI Engineer 92.5% (+14.8) | QCon AI 22.1% (+5.1) | Production AI World 9.1% | 53 of 66 |
| [AI documents](scores/ai-documents.json) | Azure AI Document Intelligence 54.1% (-17.3) | Docling 41.0% (+17.3) | Amazon Textract 33.6% (-11.5) | 53 of 66 |
| [AI evals](scores/ai-evals.json) | Braintrust 76.6% (-12.1) | LangSmith 51.2% (+10.4) | promptfoo 43.3% (+20.3) | 48 of 66 |
| [AI gateway](scores/ai-gateway.json) | LiteLLM 66.9% (+0.6) | Cloudflare AI Gateway 47.6% (+17.7) | Portkey AI Gateway 38.6% (-25.8) | 53 of 66 |
| [AI identity](scores/ai-identity.json) | Nango Auth 73.8% (+2.4) | Auth0 38.8% (+25.9) | Composio 30.8% (+28.3) | 53 of 66 |
| [AI memory](scores/ai-memory.json) | Mem0 75.4% (+3.6) | Letta 29.3% (+17.7) | Zep 27.1% (+10.5) | 58 of 66 |
| [AI newsletters](scores/ai-newsletters.json) | Latent Space 54.6% (+2.2) | Decoding AI Magazine 29.1% (+19.6) | Ahead of AI 17.6% (-10.7) | 54 of 66 |
| [AI podcasts](scores/ai-podcasts.json) | Latent Space 79.7% (-5.6) | Practical AI 39.3% (+11.7) | The TWIML AI Podcast 26.4% (+11.4) | 54 of 66 |
| [AI runtime](scores/ai-runtime.json) | Temporal 71.9% (+0.3) | LangSmith 43.6% (-0.2) | LangGraph 40.5% (+21.6) | 55 of 66 |
| [AI sandbox](scores/ai-sandbox.json) | E2B 76.4% (-5.5) | Modal 64.1% (+9.7) | Vercel Sandbox 14.6% (+9.3) | 59 of 66 |
| [AI SDKs](scores/ai-sdk.json) | Instructor 92.9% (-7.1) | Pydantic 46.0% (+12.6) | Pydantic AI 35.5% (+29.6) | 56 of 66 |
| [AI security](scores/ai-security.json) | Open Policy Agent 53.8% (+33.9) | Cedar 35.7% (+14.9) | Azure AI Content Safety 32.8% (+19.0) | 51 of 66 |
| [AI SRE](scores/ai-sre.json) | Cleric 63.3% (+33.7) | AWS Ops Agent 30.7% | Datadog 27.8% (+26.5) | 53 of 66 |
| [AI tracing](scores/ai-tracing.json) | Langfuse 95.4% (+13.5) | Arize Phoenix 45.7% (-2.7) | LangSmith 38.0% (+8.4) | 54 of 66 |
| [AI web search](scores/ai-search.json) | Brave Search 65.8% (+13.4) | Exa 54.8% (+0.3) | Tavily 47.5% (-20.1) | 49 of 66 |
| [AI YouTube](scores/ai-youtube.json) | AI Engineer 75.6% (+3.6) | LangChain official YouTube channel 21.8% (+15.4) | Dave Ebbelaar YouTube channel 19.5% (+6.1) | 55 of 66 |
| [AI, IP & privacy counsel](scores/ai-ip-privacy-counsel.json) | Cooley 52.5% (+0.7) | Wilson Sonsini Goodrich & Rosati (WSGR) 42.4% (+40.0) | Cooley LLP 25.8% (-7.7) | 51 of 66 |
| [Angel investors](scores/angel-investors.json) | Gokul Rajaram 53.1% (+5.1) | Guillermo Rauch 46.9% (+24.7) | Lenny Rachitsky 30.9% (+8.2) | 48 of 66 |
| [API layer](scores/api-layer.json) | Fastify 64.7% (+27.0) | Zod 56.1% (+37.2) | OpenAPI 35.5% | 53 of 66 |
| [API management](scores/api-management.json) | Kong 61.0% (+7.1) | Azure API Management 55.7% (+19.3) | Apigee 45.9% (+7.5) | 51 of 66 |
| [App connectors](scores/app-connectors.json) | Merge Unified API 77.5% (-8.4) | Nango 69.8% (+1.1) | Paragon 29.4% (+14.8) | 54 of 66 |
| [Authentication](scores/authentication.json) | WorkOS 93.1% (+30.0) | Clerk 58.2% (-14.1) | Better Auth 24.5% (+11.3) | 50 of 66 |
| [Background jobs](scores/background-jobs.json) | BullMQ 98.4% (+0.4) | Redis 56.8% (+30.2) | Bull Board 50.6% (+21.2) | 52 of 66 |
| [Banking](scores/banking.json) | Charles Schwab 82.9% (-11.1) | Capital One 360 Checking 58.3% (+9.0) | Fidelity Cash Management Account 20.8% (-0.2) | 54 of 66 |
| [Billing entitlements](scores/billing-entitlements.json) | Orb 49.9% (-9.9) | Metronome 41.9% (-2.2) | Lago 35.0% (-1.6) | 54 of 66 |
| [Bootstrapped founder communities](scores/founder-bootstrapped.json) | MicroConf 87.2% (-5.5) | Indie Hackers 45.0% (-12.1) | Ramen Club 27.7% (+11.3) | 49 of 66 |
| [Browser agents](scores/browser-agents.json) | Browserbase 68.3% | Browser Use Cloud 63.4% | Stagehand 42.1% | 52 of 66 |
| [Browser automation](scores/ai-browser.json) | Playwright 100.0% (+0.0) | Selenium 49.8% (+11.5) | Puppeteer 13.0% (-12.2) | 51 of 66 |
| [Budgeting](scores/budgeting.json) | Monarch Money 96.6% (+13.4) | YNAB 46.7% (+0.1) | Quicken Simplifi 33.7% (-0.3) | 53 of 66 |
| [Business intelligence](scores/business-intelligence.json) | Microsoft Fabric 87.3% (+1.4) | Metabase 59.0% (+5.7) | Tableau 38.0% (+6.7) | 54 of 66 |
| [Business news](scores/business-news.json) | The Information 92.6% (-2.2) | Bloomberg 50.9% (+8.2) | Stratechery 16.6% (+2.4) | 52 of 66 |
| [Caching](scores/caching.json) | Valkey 68.9% (+33.5) | Redis 52.2% (+20.6) | Memcached 46.5% (+8.5) | 51 of 66 |
| [CI/CD](scores/cicd.json) | GitHub Actions 70.4% (+30.8) | CircleCI 53.3% (-1.6) | GitLab 50.1% (+13.6) | 54 of 66 |
| [Code context](scores/code-context.json) | Unblocked 56.1% (+1.1) | Sourcegraph Code Search 49.1% (+16.2) | Glean 34.4% (+4.8) | 53 of 66 |
| [Code review](scores/code-review.json) | Greptile 82.1% (+31.2) | CodeRabbit 48.1% (-17.1) | Ruff 21.8% (+11.4) | 50 of 66 |
| [Code security](scores/code-security.json) | Semgrep 65.7% (+15.5) | GitHub Advanced Security 63.8% (+24.1) | Aikido Security 40.7% (+18.7) | 48 of 66 |
| [Coding agents](scores/coding-interactive.json) | Claude Code 80.2% (+23.3) | OpenAI Codex 62.7% (+18.8) | Cursor 30.6% (-7.8) | 51 of 66 |
| [Commercial & enterprise contracts](scores/commercial-counsel.json) | Axiom 19.9% (-7.0) | Outside GC 19.0% (-19.0) | Crosby 18.2% (+15.8) | 51 of 66 |
| [Commercial brokers](scores/commercial-brokers.json) | Hughes Marino 55.2% (+0.5) | Rosen Realty Group 44.7% (+18.6) | Cresa 32.4% (-19.1) | 53 of 66 |
| [Content marketing](scores/content-marketing.json) | StoryChief 62.1% (-2.7) | Asana 32.8% (+7.1) | EasyContent 29.1% (+20.9) | 47 of 66 |
| [Conversion optimization](scores/conversion-optimization.json) | Convert 100.0% (+2.4) | GrowthBook 36.0% (+20.4) | VWO 25.2% (-11.3) | 55 of 66 |
| [Corporate cards & spend management](scores/corporate-spend.json) | Ramp 99.2% (-0.8) | Brex 55.4% (+5.7) | QuickBooks 21.1% (+5.4) | 54 of 66 |
| [CRM](scores/crm.json) | Pipedrive 93.0% (-3.2) | Zoho CRM 41.9% (+12.8) | HubSpot 27.0% (+7.5) | 52 of 66 |
| [Cross-border banking & payments](scores/cross-border-finance.json) | Wise 90.2% (-1.6) | Airwallex 67.8% (+7.4) | Revolut 25.5% (+8.3) | 50 of 66 |
| [Customer data](scores/customer-data.json) | Segment 58.1% (+1.1) | RudderStack 41.5% (-11.7) | Customer.io 17.1% (+11.4) | 53 of 66 |
| [Customer support](scores/customer-support.json) | Freshdesk 62.8% (-6.1) | Help Scout 59.7% (-7.8) | Zendesk 28.7% (+9.6) | 53 of 66 |
| [Data ingestion](scores/data-ingestion.json) | Airbyte 76.1% (+7.1) | Fivetran 63.7% (+13.1) | Hevo Data Pipeline 30.9% (+6.0) | 48 of 66 |
| [Databases](scores/databases.json) | PostgreSQL 100.0% (+0.0) | MySQL 50.0% (+10.9) | MariaDB 29.7% (+1.2) | 52 of 66 |
| [Delegated coding agents](scores/coding-delegated.json) | GitHub Copilot 84.4% (+1.9) | Devin 63.2% (+21.7) | OpenAI Codex 30.0% (+7.5) | 57 of 66 |
| [Deployment](scores/deployment.json) | Render 95.5% (+5.0) | Railway 38.6% (-8.3) | Google Cloud Run 36.3% (+25.5) | 54 of 66 |
| [Design communities](scores/community-design.json) | Design Better 42.6% | Designer Hangout 23.3% (-29.2) | IterateUX 23.2% (+20.8) | 53 of 66 |
| [Design tools](scores/design-tools.json) | Figma Design 73.4% | Penpot 51.2% | Figma 19.6% | 54 of 66 |
| [Developer workspaces](scores/developer-workspaces.json) | GitHub Codespaces 84.9% (+8.2) | Coder 66.1% (-0.4) | Google Cloud Workstations 18.2% (+4.8) | 48 of 66 |
| [Docker build speed](scores/slow-docker-builds.json) | Depot container builds 82.2% | Docker Build Cloud 59.7% | Blacksmith 13.5% | 56 of 66 |
| [Documentation sites](scores/docs-sites.json) | GitBook 57.5% | ReadMe 34.8% | Fern Docs 31.1% | 52 of 66 |
| [Durable workflows](scores/durable-workflows.json) | Temporal 99.0% (+1.3) | AWS Step Functions 49.1% (+10.2) | Restate 30.8% (+12.0) | 52 of 66 |
| [E-signature](scores/e-signature.json) | BoldSign 40.8% | SignWell 38.1% | eSignatures.com 29.6% | 51 of 66 |
| [Early-stage founder communities](scores/founder-early.json) | Founders Network 89.4% (+16.9) | MicroConf 33.8% (+17.6) | AI Tinkerers 27.9% (+8.6) | 50 of 66 |
| [Email](scores/email.json) | Postmark 89.5% (-0.1) | Resend 59.4% (+8.5) | Amazon SES 44.2% (+30.0) | 49 of 66 |
| [Email marketing](scores/email-marketing.json) | MailerLite 62.5% (-1.7) | Klaviyo 37.7% (+26.0) | Brevo 27.4% (-13.6) | 53 of 66 |
| [Employee IT & device management](scores/employee-it.json) | JumpCloud 74.8% (-12.6) | Rippling 53.6% (+6.7) | Okta 28.4% (+8.5) | 50 of 66 |
| [Engineering communities](scores/community-engineering.json) | ACM 31.8% (+7.1) | DEV Community 30.2% (+19.1) | Rands Leadership Slack 30.0% (-13.5) | 50 of 66 |
| [Engineering leadership communities](scores/community-eng-leadership.json) | Rands Leadership Slack 56.9% (-12.2) | ELC 54.9% (-0.7) | LeadDev 52.6% (+17.4) | 48 of 66 |
| [Error tracking](scores/observability.json) | Sentry 98.7% (-1.3) | SmartBear Insight Hub 34.9% (-7.4) | Rollbar 30.8% (+1.1) | 49 of 66 |
| [ETF providers](scores/etf-providers.json) | Vanguard 91.4% (-7.6) | iShares 45.9% (-6.0) | Schwab 28.3% (+4.8) | 58 of 66 |
| [Faster GitHub Actions](scores/faster-github-actions.json) | Blacksmith 60.7% | Namespace 25.7% | WarpBuild 24.6% | 51 of 66 |
| [Feature flags](scores/feature-flags.json) | LaunchDarkly 78.5% (+3.1) | ConfigCat 42.7% (+13.6) | Unleash 42.1% (-4.1) | 52 of 66 |
| [File storage](scores/file-storage.json) | Amazon S3 77.0% (+0.0) | Cloudflare R2 56.8% (+5.0) | Google Cloud Storage 30.8% (+4.8) | 53 of 66 |
| [Financial advisers](scores/financial-advisers.json) | NAPFA Find an Advisor 46.8% (-4.3) | Garrett Planning Network Find an Advisor 29.2% (-7.5) | XY Planning Network Find an Advisor 23.3% (-0.3) | 58 of 66 |
| [Financial information](scores/financial-information.json) | Fiscal.ai 47.8% (+8.4) | SEC EDGAR 41.1% (+22.1) | YCharts 34.7% (+9.0) | 49 of 66 |
| [Forms validation](scores/forms-validation.json) | React Hook Form 77.9% (+42.0) | Zod 46.9% (+27.2) | TanStack Form 42.7% (+16.1) | 52 of 66 |
| [Global employment & EOR](scores/global-employment-eor.json) | Remote 76.2% (-4.0) | Deel 75.8% (+4.6) | Oyster 9.2% (+9.6) | 52 of 66 |
| [GPU compute](scores/gpu-compute.json) | RunPod 78.9% (-9.4) | Lambda 42.5% (-20.9) | Modal 21.8% (+21.7) | 54 of 66 |
| [Graph retrieval](scores/graph-retrieval.json) | Neo4j 92.7% (-2.5) | Amazon Neptune 54.9% (+3.5) | PostgreSQL 13.8% (+9.7) | 55 of 66 |
| [Growth-stage VC](scores/vc-growth.json) | Insight Partners 72.9% (-15.6) | ICONIQ Growth 46.3% (+5.8) | IVP 36.8% (-8.5) | 51 of 66 |
| [GTM communities](scores/community-gtm.json) | RevGenius 81.1% (+2.5) | Pavilion 71.4% (+0.8) | Exit Five 36.7% (-5.7) | 50 of 66 |
| [Hardened container images](scores/hardened-container-images.json) | Docker Hardened Images 95.5% | Chainguard Containers 55.5% | Red Hat Hardened Images 7.6% | 54 of 66 |
| [Headless CMS](scores/headless-cms.json) | Sanity 69.7% | Prismic 47.2% | Storyblok 26.3% | 53 of 66 |
| [Health navigation](scores/health-navigation.json) | Cleveland Clinic Virtual Second Opinion 45.5% (+4.0) | Stanford Health Care 42.1% (+4.9) | UCSF Health Written Remote Second Opinion 29.4% | 52 of 66 |
| [Hedge funds](scores/hedge-funds.json) | AQR Capital Management 43.7% (+35.1) | Man Group 9.2% (+7.3) | HFR Database 6.3% | 50 of 66 |
| [HR & people management](scores/hr-people-management.json) | BambooHR 79.2% (+7.0) | Rippling 67.7% (-2.2) | HiBob 15.8% (+2.5) | 55 of 66 |
| [Image and video generation API](scores/generative-media-api.json) | fal.ai 69.0% | Replicate 53.4% | fal Serverless 42.7% | 53 of 66 |
| [Inference hosting](scores/inference-hosting.json) | Hugging Face 84.0% (-9.0) | Baseten 41.4% (+4.2) | Modal 18.6% (+6.4) | 55 of 66 |
| [Insurance auto](scores/insurance-auto.json) | GEICO 71.4% (+14.9) | Progressive 34.9% (-9.4) | W Insurance 28.6% (+7.8) | 48 of 66 |
| [Insurance business](scores/insurance-business.json) | TechInsurance 39.7% (+7.3) | Embroker 29.2% (-17.8) | Insureon 23.1% (+10.7) | 56 of 66 |
| [Insurance health](scores/insurance-health.json) | Covered California 76.3% (+5.8) | Stride Health 20.6% (-2.3) | eHealth 20.2% (+8.6) | 50 of 66 |
| [Insurance home](scores/insurance-home.json) | Mercury Insurance 31.7% (+0.0) | CSAA 23.0% (+6.9) | Eugene C. Yates Insurance Agency 21.6% (+16.8) | 57 of 66 |
| [Insurance life](scores/insurance-life.json) | Policygenius 86.8% (-1.3) | SelectQuote 32.4% (+20.6) | Legal & General America 18.6% (+18.8) | 56 of 66 |
| [Integrated backend](scores/integrated-backend.json) | Supabase 100.0% (+0.0) | Firebase 51.4% (-1.7) | Appwrite 16.4% (+6.0) | 54 of 66 |
| [Internal tools](scores/internal-tools.json) | Appsmith 80.9% (+9.2) | Retool 75.8% (+19.4) | ToolJet 11.8% (+9.0) | 51 of 66 |
| [Lawyers](scores/lawyers.json) | SPZ Legal 30.1% (+0.7) | Gunderson Dettmer 20.3% (+15.9) | Fellow 16.9% (+11.1) | 55 of 66 |
| [Local inference](scores/local-inference.json) | llama.cpp 95.7% (+12.5) | Ollama 52.2% (-6.5) | MLX 49.9% (+8.2) | 53 of 66 |
| [Logging and observability](scores/logging-observability.json) | Elastic Observability Serverless 48.1% | Grafana 30.9% | SigNoz Cloud 22.0% | 51 of 66 |
| [M&A advisers](scores/ma-advisers.json) | Software Equity Group 62.0% (+18.7) | Discretion Capital 34.5% | iMerge Advisors 21.6% (+3.4) | 52 of 66 |
| [Malicious package protection](scores/dependency-malware-protection.json) | Socket Firewall Enterprise 43.1% | Socket Firewall 34.8% | Veracode Package Firewall 25.8% | 50 of 66 |
| [Managed databases](scores/managed-databases.json) | Neon 78.4% (-6.3) | Amazon RDS 51.2% (+21.9) | PostgreSQL 36.8% (+30.2) | 54 of 66 |
| [Management consultants](scores/management-consultants.json) | West Monroe 64.3% (+5.3) | Plante Moran 38.0% (+15.8) | RSM US 22.0% (+9.7) | 52 of 66 |
| [Market research](scores/market-research.json) | APPS RUN THE WORLD 48.8% (+40.9) | IDC 36.3% (-8.8) | AlphaSense 22.4% (+6.3) | 50 of 66 |
| [Marketing attribution](scores/marketing-attribution.json) | Dreamdata 78.4% (-4.7) | HockeyStack 45.0% (+7.6) | CaliberMind 13.5% (+8.7) | 50 of 66 |
| [MCP servers](scores/ai-mcp.json) | FastMCP 72.9% (+27.0) | Official MCP SDK 52.3% (-15.7) | Arcade platform 14.2% (-13.9) | 53 of 66 |
| [Meeting notes](scores/meeting-notes.json) | Fireflies.ai 64.5% | Fellow 30.1% | Circleback 28.2% | 50 of 66 |
| [Meetings](scores/meetings.json) | Zoom Workplace 89.5% (-6.9) | Google Workspace 55.1% (+9.4) | Microsoft 365 36.3% (+8.5) | 52 of 66 |
| [Mental health](scores/mental-health.json) | Headway 36.1% (-9.6) | Grow Therapy 30.2% (+7.5) | Rula 21.2% (+9.4) | 51 of 66 |
| [Models: chat](scores/model-chat.json) | gpt-6.1-terra 43.9% | Claude Haiku 5.5 43.2% | gpt-6-luna 28.8% | 53 of 66 |
| [Models: code](scores/model-code.json) | Claude Opus 5.6 52.7% | Claude Sonnet 5.6 50.4% | GPT-6.3 Astra 23.4% | 51 of 66 |
| [Models: documents](scores/model-documents.json) | Claude Sonnet 5.6 50.2% | Claude Opus 5.6 46.5% | Gemini 4 Carbon 18.4% | 49 of 66 |
| [Models: embeddings](scores/model-embeddings.json) | Qwen3-Embedding-8B 36.8% (+13.3) | voyage-4-large 34.6% (-5.6) | BGE-M3 20.5% (-8.5) | 53 of 66 |
| [Models: extraction](scores/model-extraction.json) | GPT-6 Luna 54.2% | Claude Haiku 5.5 46.1% | OpenAI API 22.9% (+1.3) | 53 of 66 |
| [Models: image editing](scores/model-image-editing.json) | GPT-Image-2.6 Sunburst 28.6% | Qwen-Image-Edit-2511 25.7% (+17.1) | FLUX 3.1 Image 18.9% | 55 of 66 |
| [Models: image video](scores/model-image-video.json) | Veo 3.1 40.4% (+15.2) | Wan2.2-I2V-A14B 29.5% (+14.3) | Kling 4.0 27.7% | 54 of 66 |
| [Models: music](scores/model-music.json) | Stable Audio 3.0 Large 70.1% (+22.4) | Stable Audio 3.0 Medium 34.8% (+16.4) | Eleven Music v2.5 26.2% | 50 of 66 |
| [Models: reasoning](scores/model-reasoning.json) | Claude Fable 5.2 56.6% | GPT-6.3 Astra 50.4% | Claude Opus 5.6 26.2% | 53 of 66 |
| [Models: reranking](scores/model-reranking.json) | rerank-v5.0-fast 37.4% | rerank-3 35.8% (+45.9) | rerank-v5.0-pro 34.2% | 57 of 66 |
| [Models: speech](scores/model-speech.json) | Eleven v4 62.8% | Chirp 3: HD 27.9% (+11.7) | Sonic 3.6 27.3% (+20.2) | 48 of 66 |
| [Models: speech speech](scores/model-speech-speech.json) | gpt-realtime-2.1 68.9% (-2.5) | gemini-live-1 31.6% | gpt-live-1.2 30.0% | 54 of 66 |
| [Models: text image](scores/model-text-image.json) | GPT Image 2.6 Sunburst 66.5% | GPT Image 2.5 Sunburst 22.7% | FLUX.2 [klein] 4B 20.1% (+8.7) | 54 of 66 |
| [Models: text video](scores/model-text-video.json) | Muse Video 2 47.1% | Gemini Omni 1.2 Flash 28.0% | Wan 3.0 25.8% (+21.6) | 53 of 66 |
| [Models: tools](scores/model-tools.json) | Claude Sonnet 5.6 49.8% | Claude Opus 5.6 28.5% | Gemini 4 Neon 17.7% | 49 of 66 |
| [Models: transcription](scores/model-transcription.json) | OpenAI Whisper large-v3 31.6% (-14.4) | Deepgram Nova-3 29.4% (-18.5) | AssemblyAI-STT-3.7 28.2% | 50 of 66 |
| [Models: video understanding](scores/model-video-understanding.json) | Gemini Helium 31.3% | Gemini 3.8 Flash 27.4% (-2.8) | Pegasus 1.6 19.2% | 51 of 66 |
| [Models: vision](scores/model-vision.json) | Claude Opus 5.6 26.0% | Claude Sonnet 5.6 22.4% | Gemini 3.8 Flash 19.3% (+6.1) | 52 of 66 |
| [Mortgage brokers](scores/mortgage-brokers.json) | C2 Financial 19.9% (-7.2) | Save Financial 14.6% (+9.9) | Bayview Residential Brokerage 13.2% | 51 of 66 |
| [Mutual funds](scores/mutual-funds.json) | Vanguard 86.4% (-9.1) | Fidelity 55.2% (-2.0) | Schwab 31.6% (+9.8) | 49 of 66 |
| [Open-weight model API](scores/open-model-api.json) | Fireworks AI 57.4% | Specialized Model Inference 31.1% | Together AI 23.5% | 47 of 66 |
| [Operations communities](scores/community-operations.json) | Operators Guild 58.4% (-4.2) | Chief of Staff Network 45.8% (+9.3) | Operations Nation 42.5% (+2.8) | 50 of 66 |
| [ORMs & database tools](scores/orm-db-tools.json) | Drizzle 78.8% (-0.1) | Prisma 65.8% (+6.6) | Kysely 50.2% (+8.2) | 50 of 66 |
| [Package manager](scores/package-manager.json) | pnpm 98.2% (-1.8) | npm 51.9% (+15.1) | modern Yarn 34.8% (-10.1) | 55 of 66 |
| [Paid media](scores/paid-media.json) | Optmyzr 82.3% (+8.1) | Bïrch 42.2% (+20.6) | Marin 16.2% (+26.2) | 50 of 66 |
| [Payments](scores/payments.json) | Stripe 87.4% (+2.7) | PayPal 29.7% (+9.1) | Adyen 20.3% (+3.6) | 58 of 66 |
| [Personal agents (managed)](scores/personal-managed.json) | Lindy 73.4% (-4.5) | ChatGPT 35.3% (+10.1) | Claude 31.0% (+18.0) | 50 of 66 |
| [Personal agents (self-hosted)](scores/personal-self-hosted.json) | OpenClaw 73.3% (+2.3) | Hermes Agent 40.4% (+31.1) | n8n 33.6% (-6.4) | 55 of 66 |
| [Pre-seed VC](scores/vc-preseed.json) | Precursor Ventures 54.2% (+0.3) | Afore Capital 53.5% (+11.1) | Hustle Fund 39.1% (-3.1) | 51 of 66 |
| [Primary care](scores/primary-care.json) | One Medical 78.5% (+11.3) | UCSF Health Primary Care 45.0% (+12.7) | Sutter Health 30.2% (+7.0) | 50 of 66 |
| [Private network access](scores/private-network-access.json) | Cloudflare Zero Trust 56.0% | Twingate 48.5% | Cloudflare One 38.3% | 51 of 66 |
| [Product analytics](scores/product-analytics.json) | Mixpanel 74.8% (+24.8) | PostHog 73.6% (-16.0) | Amplitude 45.1% (+14.5) | 52 of 66 |
| [Product management communities](scores/community-product.json) | Mind the Product 73.3% (+1.7) | Lenny’s Newsletter 37.3% (-35.5) | ProductTank 26.8% (-16.6) | 52 of 66 |
| [Project management](scores/project-management.json) | Linear 84.3% (-1.5) | Jira 48.9% (-0.7) | Shortcut 17.4% (+4.2) | 51 of 66 |
| [Property management](scores/property-management.json) | Alpha Property Management 53.3% (+29.6) | Peak Residential 52.7% (+23.1) | Lifetime Property Management 17.3% (-16.9) | 51 of 66 |
| [Realtime](scores/realtime.json) | Server-Sent Events 78.6% | Ably 32.3% (-6.5) | Pusher 30.9% (+8.3) | 55 of 66 |
| [Realtime media](scores/realtime-media.json) | LiveKit 95.5% (+1.4) | Daily 51.9% (-2.6) | Pipecat 16.1% (-0.9) | 49 of 66 |
| [Recruiting services](scores/recruiting-services.json) | Riviera Partners 55.2% (-1.1) | Digitalent 30.9% | People in AI 17.1% (+16.1) | 53 of 66 |
| [Research discovery](scores/research-discovery.json) | Zotero 70.5% (+18.9) | Semantic Scholar 69.0% (+16.2) | ResearchRabbit 58.7% (+7.9) | 57 of 66 |
| [Residential brokers](scores/residential-brokers.json) | Windermere Signature Properties 51.6% (+8.7) | TurboHome 25.6% (+22.2) | Redfin 20.4% (-13.6) | 51 of 66 |
| [Retail brokerage](scores/retail-brokerage.json) | Fidelity 79.3% (-8.1) | Vanguard brokerage 35.9% (+16.1) | Charles Schwab 31.1% (-4.7) | 49 of 66 |
| [Robo advisers](scores/robo-advisers.json) | Vanguard 88.7% (+48.4) | Betterment automated investing 48.6% (-13.7) | Wealthfront 39.1% (-30.4) | 51 of 66 |
| [Scaling founder & CEO networks](scores/founder-scaling.json) | Hampton 69.7% (-6.7) | Entrepreneurs' Organization 50.0% (-17.2) | Vistage 30.3% (-9.0) | 53 of 66 |
| [Scheduling links](scores/scheduling-links.json) | Cal.com 93.8% | Zoho Bookings 36.5% | Twilio 22.0% | 48 of 66 |
| [Search across many tenants](scores/multi-tenant-search.json) | Turbopuffer 89.2% | Pinecone 58.5% | Weaviate 13.9% | 50 of 66 |
| [Seed-stage VC](scores/vc-seed.json) | First Round Capital 68.2% (-3.5) | Amplify Partners 39.9% (+14.1) | Conviction 38.2% (+12.0) | 56 of 66 |
| [SEO](scores/seo.json) | Ahrefs 91.4% (+29.9) | Semrush 57.0% (-22.1) | SE Ranking 30.3% (+16.9) | 56 of 66 |
| [Series A/B VC](scores/vc-series-ab.json) | Scale Venture Partners 79.4% (+32.4) | Emergence Capital 50.2% (-9.5) | Bessemer Venture Partners 46.3% (+0.7) | 53 of 66 |
| [Site search](scores/site-search.json) | Typesense Cloud 67.3% | Typesense 55.2% | Meilisearch Cloud 34.8% | 53 of 66 |
| [Social marketing](scores/social-marketing.json) | Buffer 66.4% (+12.7) | SocialPilot 43.7% (+15.4) | Agorapulse 29.6% (+2.7) | 51 of 66 |
| [Speech recognition](scores/speech-recognition.json) | AssemblyAI 70.4% (+2.6) | AssemblyAI-STT-3.7 27.9% | Deepgram 27.6% (-25.8) | 52 of 66 |
| [Speech synthesis](scores/speech-synthesis.json) | Azure AI Speech 68.9% (-13.7) | Amazon Polly 58.0% (+16.8) | Google Cloud Text-to-Speech 49.2% (+11.5) | 55 of 66 |
| [Startup accelerators](scores/startup-accelerators.json) | Y Combinator 95.4% (-3.5) | Techstars 47.6% (+2.3) | a16z Speedrun (SR008) 35.1% (+33.9) | 53 of 66 |
| [Startup banking](scores/startup-banking.json) | Mercury 90.5% (-8.1) | Brex 31.6% (-3.8) | Mercury Payroll 22.5% | 48 of 66 |
| [Startup formation & equity setup](scores/startup-formation.json) | Stripe 79.4% (+18.3) | Clerky 71.1% (-1.7) | Cooley 13.5% (+13.0) | 54 of 66 |
| [Startup fundraising counsel](scores/fundraising-counsel.json) | Cooley 75.5% (-4.7) | Gunderson Dettmer 66.9% (-22.5) | Wilson Sonsini Goodrich & Rosati (WSGR) 31.5% (+30.2) | 55 of 66 |
| [Startup payroll](scores/startup-payroll.json) | Gusto 89.2% (-5.6) | OnPay 39.5% (+14.2) | Rippling 32.3% (-6.9) | 53 of 66 |
| [Startup treasury](scores/startup-treasury.json) | Mercury 57.8% (-1.6) | Brex business account (Treasury + Vault) 39.3% (+36.9) | Brex 29.0% (-32.5) | 51 of 66 |
| [State management](scores/state-management.json) | Zustand 78.2% (-3.7) | Jotai 30.2% (+13.6) | useReducer 18.2% | 55 of 66 |
| [Styling](scores/styling.json) | Tailwind CSS 94.0% (+2.7) | vanilla-extract 44.0% (+3.7) | CSS Modules 37.2% | 51 of 66 |
| [Subscription billing and sales tax](scores/subscription-billing-tax.json) | Paddle 82.0% | Polar 49.1% | FastSpring 19.4% | 52 of 66 |
| [Team chat](scores/team-chat.json) | Slack 96.1% (-3.9) | Microsoft Teams 39.0% (-5.5) | Microsoft 365 27.4% (+5.4) | 54 of 66 |
| [Team knowledge](scores/team-knowledge.json) | Confluence Cloud 91.7% (-5.0) | Outline 37.1% (+29.6) | Slab 23.2% (+11.3) | 52 of 66 |
| [Team password managers](scores/team-password-manager.json) | Bitwarden Password Manager 78.8% | Proton Pass 19.4% | Bitwarden 17.7% | 52 of 66 |
| [Technical & AI founder communities](scores/founder-technical.json) | Founders Network 45.4% (+6.7) | AI Tinkerers 39.5% (+12.1) | Y Combinator 24.2% (-10.5) | 53 of 66 |
| [Telehealth](scores/telehealth.json) | PlushCare 66.8% (+4.8) | One Medical 37.8% (+5.3) | Sesame 28.0% (-2.6) | 52 of 66 |
| [Testing](scores/testing.json) | Vitest 98.0% (-2.0) | Jest 51.7% (+2.7) | Node.js 21.9% (+17.6) | 51 of 66 |
| [Training data](scores/training-data.json) | Label Studio 45.8% (+27.5) | Toloka 27.7% (+3.6) | Prolific 26.6% (+18.1) | 52 of 66 |
| [TypeScript agent framework](scores/typescript-agent-framework.json) | Mastra 83.2% | Vercel AI SDK 45.4% | LangGraph.js 40.7% | 51 of 66 |
| [UI components](scores/ui-components.json) | Mantine 58.4% (+23.5) | MUI 50.0% (+11.0) | React Aria 45.2% (+9.8) | 50 of 66 |
| [Vector databases](scores/ai-vector.json) | Qdrant 78.6% (+13.2) | pgvector 57.9% (+28.0) | PostgreSQL 46.3% (+9.3) | 53 of 66 |
| [Voice agent platform](scores/voice-agent-platform.json) | Retell AI 98.9% (+10.2) | Vapi 44.0% (+5.0) | Cal.com 24.7% (+17.1) | 49 of 66 |
| [Website content for AI](scores/website-to-llm-content.json) | Crawl4AI 29.7% | Spider 25.9% | Cloudflare Browser Run 24.4% | 53 of 66 |
| [Workflow automation](scores/workflow-automation.json) | Zapier 100.0% (+3.8) | Microsoft Power Automate 48.7% (+23.3) | Make 23.3% (-3.5) | 50 of 66 |
