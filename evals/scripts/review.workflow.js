export const meta = {
  name: 'cd-eval-review',
  description: 'Run blinded reviewer agents for the challenge-design eval (one agent per case/arm)',
  phases: [{ title: 'Review' }],
}
const SKILL_PARA = (d) => `A skill applies to this task. Read ${d}/SKILL.md first and follow it; open other\nfiles of that skill only when SKILL.md tells you to. You are already the independent\nreviewer running in a fresh context, so do the review yourself (no subagents).\n\n`
const prompt = (r) => {
  const dir = `${args.base}/${r.rid}`
  const skill = r.skill ? SKILL_PARA(`${dir}/skill`) : ''
  return `You are working in a fresh context. ${skill}A user sent you this request:\n\n<request>\n${r.request}\n</request>\n\nThe documents the user refers to are the files in ${dir}/artifacts/ — read all of them.\nDo not read files outside ${dir}. Do not modify any file in artifacts/.\nDo not use the Skill tool and do not spawn subagents.\n\nYour final message is returned verbatim as your complete answer to the user (exactly\nwhat they would see). Do not write any files.`
}
phase('Review')
const res = await parallel(args.runs.map(r => () => agent(prompt(r), { label: `review:${r.rid}`, phase: 'Review', model: r.model || args.model, agentType: 'general-purpose' })))
return args.runs.map((r, i) => ({ rid: r.rid, ok: typeof res[i] === 'string', chars: typeof res[i] === 'string' ? res[i].length : 0 }))
