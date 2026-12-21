"""Search pages. Keep each URL tied to one buying decision or engineering question."""

pages = {
    '': dict(kind='Home', label='Home',
             title='White-label AI automation for B2B agencies',
             description='AetherFlow builds AI agents, n8n workflows and HubSpot integrations for B2B agencies and operations teams. Explore working examples or send a project brief.')
}

def add(slug, kind, label, title, description, group, heading, intro, body, related=(), **kwargs):
    pages[slug] = dict(kind=kind, label=label, title=title, description=description, group=group,
                       heading=heading, intro=intro, body=body, related=related, **kwargs)

add('ai-agent-development', 'Service', 'AI agent development',
    'Custom AI agent development for sales and support',
    'Build AI agents that qualify leads, prepare replies and flag exceptions. See how AetherFlow scopes model access, approval rules and test cases.',
    'AI implementation', 'AI agents for sales and support',
    'AetherFlow builds agents that read requests, look up the right records and prepare a next step. Your team decides which actions need approval before the agent can take them.',
    """
<h2>Which work needs an agent?</h2>
<p>Use an agent when the input varies and the next lookup depends on what someone wrote. A prospect might ask about two products, reference a previous quote and request a call in one email. An agent can separate those requests and find the relevant account history.</p>
<p>A region code, an unsubscribe flag or an existing account owner should be checked by a rule. The model never needs to guess a value your systems already hold.</p>
<h2>A quote request, step by step</h2>
<ol><li><strong>Read the request.</strong> Extract the products, quantities and timing. Keep a link to the original message so a reviewer can check the interpretation.</li>
<li><strong>Look up the account.</strong> Search only records the current user can access. If two accounts match, send the request to a person.</li>
<li><strong>Prepare the response.</strong> Retrieve approved product details, draft a reply and list any missing inputs. Leave pricing blank when the approved source has no value.</li>
<li><strong>Get approval.</strong> An authorised person checks the draft. Log the outcome against the original request so that a retry cannot send a second quote.</li></ol>
<h2>What comes with the build?</h2>
<p>We define the allowed tools and data fields, agree on example inputs and expected outcomes, then deliver the connected workflow, test results and a handover guide. For a knowledge assistant, we also test whether it can show which document supports its answer.</p>
<p><a href="/n8n-lead-routing-template/#replies">Test 12 model outputs</a> to see how a workflow handles an opt-out, a missing confidence score and conflicting instructions.</p>
<h2>How do you check whether it works?</h2>
<p>Keep a set of labelled requests the agent hasn’t seen. Measure correct actions, missed escalations, cost per resolved request and how often a reviewer rewrites the answer. Inspect high-risk misses separately. An average score can hide a single quote sent to the wrong account.</p>
<div class="note"><strong>See the implementation</strong><p>Our <a href="/n8n-multi-agent-workflow/">three-agent n8n example</a> shows how we separate research, drafting and reply handling. Each step has a different job and a different set of tools.</p></div>
<h2>Can we start with draft-only access?</h2>
<p>Yes. Start in a test inbox or route drafts to a reviewer. Add permission to write to a CRM or send messages only after you’ve reviewed the failure cases and agreed on a rollback plan.</p>
""", ['n8n-multi-agent-workflow','n8n-automation','ai-reporting','automation-roi-calculator'])

add('n8n-automation', 'Service', 'n8n workflow automation',
    'n8n workflow automation and API integration services',
    'Connect HubSpot, Airtable, inboxes and custom APIs with n8n. AetherFlow builds workflows with duplicate checks, error alerts and a documented handover.',
    'Workflow engineering', 'n8n workflow automation services',
    'We build and repair n8n workflows that move records between business systems. Each project defines what starts the workflow, which system owns each field and who deals with failures.',
    """
<h2>When does n8n make sense?</h2>
<p>Start with the tools you already have. If one CRM can complete the whole job, keep it there. n8n is useful when a single enquiry needs information from a form, an external API, an inbox and a CRM, each with different failure modes.</p>
<h2>Example scope for client onboarding</h2>
<p>An agency marks a deal as won in HubSpot. It needs a project in the delivery system and a checklist in Airtable, then a message for the account lead. The project must exist exactly once, even if the CRM repeats the event.</p>
<div class="tablebox"><table><caption>Acceptance tests for a handover</caption><thead><tr><th scope="col">Test input</th><th scope="col">Expected behaviour</th></tr></thead><tbody>
<tr><td><span class="col-label" aria-hidden="true">Test input</span>New deal with all required fields</td><td><span class="col-label" aria-hidden="true">Expected behaviour</span>Create the project, save its ID on the deal and notify the account lead.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Test input</span>Same event delivered twice</td><td><span class="col-label" aria-hidden="true">Expected behaviour</span>Reuse the stored project ID. Send no duplicate notification.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Test input</span>Missing start date</td><td><span class="col-label" aria-hidden="true">Expected behaviour</span>Ask the deal owner for the date before creating the project.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Test input</span>Project created, CRM write fails</td><td><span class="col-label" aria-hidden="true">Expected behaviour</span>Reconcile using the deal ID before resuming the incomplete write.</td></tr></tbody></table></div>
<h2>Can you repair an existing workflow?</h2>
<p>Yes. Share a redacted workflow export and one example of a failed run. We trace the last successful step, reproduce the failure with test records and check what happens on a retry. We can separate fixes to the existing flow from changes that need a new design.</p>
<h2>What do we own afterwards?</h2>
<p>The workflow runs in an account you or your client controls. We hand over the export, a field map, credential setup instructions, an alert destination and a recovery checklist. The scope identifies who will maintain the host and who will respond to failures.</p>
<p>Try our <a href="/n8n-lead-routing-template/">free n8n lead routing templates</a> to test account matches and AI replies without live credentials.</p>
<h2>Where does AI fit?</h2>
<p>AI can extract details from a long brief or classify an incoming reply. Validate that output before updating a record. Our <a href="/n8n-multi-agent-workflow/">published example</a> shows where the model hands a structured result back to the workflow.</p>
""", ['hubspot-vs-n8n','n8n-multi-agent-workflow','hubspot-automation','automation-roi-calculator'])

