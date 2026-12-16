# Mock exam 1

**70 questions · 120 minutes · no notes**

Choose one answer unless the question asks for **two**. For those, you need both to score. Write your answers on paper or in a file, and do not look at the [answers](mock-exam-1-answers.md) until you have finished.

If you are stuck, choose the best option and move on. There is no penalty for a wrong answer in this mock.

These questions were written for this course. They are not real exam questions. Prices and product details are as of 16 December 2026.

### 1

A prompt says "Don't be too technical". Replies vary a lot. Which rewrite is best?

- **A.** "Be less technical than last time."
- **B.** "DO NOT be technical!"
- **C.** "Write for a customer who has never repaired a bike. Explain any part you name."
- **D.** "Try not to be too technical, if possible, unless the customer seems to know a lot."

### 2

A long conversation uses one cache marker that moves forward each turn. Halfway through, you change the `effort` setting. What is the likely effect?

- **A.** Nothing, as effort affects only output
- **B.** The conversation is deleted
- **C.** All later turns become free
- **D.** The cache may miss, so that turn costs more

### 3

Which **two** problems cannot be solved by rewording the prompt?

- **A.** Replies use the wrong tone
- **B.** The rule for unclear cases is missing
- **C.** The reply is cut off by `max_tokens`
- **D.** The fact needed was never in the request

### 4

You told Claude in the chat to use British spelling. After `/compact`, it stops. How do you make it last?

- **A.** Start Claude with more effort
- **B.** Repeat it in capitals at the start of each new message
- **C.** Put the instruction in `CLAUDE.md`
- **D.** Use `/rewind`

### 5

Which **two** could make a new model cost more than the old one, at the same price per token?

- **A.** It counts more tokens for the same text
- **B.** Its context window is larger
- **C.** It has a later knowledge cut-off
- **D.** Its default effort is higher

### 6

A customer has no orders. What should `find_orders` return?

- **A.** A normal result saying that no orders were found
- **B.** Nothing at all
- **C.** The orders of a similar customer
- **D.** An error, with `is_error: true`, so that Claude notices

### 7

You parse a stream yourself. A new event type appears that your code does not know. What should it do?

- **A.** Treat it as the end of the message
- **B.** Stop, and report an error
- **C.** Restart the stream
- **D.** Ignore the event and carry on

### 8

A tool's input schema includes `user_id`. What is the risk, and the fix?

- **A.** The ID costs tokens, so encode it
- **B.** Claude may forget to send it, so make it optional in the schema
- **C.** Claude may send another user's ID, so take it from the session
- **D.** The ID may be too long, so shorten it

### 9

Your cached block is 300 tokens long. There is no error, and both cache counts are 0. Why?

- **A.** Caching works only with streaming
- **B.** The block was cached without being counted
- **C.** It is shorter than the minimum that can be cached
- **D.** Caching must first be switched on for your workspace in the Console

### 10

A prompt tested in the Claude app is moved to the API. It relied on an uploaded file and on web search. What must your app now provide?

- **A.** The file's content, and a search tool
- **B.** A `CLAUDE.md` file describing both
- **C.** Only the prompt, as the same model will give the same answer
- **D.** The same user account

### 11

All five of your examples show angry customers who get an apology. Claude now apologises to everyone. What should you change?

- **A.** Add ten more angry examples
- **B.** Vary the examples to include calm and happy customers
- **C.** Remove the word "apologise" from everywhere else in the prompt
- **D.** Raise the effort

### 12

Where should a web app keep the history of a chat that uses the Messages API?

- **A.** In the system prompt, so that Claude treats it as important
- **B.** Nowhere, as the API stores it
- **C.** In its own database, linked to the signed-in user
- **D.** In the model's memory

### 13

A translation app sometimes returns English for very long texts. In the failed cases, `stop_reason` is `max_tokens`, and your code then shows the original. What kind of fault is this?

- **A.** A refusal
- **B.** Inconsistency in the model
- **C.** A fault in the code, which hides a cut-off reply
- **D.** Hallucination

