import { chromium } from "playwright-core"
import { createServer } from "node:http"
import { createReadStream, statSync } from "node:fs"
import { resolve } from "node:path"

const [edge, model, blind_id] = process.argv.slice(2)
const assets = resolve("node_modules/@wllama/wllama/esm")
const routes = new Map([
    ["/index.js", [resolve(assets, "index.js"), "text/javascript"]],
    ["/wllama.wasm", [resolve(assets, "wasm/wllama.wasm"), "application/wasm"]],
    ["/model", [model, "application/octet-stream"]]
])
const server = createServer((req, res) => {
    if (req.url === "/") return res.end("<!doctype html>")
    const entry = routes.get(req.url)
    if (!entry) return res.writeHead(404).end()
    const [file, type] = entry
    res.writeHead(200, {"Content-Type": type, "Content-Length": statSync(file).size})
    createReadStream(file).pipe(res)
})
await new Promise(resolve => server.listen(0, "127.0.0.1", resolve))
let browser
try {
    browser = await chromium.launch({executablePath: edge, headless: true})
    const page = await browser.newPage()
    await page.goto("http://127.0.0.1:" + server.address().port)
    let input = ""
    for await (const chunk of process.stdin) input += chunk
    const samples = await page.evaluate(async ({tasks, blind_id}) => {
        const { Wllama } = await import("/index.js")
        const engine = new Wllama({default: "/wllama.wasm"})
        const blob = await (await fetch("/model")).blob()
        await engine.loadModel([blob], {n_ctx: 1024, n_threads: 1})
        const samples = []
        for (const [name, prompt] of Object.entries(tasks)) {
            const start = performance.now()
            const reply = await engine.createChatCompletion({
                messages: [{role: "user", content: prompt}],
                temperature: 0, max_tokens: 160, seed: 42
            })
            const choice = reply.choices[0]
            samples.push({blind_id, mode: "prompt", case: name, source: choice.message.content,
                usage: reply.usage, finish: choice.finish_reason, seconds: (performance.now()-start)/1000})
        }
        return samples
    }, {tasks: JSON.parse(input), blind_id})
    console.log(JSON.stringify({adapter: "wllama 4.1.0", browser: browser.version(), samples}, null, 2))
} finally {
    await browser?.close()
    server.close()
}