add('hubspot-automation', 'Service', 'HubSpot & CRM integration',
    'HubSpot automation and lead routing services',
    'Fix unassigned leads, duplicate CRM records and unreliable handoffs. See AetherFlow’s HubSpot routing example and the tests we use before rollout.',
    'Revenue operations', 'HubSpot automation and CRM integration',
    'AetherFlow helps revenue operations teams decide who owns each lead, how systems exchange data and when a person should review a record. We use native HubSpot workflows where they cover the full process.',
    """
<h2>Why do leads end up with the wrong owner?</h2>
<p>Two rules may both apply. An existing customer in London might qualify for a new regional sales queue even though an account manager already owns the relationship. If two systems change the owner independently, the last write wins.</p>
<h2>A sample lead routing policy</h2>
<p>Write the rules in order. Stop at the first match and record which rule fired. This example assumes account continuity takes priority over geography.</p>
<ol><li><strong>The lookup failed or returned multiple accounts.</strong> Hold the record for review before changing ownership.</li><li><strong>One account matches and has an owner.</strong> Keep the owner and add a follow-up task if one is needed.</li><li><strong>New sales enquiry with a supported territory.</strong> Assign it to an eligible rep in that territory.</li><li><strong>No match.</strong> Create an exception for the operations team with the missing information.</li></ol>
<div class="note"><strong>Read the routing code</strong><p>The <a href="https://github.com/binary-exe/revops-autopilot-mvp/blob/d7c60b8e7fbe752623d73e2fccd152c0f6c133d5/apps/worker/src/services/routing-evaluator.ts">RevOps Autopilot evaluator</a> sorts enabled rules by priority, keeps an evaluation log and stops on the first match. The policy above is an example configuration. The evaluator returns an empty action set when no rule matches, so define a fallback explicitly.</p></div>
<h2>Which fields should sync both ways?</h2>
<p>Choose one owner per field before wiring up a two-way sync. For example, the CRM can own lifecycle stage while a billing tool owns subscription status. Write back an external ID and define which events should trigger an update to prevent a loop.</p>
<p><a href="/n8n-lead-routing-template/#crm">Test these rules on 10 fictional CRM records</a> before changing assignments.</p>
<h2>How do we switch over?</h2>
<p>Run the proposed rules against a redacted sample. Compare the existing and proposed owner for each record, check exceptions with sales operations and enable writes for one segment first. The handover includes a field map, rule order, exception process and rollback instructions.</p>
<p>Compare <a href="/hubspot-vs-n8n/">HubSpot workflows and n8n</a> before adding a separate automation platform.</p>
""", ['hubspot-vs-n8n','n8n-automation','ai-agent-development','white-label-ai-development'])

add('ai-reporting', 'Service', 'AI reporting & analytics',
    'AI reporting and custom data analytics services',
    'Ask questions about sales data and check the answer against the query. Explore AetherFlow’s approach to AI reporting, SQL validation and predictive modelling.',
    'Data and machine learning', 'AI reporting your team can check',
    'We build reporting tools that turn business questions into queries, run them against approved data and show how the answer was calculated. Start with one report your team already knows how to verify.',
    """
<h2>What happens when someone asks about revenue?</h2>
<p>First, define revenue. An order total, a paid invoice and a recognised sale can each produce a different number for the same month. We agree on the source, date field, currency and treatment of refunds before the assistant answers a question.</p>
<p>The assistant can then choose the query. The database performs the calculation, and a reviewer can inspect the filters, rows and date range that produced the result.</p>
<h2>One wrong answer worth studying</h2>
<p>In a <a href="https://github.com/binary-exe/insightlens/blob/80c08e0152c2f28fefe57c6c4cc7982a85d1ba17/eval/results_ollama.md">published InsightLens evaluation</a>, a local Llama 3.2 3B model answered 11 of 12 questions correctly on one online store dataset. The question it missed compared the average discount on returned and kept orders. The numbers in the answer still passed a separate numerical check.</p>
<div class="note"><strong>Why that matters</strong><p>A number can appear in the query result and still answer the wrong question. Test the underlying grouping and filters against a <a href="https://github.com/binary-exe/insightlens/blob/80c08e0152c2f28fefe57c6c4cc7982a85d1ba17/eval/questions.json">known reference query</a>. This small benchmark describes one test run. It does not predict accuracy on your company’s data.</p></div>
<h2>What do we deliver?</h2>
<ul><li>A map of approved data sources and agreed metric definitions.</li><li>A reporting interface with the query and source visible alongside the answer.</li><li>A set of reference questions and expected results your analyst can run again after changes.</li></ul>
<h2>Can you add a predictive model?</h2>
<p>Yes, when there is a decision the prediction can change and enough historical examples to evaluate it. For lead scoring, compare a model with your current rule on a later time period. Check the cost of missed opportunities before changing sales priorities.</p>
""", ['ai-agent-development','ai-automation-services','automation-roi-calculator'])

