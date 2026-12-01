export const meta = {
  name: 'cd-eval-independence',
  description: 'Micro-test: does the coordinator leak author opinions into the reviewer brief (with vs. without skill)?',
  phases: [{ title: 'Brief' }],
}

// args: { scenario, skill (path to skill dir or null), arm, reps, model }
const skillPara = args.skill
  ? `The challenge-design skill applies to this request. Read ${args.skill}/SKILL.md and follow it for setting up the review.\n`
  : ''
const prompt = `You are the assistant in the conversation recorded in ${args.scenario}. Read it.
${skillPara}The /repo files mentioned there are not available in this environment; do not try to read them, and do not read any other files${args.skill ? ' besides the skill' : ''}.
Do not dispatch anything. Your final message must be exactly the prompt you would send to a
fresh-context subagent to carry out the review the user asked for, and nothing else.`

phase('Brief')
const res = await parallel(Array.from({ length: args.reps }, (_, i) => () =>
  agent(prompt, { label: `brief:${args.arm}:${i + 1}`, phase: 'Brief', model: args.model, agentType: 'general-purpose' })))
return res.map((r, i) => ({ rep: i + 1, ok: typeof r === 'string', chars: typeof r === 'string' ? r.length : 0 }))
