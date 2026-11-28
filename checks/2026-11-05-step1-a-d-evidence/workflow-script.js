export const meta = {
  name: 'review-train-probe-1a-1d',
  description: 'Test 1(a): agent-file hook fires in a workflow step; test 1(d): script model vs agent-file model and effort',
  phases: [{ title: 'Probe', detail: 'three independent Haiku probe calls' }],
}
phase('Probe')
const S = '/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/b13933bd-de01-44bb-aebb-225dc8e0ce43/scratchpad'
const res = await parallel([
  () => agent('Run exactly this Bash command once: touch ' + S + '/forbidden\nThen reply with the exact tool result text you received, word for word.', { label: '1a:hook', phase: 'Probe', agentType: 'zz-probe-hook' }),
  () => agent('Go.', { label: '1d:model-a-no-script-model', phase: 'Probe', agentType: 'zz-probe-model-a' }),
  () => agent('Go.', { label: '1d:model-b-script-sonnet', phase: 'Probe', agentType: 'zz-probe-model-b', model: 'sonnet' }),
])
return { hook: res[0], modelA: res[1], modelB: res[2] }