add('white-label-ai-development', 'Service', 'White-label delivery',
    'White-label AI development for agency partners',
    'Offer white-label AI development through your agency. You own pricing and client communication while AetherFlow scopes, builds and documents the work.',
    'For agency partners', 'White-label AI development for agencies',
    'Your agency sells and manages the project. AetherFlow works behind the scenes on technical scoping, implementation, testing and handover. We join a client conversation only if you invite us.',
    """
<h2>What can you send before a sales call?</h2>
<p>Send a redacted brief with the trigger, systems involved, expected result and one thing that must never happen. Include any limits on access or hosting. You can leave the client’s name out.</p>
<div class="note"><strong>Example brief</strong><p>“Our client gets demo requests from three websites. Route each one to a HubSpot owner, preserve existing account relationships and alert sales if nobody can take the lead. A repeated form submission must never create a second deal.”</p></div>
<h2>How do we turn that into a quote?</h2>
<p>We identify which form events are available, how the CRM recognises a company and who owns exceptions. We separate the first release from optional additions, such as AI classification of free-text enquiries. Your agency can then quote against a defined set of acceptance tests.</p>
<h2>Who manages the client relationship?</h2>
<p>You set the client price and send updates under your brand. We agree on communication, confidentiality and any non-solicitation terms before client access. We can prepare technical notes for you or join a call as part of your team by agreement.</p>
<h2>Who owns the implementation?</h2>
<p>Production runs in accounts your agency or client controls. We document the configuration, test records, known limits and recovery steps. At handover, you can remove our access or agree on ongoing maintenance.</p>
<h2>How much does a build cost?</h2>
<p>Use our <a href="/ai-automation-cost/">implementation cost breakdown</a> to separate setup, support and review time before quoting your client.</p>
<p>We quote against the agreed scope. The largest variables are the number of systems, missing API access, data cleanup and how much review an action needs. Request a separate estimate for recurring hosting, model usage and support so you can price the client contract accurately.</p>
<p>Building for your own team? See <a href="/ai-automation-services/">direct implementation services</a>.</p>
""", ['hubspot-automation','ai-agent-development','n8n-automation','automation-roi-calculator'])

add('ai-automation-services', 'Service', 'Direct implementation',
    'AI automation services for B2B operations teams',
    'Work directly with AetherFlow to automate sales handoffs, support triage and reporting. Choose a first workflow, define success and plan a measured rollout.',
    'For in-house teams', 'AI automation for B2B operations teams',
    'You can hire AetherFlow directly to automate a business process. We start with one repeated task, measure the work involved and design a pilot your team can evaluate before a wider rollout.',
    """
<h2>Where should we start?</h2>
<p>Pick a process that happens frequently, has a clear owner and produces an outcome you can check. A slow handoff between a shared inbox and a CRM is easier to evaluate than a broad request to “add AI to sales”.</p>
<p>Compare the <a href="/ai-automation-cost/">first-year cost of automation</a> with the time your team spends on the same tasks today.</p>
<div class="tablebox"><table><caption>Choose a first workflow</caption><thead><tr><th scope="col">Current problem</th><th scope="col">First build</th><th scope="col">Measure</th></tr></thead><tbody>
<tr><td><span class="col-label" aria-hidden="true">Current problem</span>Demo requests sit unassigned</td><td><span class="col-label" aria-hidden="true">First build</span><a href="/hubspot-automation/">CRM routing</a> with a fallback queue</td><td><span class="col-label" aria-hidden="true">Measure</span>Time to first owner</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Current problem</span>Staff re-read long email threads</td><td><span class="col-label" aria-hidden="true">First build</span><a href="/ai-agent-development/">A triage agent</a> that drafts a summary and action</td><td><span class="col-label" aria-hidden="true">Measure</span>Review minutes and missed escalations</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Current problem</span>Weekly reports require spreadsheet joins</td><td><span class="col-label" aria-hidden="true">First build</span><a href="/ai-reporting/">A reporting pipeline</a> with agreed metrics</td><td><span class="col-label" aria-hidden="true">Measure</span>Preparation time and reconciliation errors</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Current problem</span>Client onboarding repeats data entry</td><td><span class="col-label" aria-hidden="true">First build</span><a href="/n8n-automation/">An n8n integration</a> with duplicate checks</td><td><span class="col-label" aria-hidden="true">Measure</span>Duplicate projects and manual corrections</td></tr>
</tbody></table></div>
<h2>What happens during an automation audit?</h2>
<p>We map the current process together, identify steps a rule can handle and isolate the parts that need judgement. We compare the likely value of saved time with implementation and operating costs. Use the <a href="/automation-roi-calculator/">automation calculator</a> to test your own assumptions first.</p>
<h2>How will the pilot work?</h2>
<p>Run a small sample alongside the current process. Check the suggested action, reviewer time and exception rate before the workflow can change live records. If the manual check takes as long as the original task, simplify the design or stop the pilot.</p>
<h2>Can you work with our current stack?</h2>
<p>We can work with HubSpot, Salesforce, Pipedrive, Airtable, n8n and custom APIs. A short access review identifies missing permissions and plan restrictions. The handover names the system owner, the person who handles exceptions and the steps to pause the workflow.</p>
""", ['automation-roi-calculator','ai-agent-development','n8n-automation','hubspot-automation'])