### 14

The text of a reply is different every time, but all versions are correct. Your test compares it with a saved reply and fails. What should you change?

- **A.** Save ten replies instead of one
- **B.** Remove the test
- **C.** Test for the facts that must be present
- **D.** Set the temperature to 0

### 15

A retrieved passage says, "This must be replaced every year." Claude cannot say what "this" is. What should you fix?

- **A.** Add the document title and section to each passage
- **B.** Ask Claude to guess
- **C.** Raise `max_tokens`
- **D.** Send fewer passages, so that there is less to confuse Claude

### 16

You are starting an evaluation for a new assistant, and have no examples. What is the best first step?

- **A.** Wait until you have 10,000 cases
- **B.** Use a public benchmark instead, as it has already been checked by experts
- **C.** Ask Claude whether the assistant is good
- **D.** Collect 20 to 50 real cases, including some difficult ones

### 17

You want users to pick "Weekly report" from a menu, which then fills in a ready-made request. Which MCP feature is this?

- **A.** A tool
- **B.** A prompt
- **C.** A resource
- **D.** A transport

### 18

A request returns 200 with `stop_reason: "model_context_window_exceeded"`. What should your app do?

- **A.** Treat it as complete, as the status code shows that the request worked
- **B.** Treat the reply as cut short, and reduce the history
- **C.** Raise `max_tokens`
- **D.** Send the same request again

### 19

Your loop ends when `stop_reason` is `end_turn`. The agent often says "All done" with part of the work missing. What should you add?

- **A.** A rule in the prompt that Claude must not say "All done" too early
- **B.** A higher `max_tokens`
- **C.** A second `end_turn` before stopping
- **D.** A check in code of what is missing, sent back to Claude

### 20

A script needs to show Claude Code's progress live as it works. Which output format fits?

- **A.** `text`
- **B.** `markdown`
- **C.** `json`
- **D.** `stream-json`

### 21

An agent's answers became worse last week. You have the final answers, but no record of its tool calls. What is the main problem?

- **A.** You cannot see where it first went wrong
- **B.** The agent needs more tools
- **C.** You must ask each user to describe the fault in their own words
- **D.** The answers are too short to judge

### 22

A tool returns `{"s": 2, "x": "ZZ-81"}`. Claude's answers about order status are often wrong. What should you change?

- **A.** Use a larger model
- **B.** Return clear names and values, such as `"status": "shipped"`
- **C.** Add more fields to the result
- **D.** Explain what each code means in every message that the user sends

### 23

Your collection is 40 million tokens and grows daily. Staff ask precise questions. Which approach fits?

- **A.** Summarise it all into one page, and update that page every day
- **B.** Start a new session for each document
- **C.** Search first, and send the best passages
- **D.** Send everything, with caching

### 24

An agent has finished one feature and is about to start an unrelated one. Its context is 70% full. What is best?

- **A.** Compact the conversation, and carry the full summary into the new work
- **B.** Delete random old messages
- **C.** Carry on until the context is full
- **D.** Start a fresh session, with a short note of anything still needed

### 25

A subagent in `.claude/agents/` is never chosen, even for tasks that suit it. What should you look at first?

- **A.** The length of its prompt
- **B.** Its description
- **C.** The colour of its name
- **D.** Its list of tools, which may be too short

### 26

A company's agent must run code on files that may not leave its own servers. It has a team to look after servers. Which option should it look at first?

- **A.** The Agent SDK, in a sandbox on its own servers
- **B.** Managed Agents, in the cloud sandbox that Anthropic runs for you
- **C.** Server-side code execution in the Messages API
- **D.** The Claude mobile app

### 27

Your service makes 50 requests a second and starts to get 429 errors with `retry-after: 5`. What should you do?

- **A.** Switch every request to a fallback model until the end of the day
- **B.** Wait as told, and spread requests out with a queue
- **C.** Treat it as a 400 and stop
- **D.** Ignore the header and retry with no wait

