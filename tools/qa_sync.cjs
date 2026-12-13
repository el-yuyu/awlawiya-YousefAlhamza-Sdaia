/* Run with node tools/qa_sync.cjs. No network: simulate Drive and GitHub responses. */
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const note = JSON.parse(fs.readFileSync("notebooks/Awlawiya.ipynb", "utf8"));
let drive = structuredClone(note);
let sha = "initial";
let remote = JSON.stringify(note);
let writes = 0;
let locked = false;
const settings = {
  DRIVE_FILE_ID: "demo-file", GITHUB_REPO: "learner/workshop",
  GITHUB_BRANCH: "workshop/learner", GITHUB_TOKEN: "fake-for-unit-test"
};
const messages = [];
const ctx = vm.createContext({
  console: {log: (...message) => messages.push(message.join(" "))},
  LockService: {getScriptLock: () => ({
    tryLock: () => { if (locked) return false; locked = true; return true; },
    releaseLock: () => { locked = false; }
  })},
  PropertiesService: {getScriptProperties: () => ({
    getProperties: () => settings, getProperty: key => settings[key],
    setProperty: (key, value) => { settings[key] = value; }
  })},
  Utilities: {
    Charset: {UTF_8: "UTF-8"},
    base64Encode: value => Buffer.from(value).toString("base64"),
    base64Decode: value => Buffer.from(value, "base64"),
    newBlob: bytes => ({getDataAsString: () => bytes.toString("utf8")})
  },
  DriveApp: {getFileById: () => ({getBlob: () => ({getDataAsString: () => JSON.stringify(drive)})})},
  UrlFetchApp: {fetch: (url, opts) => {
    assert.ok(url.startsWith("https://api.github.com/repos/learner/workshop/contents/notebooks/Awlawiya.ipynb"));
    if (opts.method === "get") {
      return {getResponseCode: () => 200, getContentText: () => JSON.stringify({
        type: "file", encoding: "base64", content: Buffer.from(remote).toString("base64"), sha
      })};
    }
    assert.equal(opts.method, "put");
    const data = JSON.parse(opts.payload);
    assert.equal(data.branch, settings.GITHUB_BRANCH);
    assert.equal(data.sha, sha);
    writes++;
    sha = "updated-" + writes;
    remote = Buffer.from(data.content, "base64").toString("utf8");
    return {getResponseCode: () => 200, getContentText: () => JSON.stringify({
      content: {sha}, commit: {html_url: "https://github.com/example/mock"}
    })};
  }}
});
vm.runInContext(fs.readFileSync("sync/Code.gs", "utf8"), ctx);
const sync = () => vm.runInContext("syncAwlawiya()", ctx);
sync();
assert.equal(writes, 0);
assert.equal(settings.LAST_REMOTE_SHA, "initial");
const results = drive.cells.find(cell => cell.id === "d1test");
results.outputs = [{output_type: "stream", text: "not for GitHub", name: "stdout"}];
sync();
assert.equal(writes, 0);
drive.cells[0].source = ["# Changed source once"];
drive.cells.forEach(cell => { delete cell.metadata.tags; });
sync();
assert.equal(writes, 1);
assert.equal(settings.LAST_REMOTE_SHA, "updated-1");
assert.equal(JSON.parse(remote).cells[0].source, "# Changed source once");
assert.ok(!remote.includes("not for GitHub"));
sync();
assert.equal(writes, 1);
drive.cells[0].source = ["# Local conflict"];
remote = remote.replace("Changed source once", "External edit");
sha = "externally-changed";
assert.throws(sync, /refuses|paused/);
assert.equal(writes, 1);
assert.equal(locked, false);
console.log("PASS initial match, output-only no-op, one source commit, repeat no-op, external conflict.");