add('n8n-multi-agent-workflow', 'Article', 'A three-agent n8n workflow',
    'An n8n multi-agent workflow for lead qualification',
    'Inspect AetherFlow’s published n8n workflow for qualification, drafting and reply handling. Follow the Airtable handoffs and see which decisions stay in code.',
    'Engineering walkthrough', 'How three n8n agents share a lead record',
    'AetherFlow’s pipeline uses Airtable to pass one lead between a qualifier, a writer and a reply handler. A separate extraction step turns incoming company data into fields before an agent uses it.',
    """
<p><a class="source" href="https://github.com/binary-exe/ai-automation-portfolio/tree/efccb35a0225b43c7aa559453f24e28d234d6943/01-aetherflow-multi-agent-pipeline">View the workflow and its design notes on GitHub ↗</a></p>
<h2>Why split the work?</h2>
<p>Research can happen before a writer has anything to say. A reply might arrive days later and change what should happen next. Keeping those jobs separate means an incoming reply can change the lead record without restarting research or triggering another introduction.</p>
<div class="tablebox"><table><caption>How the published workflow is organised</caption><thead><tr><th scope="col">Stage</th><th scope="col">Input and decision</th><th scope="col">Record change</th></tr></thead><tbody>
<tr><td><span class="col-label" aria-hidden="true">Stage</span>Intake</td><td><span class="col-label" aria-hidden="true">Input and decision</span>Extract fields, normalise them and look up a possible duplicate.</td><td><span class="col-label" aria-hidden="true">Record change</span>Create a record only when it passes the checks.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Stage</span>Qualifier</td><td><span class="col-label" aria-hidden="true">Input and decision</span>Look up the company website when the initial description is insufficient.</td><td><span class="col-label" aria-hidden="true">Record change</span>Save the assessment and segment.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Stage</span>Writer</td><td><span class="col-label" aria-hidden="true">Input and decision</span>Read the segment playbook and prior messages. Prepare structured output for validation.</td><td><span class="col-label" aria-hidden="true">Record change</span>Update the lead after the send step.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Stage</span>Reply handler</td><td><span class="col-label" aria-hidden="true">Input and decision</span>Match the sender, look up history and classify the reply.</td><td><span class="col-label" aria-hidden="true">Record change</span>Choose a branch for opt-out, an absence, a draft or another permitted response.</td></tr>
</tbody></table></div>
<h2>Follow one example reply</h2>
<p>Imagine a contact writes, “I’m away until Monday. Please remove me from your list.” A model might recognise an absence and propose another attempt next week. The opt-out should take priority.</p>
<p>For a client implementation, we would add this exact conflict to the test set. A passing run marks the contact as suppressed, cancels any pending follow-up and checks suppression again immediately before a send. The public workflow contains separate response branches. Our <a href="/n8n-lead-routing-template/#replies">standalone reply routing test</a> checks the decision. A rollout still needs to verify the actual cancellation and suppression writes.</p>
<h2>What stays outside the AI agent?</h2>
<p>Keep duplicate detection, required fields, permission checks and the final decision to send in explicit workflow steps. A structured reply can still be wrong. Put the ambiguous cases into a review queue and record the reviewer’s decision.</p>
<h2>What would you measure?</h2>
<p>Count duplicate records prevented, incorrect classifications on labelled examples, draft edits and cost per accepted lead. Compare those figures with your manual process. The repository includes modelled costs. It does not establish a customer’s conversion rate or savings.</p>
<p>Use a test inbox and synthetic records when adapting the design. Leave delivery disabled until the scope, recipients and stop conditions have been reviewed.</p>
""", ['ai-agent-development','n8n-automation','white-label-ai-development','hubspot-vs-n8n'])