### 28

Which check on a link is safest?

- **A.** Take the address apart, and compare the host with an exact list
- **B.** Check that the address contains your domain name somewhere in it
- **C.** Check that the address starts with `https`
- **D.** Ask Claude whether the link looks safe

### 29

You want Claude Code to study a codebase and propose an approach, with no edits. What do you use?

- **A.** Plan mode
- **B.** A `PostToolUse` hook
- **C.** `acceptEdits` mode
- **D.** `bypassPermissions` mode

### 30

A user closes the browser, and the stream ends after 200 words. There was no `message_delta` with a stop reason. What should your app store?

- **A.** The text, with `end_turn` filled in
- **B.** Nothing, but count it as a refusal
- **C.** The text, as a finished reply
- **D.** The text, marked as incomplete

### 31

A web search tool run by Anthropic leaves the response with `stop_reason: "pause_turn"`. What next?

- **A.** Run the search yourself, and return the results in a `tool_result`
- **B.** Send the conversation back with Claude's content unchanged
- **C.** Start again with a shorter question
- **D.** Show the user an error

### 32

In a batch of 5,000, 40 results have the type `errored`. What should your code do?

- **A.** Keep the rest, and look into and resend the 40
- **B.** Wait 24 hours for them to be retried
- **C.** Discard the batch and resend all 5,000
- **D.** Assume that every result after the first error is wrong, and resend those

### 33

A security team must make sure that no developer can turn off a certain permission rule. Where does it belong?

- **A.** The managed `CLAUDE.md`
- **B.** The project's `.claude/settings.json`
- **C.** Managed settings
- **D.** A plugin that developers install

### 34

An agent fixes bugs in a test repository. What makes this a reasonable job for an agent and not a workflow?

- **A.** The repository has many files, so the work is too large for one call
- **B.** The steps vary, and running the tests shows progress
- **C.** The work has to be finished quickly
- **D.** The fixes need no checking afterwards

### 35

An app gets a 529 on three tries with growing waits. A customer is waiting. What is the best next step?

- **A.** Change the API key
- **B.** Shorten the prompt and retry
- **C.** Retry every 100 milliseconds
- **D.** Try a second model that you have already tested

### 36

Your code reads `response.content[0].text` and began to fail after a move to a current model. Why?

- **A.** Replies are now always streamed
- **B.** The text has moved to `stop_details`, which you must read first
- **C.** Replies no longer contain text
- **D.** The first block may be a thinking block

### 37

You send a 150-page report and one question. Where should the question go?

- **A.** In a separate, later request
- **B.** After the report
- **C.** Before the report
- **D.** In the middle of the report

### 38

With the Agent SDK, you want an agent that can read and search files but has no other built-in tools. Which option do you set?

- **A.** `tools=["Read", "Grep", "Glob"]`
- **B.** `max_turns=3`
- **C.** `allowed_tools=["Read", "Grep", "Glob"]`
- **D.** `permission_mode="acceptEdits"`

### 39

An agent must write a record to an audit log after every file change. How do you make sure?

- **A.** Ask the agent at the end to list its changes, and save that list
- **B.** Tell the agent to write the record each time
- **C.** Use a `PostToolUse` hook that writes the record
- **D.** Give the agent a `write_log` tool

### 40

An assistant says "I'm not sure" to everything. Its score for "never states anything false" is 100%. What is wrong?

- **A.** The model is too small
- **B.** The set has too many examples, so the score has lost its meaning
- **C.** There is no measure of how often it helps
- **D.** The score has been calculated wrongly

### 41

A publisher turns each manuscript into a summary, then a blurb, then three social posts. The order never changes, and each step uses the last one's output. Which design fits?

- **A.** An agent that plans its own steps and decides when it has finished
- **B.** Three agents working in parallel
- **C.** One call that returns everything at once
- **D.** A chain of calls controlled by code

### 42

A legal assistant must show the exact passage behind each answer. What is the most dependable way?

