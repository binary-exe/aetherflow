# Triage Gmail replies with Groq and Google Sheets

[Download the workflow JSON](gmail-reply-triage.json) using GitHub's **Download raw file** button. Import it as a new, inactive n8n workflow. The workflow handles labelled replies, records opt-outs, pauses follow-ups, and prepares unsent drafts. The public AetherFlow examples are unchanged.

## Test without accounts

Select **Test without accounts** as the trigger and run once. Open **Assert all 12 outcomes**. Each result should have matching expected and actual decisions and `pass: true`. For a negative test, change the first expected value to `draft`, run again, then undo the edit. The failed check should identify Explicit removal. Keep the two policy nodes identical when customizing rules.

## Prepare a sandbox

1. Create a private Google spreadsheet with three tabs named **Leads**, **Suppression** and **Events**. Paste the corresponding tab-separated line below into A1 of each tab. Keep the order and spelling. Format identifiers and addresses as plain text. Only Leads needs starter rows.
2. Add a single test address you control to Leads. Use unique, lowercase, trimmed email addresses. Set suppressed to TRUE or FALSE explicitly. Use FALSE for the initial interest test. Any entry in Suppression overrides FALSE in Leads.
3. In **Workbook settings**, replace the placeholder with the spreadsheet ID between `/d/` and `/edit` in the URL. Select the same Google Sheets credential in all seven Sheets nodes. If you refresh the columns, verify that the mappings still match the headers and that the lead update leaves suppressed alone.
4. Connect the same test Gmail account to both Gmail nodes. Create a Gmail label named `af-replies` and a filter that applies it as new messages arrive from approved test senders. Leave Simplify off and attachments disabled.
5. In a Groq Free plan account, create an API key at [Groq API Keys](https://console.groq.com/keys). In **Classify reply with Groq**, select Generic Credential Type / Header Auth. Create a credential with field name `Authorization` and field value `Bearer YOUR_GROQ_API_KEY` (replace the placeholder in n8n's credential editor only). The endpoint is `https://api.groq.com/openai/v1/chat/completions` and the model is `openai/gpt-oss-20b` (hosted by Groq). It supports strict schema output ([docs](https://console.groq.com/docs/structured-outputs)). Verify your account's [free plan limits](https://console.groq.com/docs/rate-limits) before testing. Do not upgrade or enable paid usage. The timeout is 45 seconds, and API errors (including quota exhaustion) go to review without automatic retries or paid fallback. No keys are embedded.
6. Keep the workflow inactive while testing. Run the Gmail trigger manually against labelled fictional replies, one at a time. This path uses your Groq account quota, updates the spreadsheet and creates actual drafts. Use a free-plan account and keep paid usage disabled. Check the results before deciding whether to activate.

**Leads**

```tsv
email	suppressed	follow_up_paused	status	next_review_at	last_message_id
```

**Suppression**

```tsv
email	reason	message_id	recorded_at
```

**Events**

```tsv
message_id	email	decision	reason	confidence	next_review_at	received_at	state	draft_id
```

## Verify the results

| Test | Expected behavior |
| --- | --- |
| "I'm away, please remove me" | Skip Groq, upsert suppression, pause a unique matching lead and record blocked. |
| Blocked lead expresses interest | No model call or draft. Suppression wins. |
| Unknown sender writes "STOP" | Record suppression without creating a lead. |
| Missing permission, duplicate lead, invalid sender or missing lead | Review manually. No draft or ambiguous lead write. |
| Clear interest with a valid, high-confidence classification | Pause the lead and reserve the Gmail message ID in Events. Create an unsent draft and record its draft ID. |
| Out of office | Set a review timestamp 14 days from processing in UTC. No automatic restart. |
| Clear decline | Mark closed and keep follow-ups paused. |
| Model refusal, API failure, inconsistent output or confidence below 0.70 | Record needs_review with a reason. |
| Lead disappears before update | Record lead_update_unconfirmed. Do not draft. |
| Replay the same Gmail message ID | Skip the message without creating a second draft. |

## Operating limits and recovery

- Check Events for `needs_review`, `draft_pending`, `check_gmail`, due `review_scheduled` items and `lead_update_unconfirmed` reasons. Check Gmail before resolving a pending or failed draft. Replays skip reserved IDs. The draft uses editable, fixed wording. Verify the recipient, thread, latest permission and text before any manual send.
- The workflow never sends email or clears suppression. Your sending system must check Suppression, Leads.suppressed and Leads.follow_up_paused before every send. Stop on missing or duplicate records. Existing queued messages and drafts in other systems need separate handling.
- For low-volume, single-writer use. Run one execution at a time. Sheets operations are not transactional across concurrent runs. A failed lookup or write can stop a batch. Reconcile affected messages against Events and check existing drafts before replay. Set up failure alerts before using real data.
- The local checks use English heuristics. Quotes, signatures and other languages can cause misses or false positives. The model's confidence is a routing heuristic. For eligible leads, up to 4,000 characters of reply text go to Groq. The parser cannot guarantee removal of quoted or personal data. Review access and retention settings for Gmail, n8n, Groq and Sheets. Events stores the processing timestamp in received_at and a reason code rather than the full reply.

## Reproduce the checks

On December 24, 2026 the previous provider version imported into n8n 1.97.1. The manual branch passed all 12 policy checks. A second import with service nodes replaced by local test doubles passed 27 simulated messages, including a replay, API failure and missing lead. These checks do not verify the live integrations. The Groq migration also has local request-contract and failure-path tests. Re-run the 27-message mock batch after importing the updated template; live Groq, Gmail and Sheets still require configured sandbox credentials.

Run `node check.cjs` with Node 20 or later for structural checks, policy cases and a deliberate failure. Run `node check.cjs --mock mock.json` to generate the integration test workflow. Import mock.json in a disposable n8n instance and run the following with its assigned ID. Use a UTF-8 shell for the output file.

```sh
n8n execute --id=ID --rawOutput > result.log
node check.cjs --verify result.log
```

Use the original workflow JSON for the template. Keep mock.json for testing only.

## CRM template review

[The existing CRM workflow](../../public/templates/crm-routing.json) tests ten supplied cases. It preserves a supplied owner on a unique match, flags ambiguous matches and assigns queues by territory. It assumes a match count and owner are already known. An inactive owner can pass because the check accepts any non-empty name.

Keep it as a standalone example. For a separate Creator Hub submission, capture a form or webhook, normalize the account domain, look up accounts, verify active owners and route ambiguous matches to review. Save one assignment per lead with a replay check. Retain the ten examples and add inactive-owner and duplicate-event tests.