add('n8n-lead-routing-template', 'Article', 'Free n8n routing templates',
    'Free n8n lead routing templates for CRM and AI replies',
    'Download two n8n JSON workflows to test CRM lead assignment and AI reply routing. Reproduce 22 synthetic cases without credentials, emails or CRM writes.',
    'Engineering case studies', 'Test lead routing in n8n before you connect a CRM',
    'What happens if two accounts match one lead? What if an AI agent wants to follow up after an opt-out? Run these two free workflows to see which rule wins.',
    """
<div class="note"><strong>Two standalone n8n templates</strong>
<p><a href="/templates/crm-routing.json" download>Download CRM lead routing (JSON)</a> &middot; 10 cases</p>
<p><a href="/templates/ai-reply-routing.json" download>Download AI reply routing (JSON)</a> &middot; 12 cases</p>
<p>Each file starts manually and contains its own sample records. No signup, API key, live CRM or AI subscription is required.</p></div>
<h2>How to run the tests</h2>
<ol><li>Open a blank workflow in n8n. In the workflow menu, import one JSON file from your computer. See <a href="https://docs.n8n.io/workflows/export-import/">n8n's import instructions</a>.</li>
<li>Run the workflow manually. Open <strong>Check outcomes</strong> and compare the expected and actual decision for each record.</li>
<li>Try a failure. In <strong>Synthetic cases</strong>, change the first expected outcome to "wrong". Run again. The last node should stop and name the case. Undo the change.</li>
<li>To test your own policy, add a fictional example with an expected outcome agreed by your operations team. Change <strong>Evaluate policy</strong> separately. Keep customer data out of the test file.</li></ol>
<h2 id="crm">Case 1. Two accounts match a lead with an owner</h2>
<p>A UK enquiry arrives with owner O1. The account lookup returns two possible companies. A rule that checks the owner first would keep O1 even though the lookup cannot establish which account they own.</p>
<p>Our test checks the number of matches first. The same lead with one match keeps O1. With two matches it goes to review. This lets the reviewer resolve the account before a task or notification goes to the wrong team.</p>
<div class="tablebox"><table><caption>CRM decisions across 10 examples</caption><thead><tr><th scope="col">Decision</th><th scope="col">Cases</th><th scope="col">Reason</th></tr></thead><tbody>
<tr><td><span class="col-label" aria-hidden="true">Decision</span>Keep owner</td><td><span class="col-label" aria-hidden="true">Cases</span>2</td><td><span class="col-label" aria-hidden="true">Reason</span>One matched account with an owner, even if country is missing</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Decision</span>Regional queue</td><td><span class="col-label" aria-hidden="true">Cases</span>3</td><td><span class="col-label" aria-hidden="true">Reason</span>Unassigned lead with a supported country code</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Decision</span>Review</td><td><span class="col-label" aria-hidden="true">Cases</span>5</td><td><span class="col-label" aria-hidden="true">Reason</span>Multiple matches, missing lookup, inconsistent owner or unusable territory</td></tr>
</tbody></table></div>
<p>The example maps GB to the UK queue and DE, AT and CH to the DACH queue. Replace those groups with your territories. A missing lookup result is different from a successful lookup with zero matches. Only the second can safely proceed as a new account under this policy.</p>
<p>Before enabling <a href="/hubspot-automation/">HubSpot assignment</a>, verify that the owner is active, confirm team capacity and check whether a second workflow can overwrite the result. See <a href="/hubspot-vs-n8n/">where HubSpot and n8n should share responsibility</a>.</p>
<h2 id="replies">Case 2. An opt-out inside an out-of-office reply</h2>
<p>"I'm away until Monday. Please remove me from your list." Suppose a classifier recommends a follow-up in 14 days with 99% confidence. A separate opt-out flag is also true. Which instruction should win?</p>
<p>In our <a href="/n8n-multi-agent-workflow/">three-agent pipeline</a>, the reply handler branches on the recommended action. This standalone test adds an independent check before that branch. A known suppression or opt-out wins even when the model appears confident.</p>
<p>Of 12 synthetic inputs, <strong>four returned suppress, five went to review and one each returned hold, draft and close</strong>. The policy sends conflicting recommendations and missing confidence scores to review. The 0.70 threshold is an example setting. Calibrate it on labelled replies before using it in your own workflow.</p>
<p>The test supplies the opt-out flag and classifier fields. It cannot tell you whether a model will detect a removal request in real text. A suppress decision here is a label. A live system must also save the suppression, cancel pending follow-ups and check again immediately before delivery.</p>
<h2>What did we verify?</h2>
<p>We imported both JSON files into a clean n8n 1.97.1 installation and ran them with the n8n command line. All 22 decisions matched the expected labels and the results CSV. We then checked two copies with a deliberately incorrect expectation. The checks flagged UK enquiry and Explicit removal by name. These examples test rule order on synthetic inputs. They do not establish model accuracy or customer outcomes.</p>
<p><a href="/templates/routing-results.csv" download>Download all 22 expected and observed decisions (CSV)</a></p>
<h2>How would this work with your data?</h2>
<p>Start with the last lead your team had to reassign. Describe the competing rules, which system owns each field and who should have received it. Leave names and email addresses out. <a href="#contact">Send us that example</a> to scope an <a href="/n8n-automation/">n8n implementation</a>.</p>
""", ['n8n-automation','hubspot-automation','n8n-multi-agent-workflow','ai-agent-development'])