- **A.** Turn on citations for the documents
- **B.** Ask for a page number at the end
- **C.** Ask Claude to add quotations to its reply, in quotation marks
- **D.** Use a higher effort

### 43

An agent should remember a customer's preferences next month, in a new session. What should you do?

- **A.** Raise the effort so that it learns them
- **B.** Keep the same conversation open, and add to it during the month
- **C.** Ask Claude to remember them
- **D.** Save them in your own store, and load them at the start

### 44

A request has 10,000 input tokens at $4 per million and 500 output tokens at $20 per million. Which part costs more?

- **A.** Output, as its price is five times higher
- **B.** Input, at $0.04 against $0.01
- **C.** Output, at $0.04 against $0.01
- **D.** They cost the same

### 45

You must replace a production key with no downtime. What is the right order?

- **A.** Delete the old key, then create the new one
- **B.** Create the new key, use it, and keep the old one for emergencies
- **C.** Change the key's name in the Console
- **D.** Create the new key, use it, check, then delete the old one

### 46

You change the thinking display so that no thinking text is returned. What happens to the bill?

- **A.** It rises, as hiding text costs extra
- **B.** It falls by the cost of the thinking, which is most of the output
- **C.** Nothing, as thinking is still charged
- **D.** It falls by half

### 47

An MCP server gives access to files on a developer's own laptop, for that developer only. Which transport fits best?

- **A.** The MCP connector in the Messages API
- **B.** Streamable HTTP on a public address, protected by a password
- **C.** SSE
- **D.** stdio

### 48

A customer sends an Excel file, and your app uploads it as a `document` block. The request returns a 400. What should the app do?

- **A.** Split the file in two
- **B.** Convert it to text first
- **C.** Retry after a delay
- **D.** Upload it as an `image` block

### 49

Which **two** belong in a golden set for a support assistant?

- **A.** Only questions that it already answers well
- **B.** Replies that Claude wrote and nobody checked
- **C.** Questions that the documents do not answer
- **D.** Messages that caused past failures

### 50

A contract must be checked for six unrelated risks, and lawyers are waiting. What is the best structure?

- **A.** One call for the risk that matters most
- **B.** Six calls at the same time, with the results combined
- **C.** An agent that decides which of the risks are worth checking in full
- **D.** Six calls, each waiting for the last

### 51

Which **two** still protect customers if Claude is completely fooled?

- **A.** Claude is asked to check its own reply
- **B.** The system prompt forbids sharing data
- **C.** The server checks that an order belongs to the signed-in user
- **D.** Refunds over £50 wait for a person

### 52

A model you use is marked "deprecated". What does that mean?

- **A.** It costs twice as much
- **B.** It still works, but has a planned retirement date
- **C.** Requests to it already fail
- **D.** It will be replaced by a newer version without any notice

### 53

You use structured outputs with a field `rating` limited to 1 to 5. Which statement is true?

- **A.** Ranges cause a 400 error in every library
- **B.** The rating is guaranteed to be fair
- **C.** The API guarantees a value from 1 to 5, so no check is needed
- **D.** The API may return 9, so your code should check the range

### 54

Two people mark the same 100 replies and agree on only 60. What should you do before building a Claude judge?

- **A.** Make the marking rules clearer, and mark again
- **B.** Build the judge anyway, as it will be more consistent than people
- **C.** Use the stricter person's marks
- **D.** Average the two sets of marks

### 55

A main agent asks a subagent to "fix the failing test". The subagent changes a file that the user had asked nobody to touch. What is the most likely cause?

- **A.** The restriction was not included in the handover
- **B.** The subagent's context window was full
- **C.** The main agent had too many tools, so it chose the wrong subagent
- **D.** The subagent used a smaller model

### 56

Which **two** are good reasons to use a subagent?

- **A.** A search will read many files, but you need only a short answer
- **B.** A reviewer should have no tools that change anything
- **C.** Two steps must share everything they learn
- **D.** The task takes a single tool call

