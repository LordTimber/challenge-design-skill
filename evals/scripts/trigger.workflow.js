export const meta = {
  name: 'cd-eval-trigger',
  description: 'Routing test: which skill would an agent pick for each request, given competing skill descriptions?',
  phases: [{ title: 'Route' }],
}

// args: { skills: {name: description}, prompts: [{id, text}], reps, model }
const list = Object.entries(args.skills).map(([n, d]) => `- ${n}: ${d}`).join('\n')
const reqs = args.prompts.map((p) => `${p.id}: ${p.text}`).join('\n')
const prompt = `You are an agent that has these skills available (name: description):
${list}

For each user request below, decide which ONE skill you would load first, based only on the
descriptions, or "none" if no skill applies. Do not read any files.

${reqs}`

const SCHEMA = {
  type: 'object',
  properties: {
    choices: {
      type: 'array',
      items: {
        type: 'object',
        properties: { id: { type: 'string' }, skill: { type: 'string' } },
        required: ['id', 'skill'],
      },
    },
  },
  required: ['choices'],
}

phase('Route')
const res = await parallel(Array.from({ length: args.reps }, (_, i) => () =>
  agent(prompt, { label: `route:${i + 1}`, phase: 'Route', model: args.model, schema: SCHEMA })))
return res.map((r) => (r ? r.choices : null))