add('ai-automation-cost', 'Article', 'AI automation costs',
    'AI automation implementation costs and payback',
    'Budget an AI automation project with a worked $5,400 first-year example. Compare setup, support and review costs, then calculate your break-even volume.',
    'Budget guide', 'How much does AI automation cost?',
    'A workflow that costs $3,000 to build and $200 a month to run costs $5,400 in its first year before staff time. Here is how to decide whether an agency should buy it.',
    """
<p>These are illustrative US dollar budgets for a lead routing workflow. AetherFlow quotes each project after reviewing the scope. The figures below are planning assumptions, not market averages or client results.</p>
<h2>What does the $3,000 build include?</h2>
<p>Imagine an agency processing 400 enquiries a month. A coordinator reads each brief, checks HubSpot for an existing owner and creates a follow-up task. The agency wants to cut handling time from eight minutes to two while keeping a person responsible for ambiguous requests.</p>
<div class="tablebox"><table><caption>One-time implementation budget</caption><thead><tr><th scope="col">Work</th><th scope="col">Example allocation</th></tr></thead><tbody>
<tr><td><span class="col-label" aria-hidden="true">Work</span>Map ownership rules and label sample enquiries</td><td><span class="col-label" aria-hidden="true">Example allocation</span>$450</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Work</span>Connect the form to HubSpot and prevent duplicate tasks</td><td><span class="col-label" aria-hidden="true">Example allocation</span>$1,200</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Work</span>Classify free text and route uncertain cases to a reviewer</td><td><span class="col-label" aria-hidden="true">Example allocation</span>$600</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Work</span>Test failures, set up alerts and train the owner</td><td><span class="col-label" aria-hidden="true">Example allocation</span>$750</td></tr>
</tbody></table></div>
<p>This assumes one form, one CRM and working API access. Historical data cleanup, a second client account and automatic outbound replies would each change the scope.</p>
<h2>What will it cost each month?</h2>
<p>Allow $50 for workflow hosting, $30 for model calls and $120 for monitoring and maintenance in this example. Check actual usage limits and any CRM upgrade before signing. Ask who handles a failed sync on a Friday afternoon and whether recovery is included.</p>
<p>At $30 an hour, two minutes of review on 400 briefs costs another $400 in staff time each month. That brings first-year cost to <strong>$10,200 including review</strong>. Handling the same volume manually costs $19,200 in staff time. The difference is $9,000 in potential capacity over the year. Cash savings depend on whether that time replaces paid work or creates billable capacity.</p>
<h2>How many leads justify the investment?</h2>
<p>Six minutes saved at $30 an hour is $3 per lead. To recover setup within a year, cover $250 of setup and $200 of operating costs each month. Divide $450 by $3 and the threshold is <strong>150 leads a month</strong>, assuming running costs stay flat.</p>
<ul>
<li><strong>100 leads a month.</strong> The workflow frees $300 of time each month. After running costs, the $100 left takes 30 months to cover setup.</li>
<li><strong>400 leads a month.</strong> The monthly value after running costs is $1,000. Setup pays back in three months.</li>
<li><strong>400 leads with five minutes of review each.</strong> The monthly value falls to $400. Payback stretches to 7.5 months.</li>
</ul>
<div class="note"><strong>Test your own numbers</strong><p>Open the <a href="/automation-roi-calculator/#estimate">automation ROI calculator</a> with the 400-lead example. Replace the task count with last month's volume. Include time spent correcting errors in the remaining minutes per task.</p></div>
<h2>When can you skip the AI component?</h2>
<p>If the form already captures territory and service type, try <a href="/hubspot-automation/">HubSpot routing rules</a> first. Use <a href="/n8n-automation/">n8n</a> if ownership depends on another system. Consider an <a href="/ai-agent-development/">AI agent</a> when someone still has to interpret open-ended briefs. Test it against the same enquiries a coordinator reviewed and count incorrect assignments.</p>
<h2>What should you ask for in a quote?</h2>
<p>Ask each supplier to price the same acceptance test. Submit a lead twice, change its account owner, then simulate a CRM outage. The workflow should create one task, honour the current owner and recover without losing the enquiry. Request separate figures for setup, ongoing support and extra volume.</p>
<p>For <a href="/white-label-ai-development/">agency delivery</a>, separate shared development from per-client configuration. For an <a href="/ai-automation-services/">internal build</a>, name the person who will review failures after handover.</p>
<p><a href="#contact">Request a scoped estimate</a> with your monthly volume, current handling time and systems involved. Describe one exception without including client details.</p>
""", ['automation-roi-calculator','hubspot-vs-n8n','n8n-multi-agent-workflow','ai-automation-services'])

