# Kelly Brownsberger

Detroit, MI (remote) · resume@kellybrownsberger.com · linkedin.com/in/kellybrownsberger · github.com/kbrowns · blog.kellybrownsberger.com

**Platform engineering leader and hands-on builder · Agentic SDLC at org scale**

## Summary

Twenty-plus years in, and I still find myself most at home in a terminal. I've led two enterprise rollouts of agentic development (Cursor at CSG, Claude at ACI Worldwide, ~500 engineers combined), covering budgets, usage reporting, shared skills and plugins, agentic code review, and agentic testing and verification, on top of 25+ years building software, most of it multi-tenant SaaS. I prefer production agentic systems over AI science experiments, validated rebuilds over speculative rewrites, GitOps and self-service over ticket queues, and honest pushback over polite agreement. I keep one foot in the tech and one foot in leadership, and I've never been happy as a hands-off manager.

## Skills

- **Agentic SDLC & developer AI enablement:** Claude Code, Cursor, shared skills and plugins, rules and context engineering, reusable prompts, agentic code review, agentic testing and verification, agent harnesses for non-code workflows
- **Agent-ready codebases & docs:** code graphs (codegraph), docs in git as agent-friendly stores, metamaps (navigational maps for agents), markdown as single source for generated PPTX/PDF
- **AI cost management:** budget planning and management, usage reporting across an org of ~300 engineers
- **Standards & quality gates:** written standards documents, architecture decision records (ADRs), eval checks in CI
- **Platform engineering:** AWS multi-account, PCI-DSS, serverless/cloud-native on AWS, Terraform, CI/CD (Azure Pipelines), GitOps, self-service developer platforms
- **Languages:** C#/.NET, TypeScript/Node.js, Java, Python

## Experience

### ACI Worldwide
**Chief Architect of Applications → Sr. Director, Platform Engineering** · Sep 2025 – Present

Global payments company (~5,000 people). My team owns developer tooling, cloud infrastructure, and the engineering platform.

- Rolled out Claude to an engineering org of ~300 engineers, including budget management and usage reporting to keep AI spend visible and controlled.
- Built shared agentic workflows on roughly a dozen plugins and ~100 skills, so teams reuse proven patterns instead of each writing their own.
- Run agentic code review on all ~700 repos.
- Build eval checks into CI so agent workflows and AI-generated changes are tested before they're promoted, and write the standards documents and ADRs that set how teams build and adopt them.
- Restructured codebases for efficient agentic inspection using code graph tooling (codegraph), so agents navigate large codebases without brute-force reading.
- Moved engineering documentation into agent-friendly git stores with metamaps: navigational maps agents read first to find the right document before loading it.
- Use agent harnesses (including Grok Bot) to build shared workflows for non-code work, e.g. markdown as the single content source for presentations, with PPTX and PDF generated from it.
- Consolidating CI/CD onto Azure Pipelines, replacing ~1,000 jobs across 4 Jenkins servers and 4 products, and untangling years of accumulated tooling decisions.
- Standing up multi-account AWS for the Speedpay product under PCI-DSS.
- Building self-service platform systems so product teams move faster without inheriting infrastructure complexity.

### CSG
**Senior Principal Systems Architect** · Jul 2021 – Sep 2025

SaaS billing and revenue management (later acquired by NEC Netcracker). One of seven architects company-wide to hold the Senior Principal title.

- Led the transformation of the Ascendon billing system into a cloud-native, serverless platform on AWS, cutting idle run rate per environment from ~$20K/mo to ~$75/mo and making APAC and EU expansion economically viable where it had been cost-prohibitive.
- Rebuilt bill runs, the main workload, as serverless: a monthly 1M-subscriber run went from ~6 hours and ~$8K (amortized) to ~1 hour and ~$1K.
- Rolled out Cursor to ~200 engineers: budget planning, plus the initial patterns and practices for rules, context organization, and reusable prompts.
- Built the surrounding tooling for agentic testing and verification of AI-generated changes.
- Voting member of the Enterprise Architecture Review Board, reviewing designs for DevOps, architecture, security, and operational efficiency; wrote standards documents and ADRs as a routine part of setting direction across teams I didn't manage.
- Treated unit economics, cost-to-revenue, and gross margin as first-class architecture constraints for production SaaS on AWS.

### PeopleScout (TrueBlue)
**Senior Application Architect** · Oct 2019 – Jul 2021

- Served as chief architect for the Affinix platform: owned the technical roadmap and platform architecture.
- Owned partner integrations, CI, and the shared frameworks and tools that feature squads built on (Java, Node.js, Python, AWS).

### Autobooks
**Technology Lead** · Feb 2019 – Oct 2019 · **Senior Software Engineer** · Sep 2018 – Feb 2019

Detroit fintech startup.

- Led development and moved the product to a cloud-native platform on .NET Core and Azure.

### CSG International
**Principal Systems Architect** · Dec 2010 – Sep 2018 · **Systems Architect** · Nov 2006 – Nov 2010

- Designed the next-generation delivery pipeline and set corporate-wide DevOps automation standards.
- Mentored engineers and architects across teams.
- Standardized the customer service rep (CSR) desktop application and its UI framework.

### Earlier
Architect, Avanade (2003–2006) · Developer, IBM Global Services (2000–2003). Microsoft-stack consulting.

## Selected Projects

- **Anzel:** a task manager purpose-built for my own AI-orchestrated workflow (private repo, github.com/kbrowns/Anzl). AI builds it, my agents work in it through an MCP server (19 tools, JSON Schema inputs, per-agent identity and scopes), and requests users feed into it are serviced by agents.

## Education & Certification

- B.S., Object-Oriented Computer Information Systems, Missouri State University (1999)
- AWS Certified Solutions Architect – Associate (2020)