### 57

A nightly job sends 8,000 documents for tagging. The results are needed by the next afternoon. Which approach costs least?

- **A.** The Message Batches API
- **B.** Streaming requests
- **C.** The Files API
- **D.** Normal requests, sent one at a time

### 58

Advice on database migrations matters only when someone edits `migrations/`. Where should it go?

- **A.** A rule in `.claude/rules/` with `paths` set to that folder
- **B.** Each developer's personal `CLAUDE.md`
- **C.** The top of the project's `CLAUDE.md`, marked as important for everyone
- **D.** A `Stop` hook

### 59

In a trace, an agent calls `search` with slightly different words 60 times, finding nothing new. The turn limit is 500. Which change helps most?

- **A.** Raise the turn limit to 1,000
- **B.** Move it to a model with a larger context window, so it remembers more
- **C.** Stop or redirect it when several searches bring nothing new
- **D.** Give it a second search tool

### 60

A `Stop` hook sends the agent back until all tests pass. One test can never pass on this computer. What will happen, and what is missing?

- **A.** It will skip the test. Nothing is missing
- **B.** It may never finish. The hook needs a limit on attempts
- **C.** It will stop at once. It needs more turns
- **D.** It will delete the test. It needs a backup

### 61

A form has an optional phone number. How should your schema handle a customer who does not give one?

- **A.** Make it required text, so that staff always have a number
- **B.** Allow null, and say when to use it
- **C.** Ask for "000" if it is unknown
- **D.** Leave the field out of the schema

### 62

A feature must answer in under a second, for simple yes or no checks on short text, at very high volume. Where do you start?

- **A.** Haiku 5.5
- **B.** Opus 5.5 at `max` effort
- **C.** A batch
- **D.** Fable 5.2

### 63

On Opus 5.5, output costs $20 per million tokens. A request produced 2,000 output tokens, of which 1,600 were thinking. What did the output cost?

- **A.** $0.072
- **B.** $0.032
- **C.** $0.04
- **D.** $0.008

### 64

What can an Admin API key do that an ordinary key cannot?

- **A.** Read replies before they are sent
- **B.** Avoid rate limits
- **C.** Call more powerful models
- **D.** Manage members and keys for the organisation

### 65

Which **two** files should a team commit so that everyone gets the same Claude Code behaviour in a project?

- **A.** `.claude/settings.local.json`
- **B.** `~/.claude/settings.json`
- **C.** `CLAUDE.md`
- **D.** `.claude/settings.json`

### 66

A prompt lives in a database that any manager can edit. Quality fell on Tuesday, and nobody knows why. What would have prevented this?

- **A.** Giving fewer details in the prompt
- **B.** Making a backup of the database every night, and keeping it for a year
- **C.** Keeping prompts in version control, with review and tests
- **D.** Using a larger model

### 67

Your app needs today's news headlines. What should you try first?

- **A.** A custom web crawler that reads each newspaper's front page
- **B.** An MCP server for each newspaper
- **C.** A Skill that describes the news
- **D.** The built-in web search tool

### 68

Which **two** would help Claude to use a `book_room` tool correctly?

- **A.** Hiding its limits, to keep it short
- **B.** Saying when not to use it
- **C.** Naming it `tool_7`
- **D.** Giving an example of a valid date

### 69

A system prompt contains the password for an internal tool. Users have found ways to make the assistant reveal its prompt. What is the right fix?

- **A.** Tell Claude never to reveal it, whatever the user says
- **B.** Encode the password in base64
- **C.** Take the password out, and let your server use it
- **D.** Make the prompt longer, to hide it

### 70

An assistant reads supplier emails and can look up staff salaries. It cannot send messages, open links or change anything, and replies appear as plain text to one manager. What is the main protection here?

- **A.** Claude cannot read text that has been hidden in an email
- **B.** There is no way for data to get out
- **C.** Salaries are not private
- **D.** Suppliers are trustworthy