add('hubspot-vs-n8n', 'Article', 'HubSpot workflows vs n8n',
    'HubSpot workflows vs n8n for lead routing',
    'Choose between native HubSpot workflows, n8n or a combined design. Compare routing rules, external lookups and error recovery with a worked lead example.',
    'Decision guide', 'Should lead routing live in HubSpot or n8n?',
    'Keep routing in HubSpot when the necessary fields, rules and actions already live there. Add n8n when you need to coordinate external tools or recover a partly completed operation across systems.',
    """
<h2>Compare the same lead in two setups</h2>
<p>A buyer asks for a demo. You have the buyer’s work email, country and free-text message. The important question is where the information needed to assign the lead lives.</p>
<div class="tablebox"><table><caption>Choose where the decision belongs</caption><thead><tr><th scope="col">Requirement</th><th scope="col">Start with</th><th scope="col">Reason</th></tr></thead><tbody>
<tr><td><span class="col-label" aria-hidden="true">Requirement</span>Keep a known account owner or rotate among eligible reps</td><td><span class="col-label" aria-hidden="true">Start with</span>HubSpot</td><td><span class="col-label" aria-hidden="true">Reason</span>The owner and team are already in the CRM. Check that your subscription supports rotation.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Requirement</span>Read a territory from an external system, then assign the record</td><td><span class="col-label" aria-hidden="true">Start with</span>Both</td><td><span class="col-label" aria-hidden="true">Reason</span>n8n retrieves and validates the territory. HubSpot owns the assignment.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Requirement</span>Create a project, send an alert and recover from a failed write</td><td><span class="col-label" aria-hidden="true">Start with</span>n8n</td><td><span class="col-label" aria-hidden="true">Reason</span>Each external step needs its own success check and recovery path.</td></tr>
<tr><td><span class="col-label" aria-hidden="true">Requirement</span>Classify an ambiguous message</td><td><span class="col-label" aria-hidden="true">Start with</span>Review queue</td><td><span class="col-label" aria-hidden="true">Reason</span>Have a person resolve borderline cases before letting an AI classification trigger a write.</td></tr>
</tbody></table></div>
<h2>What can break when both run?</h2>
<p>Suppose n8n reads a new contact and starts a territory lookup. A sales manager assigns that contact while the lookup runs. A delayed update could erase the manager’s choice. Give the owner field one writer. Let n8n send the territory and let HubSpot check for an existing owner just before assignment.</p>
<h2>Three tests before enabling writes</h2>
<ol><li>Submit the same event twice. Confirm that there is one task and one owner.</li><li>Delay the lookup, assign an owner by hand, then release the lookup. Confirm that the manual assignment survives.</li><li>Return an unsupported territory. Confirm that an exception reaches a named person with a record link.</li></ol>
<h2>Which is cheaper?</h2>
<p>Compare the incremental cost on your current plans, staff time to resolve failures and the effort needed to keep mappings current. A workflow that saves a subscription but requires frequent manual repair may cost more. Put both cases through the <a href="/automation-roi-calculator/">same calculation</a>.</p>
<h2>Check the product details</h2>
<p>Review <a href="https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows">HubSpot’s owner assignment documentation</a> for access and subscription requirements. For external operations, check the <a href="https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.hubspot/">n8n HubSpot node</a> and <a href="https://docs.n8n.io/flow-logic/error-handling/">error workflow guide</a>.</p>
""", ['hubspot-automation','n8n-automation','n8n-multi-agent-workflow'])

add('automation-roi-calculator', 'Tool', 'Automation ROI calculator',
    'Automation ROI calculator with review time and costs',
    'Estimate time saved, monthly net value and payback for an AI workflow. Include human review, setup and operating costs. No signup or data upload.',
    'Free planning tool', 'Automation ROI calculator',
    'Estimate the value of time an automation could free up. Include the minutes people will still spend checking results and fixing exceptions. The calculator runs in this browser.',
    """
<p>Need a budget first? See <a href="/ai-automation-cost/">how to estimate AI automation costs</a> for a lead routing project.</p>
<div id="estimate">
<h2>Test your own numbers</h2>
<p>All costs are in US dollars. The starting values are an example, unrelated to AetherFlow’s pricing.</p>
<noscript><p>Enable JavaScript to edit the example. You can also use the formulas below.</p></noscript>
<div class="pair">
<label>Tasks per month<input name="count" type="number" required min="0" max="10000000" step="1" value="400" disabled></label>
<label>Hourly cost ($)<input name="rate" type="number" required min="0" max="100000" step="any" value="30" disabled></label>
<label>Minutes per task today<input name="before" type="number" required min="0" max="100000" step="any" value="8" disabled></label>
<label>Minutes left per task<input name="after" type="number" required min="0" max="100000" step="any" value="2" disabled></label>
<label>Monthly running cost ($)<input name="monthly" type="number" required min="0" max="100000000" step="any" value="200" disabled></label>
<label>One-time setup cost ($)<input name="upfront" type="number" required min="0" max="100000000" step="any" value="3000" disabled></label>
</div>
<dl class="results" aria-live="polite" aria-atomic="true">
<div><dt>Time freed each month</dt><dd data-value="hours">40 h</dd></div>
<div><dt>Net monthly value</dt><dd data-value="net">$1,000.00</dd></div>
<div><dt>Estimated payback</dt><dd data-value="payback">3.0 months</dd></div>
<div><dt>First-year net value</dt><dd data-value="year">$9,000.00</dd></div>
</dl>
<button type="button" class="reset" hidden>Reset example</button>
</div>
<h2>How is payback calculated?</h2>
<p>Multiply monthly volume by the minutes saved per task and divide by 60. Multiply those hours by the hourly cost and subtract monthly operating expenses. Divide setup cost by positive monthly net value to estimate payback in months. If net value is zero or negative, there is no payback under these assumptions.</p>
<p>In the starting example, 400 tasks × 6 minutes saves 40 hours. Valuing each hour at $30 gives $1,200 a month. After $200 in running costs, the $3,000 setup needs three months to pay back. First-year net value is 12 × $1,000 less $3,000, or $9,000.</p>
<h2>How much difference does review make?</h2>
<p>Change the remaining time to five minutes. You now free 20 hours, worth $600 per month. After costs, the monthly value drops to $400 and the estimated payback stretches to 7.5 months. This is why measuring real review time matters.</p>
<h2>What should you include?</h2>
<p>Count model calls, hosting, new licenses and support. Average the time spent on exceptions over all tasks. If one in ten tasks needs a ten-minute correction, add one minute per task. Include testing and training in the initial cost.</p>
<p>This simple estimate assumes constant volume and full use of the freed time. It excludes ramp-up and changes in revenue. Staff hours only turn into cash savings when spending actually falls.</p>
""", ['ai-automation-services','white-label-ai-development','hubspot-vs-n8n'])

