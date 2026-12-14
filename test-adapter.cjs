const fs = require('node:fs')
const assert = require('node:assert/strict')
const doc = fs.readFileSync('tactical/adapters/n8n-api.md', 'utf8')
const code = doc.split('```javascript\n')[1].split('```')[0]
const load = new Function(code + '\nreturn loadDNA')()
const pin = 'a'.repeat(40)
const names = []
async function read(url) {
  assert.ok(url.includes('/' + pin + '/'))
  const name = url.split('/' + pin + '/')[1]
  names.push(name)
  return {ok:true, text: async () => fs.readFileSync(name,'utf8')}
}
async function test() {
  const prompt = await load(pin, 'Project instructions', read)
  assert.equal(names.length,13)
  assert.ok(prompt.includes('Decision Authority and Uncertainty Protocol'))
  assert.ok(!names.includes('tactical/CANON.md'))
  await assert.rejects(load('main', 'Instructions', read))
  await assert.rejects(load(pin, 'Instructions', url =>
    url.endsWith('/BOUNDARIES.md') ? {ok:false} : read(url)))
  await assert.rejects(load(pin, 'Instructions', async () => ({ok:true, text:async () => ''})))
  console.log('Pinned loader passed normal, invalid revision, missing authority and empty input cases')
}
test().catch(e => { console.error(e); process.exitCode = 1 })