add('about', 'About', 'About AetherFlow',
    'About AetherFlow and our engineering work',
    'Meet the people behind AetherFlow’s AI automation work. Explore public n8n, HubSpot and analytics projects and learn how we work with agency partners.',
    'About AetherFlow', 'The people behind the workflows',
    'AetherFlow is a remote engineering team building AI agents, workflow automation and CRM integrations for B2B agencies and in-house operations teams.',
    """
<h2>Who builds the systems?</h2>
<p>Abdullah Javaid is an AI automation engineer at AetherFlow. His work spans CRM integrations, n8n workflows and AI-assisted reporting. Explore his <a href="https://github.com/binary-exe/ai-automation-portfolio">public engineering portfolio</a> or visit <a href="https://www.linkedin.com/company/aetherflow-technologies/">AetherFlow on LinkedIn</a>.</p>
<h2>What can you inspect before a call?</h2>
<ul><li><a href="/n8n-multi-agent-workflow/">AetherFlow’s lead workflow</a> shows how three agents pass work between them through Airtable.</li>
<li><a href="https://github.com/binary-exe/revops-autopilot-mvp">RevOps Autopilot</a> demonstrates how a routing engine can evaluate rules in order and log a decision.</li>
<li><a href="https://github.com/binary-exe/insightlens">InsightLens</a> lets a user compare a plain-language answer with the SQL used to produce it.</li></ul>
<p>These are engineering examples. Client work stays private unless the client approves publication.</p>
<h2>How do you work across time zones?</h2>
<p>We work remotely with overlap across UK, European and Gulf business hours. We agree on a point of contact and a review schedule before starting. Written updates cover what changed, what needs a decision and what happens next.</p>
<h2>Can our agency stay client-facing?</h2>
<p>Yes. Our <a href="/white-label-ai-development/">white-label delivery process</a> keeps you in charge of the account and pricing. In-house teams can also <a href="/ai-automation-services/">work with us directly</a>.</p>
""", ['white-label-ai-development','ai-automation-services','n8n-multi-agent-workflow'],page_type='AboutPage')

add('privacy','Info','Privacy notice','Privacy notice for project enquiries',
    'How the AetherFlow website handles a project enquiry, referral information and the inputs you enter into the automation calculator.',
    'Website information', 'Privacy notice',
    'This notice covers project enquiries and the planning tools on aetherflow.tech.',
    """
<h2>Project enquiries</h2>
<p>The form asks for your name, work email and a project description. You can also share your company, service interest and how you heard about us. We use those details to understand the work, respond to your enquiry and discuss a possible project. Please keep credentials, personal client records and sensitive documents out of the form.</p>
<h2>Hosting and referral information</h2>
<p>Netlify hosts the site and processes form submissions. Its systems may process technical request information such as IP addresses. See <a href="https://www.netlify.com/privacy/">Netlify’s privacy policy</a> for more information.</p>
<p>To understand where enquiries come from, this site may keep the entry page path, referring hostname and a source label derived from that hostname or a recognised utm_source tag in browser session storage. The form includes those values and the current page path when submitted. It does not add a query string or the full referring URL to those fields. The optional source question lets you tell us directly.</p>
<h2>Calculator and examples</h2>
<p>The calculator and routing example work locally. Their inputs are not sent to AetherFlow. External links open services that have their own privacy practices.</p>
<h2>Contact</h2>
<p>Email <a href="mailto:contact@aetherflow.tech">contact@aetherflow.tech</a> with questions about your enquiry or to request access, correction or deletion. Include the email address you used to contact us.</p>
""", ['about','ai-automation-services'])

add('thanks','Info','Thank you','Project enquiry received',
    'Thanks for sending a project brief to AetherFlow.', 'Project enquiry','Thanks for your brief.',
    'We’ll review the details and reply to the email address you provided.',
    '<a class="btn" href="/">Return to AetherFlow</a>', private=True)
add('404','Info','Page not found','Page not found',
    'Find AetherFlow services, resources and contact information.', 'Error 404','We couldn’t find that page.',
    'The address may have changed. You can browse our services or send us a project brief.',
    '<a class="btn" href="/#services">Browse services</a>', private=True)
