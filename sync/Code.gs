/** Optional personal, one-way snapshot sync: one Drive file -> one workshop branch. */
function syncAwlawiya() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(2000)) return;
  try {
    const props = PropertiesService.getScriptProperties();
    const {DRIVE_FILE_ID, GITHUB_REPO, GITHUB_BRANCH, GITHUB_TOKEN} = props.getProperties();
    if (!/^[\w-]+$/.test(DRIVE_FILE_ID || "") ||
        !/^[A-Za-z0-9-]+\/[A-Za-z0-9_.-]+$/.test(GITHUB_REPO || "") ||
        !/^workshop\/[A-Za-z0-9_-]+$/.test(GITHUB_BRANCH || "") || !GITHUB_TOKEN) {
      throw Error("Set the four script properties before running.");
    }
    const notebook = JSON.parse(DriveApp.getFileById(DRIVE_FILE_ID).getBlob().getDataAsString());
    const clean = notebookSnapshot_(notebook);
    const url = "https://api.github.com/repos/" + GITHUB_REPO + "/contents/notebooks/Awlawiya.ipynb";
    function api(endpoint, method, payload) {
      const response = UrlFetchApp.fetch(endpoint, {
        method, muteHttpExceptions: true, followRedirects: false,
        headers: {Authorization: "Bearer " + GITHUB_TOKEN, Accept: "application/vnd.github+json",
                  "X-GitHub-Api-Version": "2022-11-28"},
        ...(payload ? {contentType: "application/json", payload: JSON.stringify(payload)} : {})
      });
      if (response.getResponseCode() !== 200) {
        throw Error("GitHub HTTP " + response.getResponseCode() + ": check branch, scope or conflict.");
      }
      return JSON.parse(response.getContentText());
    }
    const current = api(url + "?ref=" + encodeURIComponent(GITHUB_BRANCH), "get");
    if (current.type !== "file" || current.encoding !== "base64" || !current.sha) {
      throw Error("The workshop branch must already contain the notebook.");
    }
    const old = JSON.parse(Utilities.newBlob(Utilities.base64Decode(
      current.content.replace(/\s/g, "")
    )).getDataAsString());
    if (notebookSnapshot_(old).text === clean.text) {
      props.setProperty("LAST_REMOTE_SHA", current.sha);
      console.log("No source or Markdown changes. No commit.");
      return;
    }
    const last = props.getProperty("LAST_REMOTE_SHA");
    if (!last || last !== current.sha) {
      throw Error("Sync paused: first match your GitHub and Drive copies or resolve the external edit.");
    }
    const updated = api(url, "put", {
      message: "Save Awlawiya Day " + clean.stage + " from Colab",
      branch: GITHUB_BRANCH,
      sha: current.sha,
      content: Utilities.base64Encode(clean.text, Utilities.Charset.UTF_8)
    });
    props.setProperty("LAST_REMOTE_SHA", updated.content.sha);
    console.log("Notebook committed: " + updated.commit.html_url);
  } finally {
    lock.releaseLock();
  }
}

/** Compare instructional content, not output, cursor state, or execution count. */
function notebookSnapshot_(note) {
  if (note.nbformat !== 4 || !Array.isArray(note.cells)) throw Error("Expected a notebook.");
  let stage = 0;
  const cells = note.cells.map((cell) => {
    const metadataTags = (cell.metadata && cell.metadata.tags) || [];
    const source = Array.isArray(cell.source) ? cell.source.join("") : cell.source;
    if (typeof source !== "string") throw Error("Unexpected notebook cell.");
    const marker = source.split("\n")[0];
    const tags = [...new Set([...metadataTags, ...(["# workshop-state", "# project-file"].includes(marker) ? [marker.slice(2)] : [])])].sort();
    if (tags.includes("workshop-state")) {
      const found = /^(?:# workshop-state\r?\n)?STAGE\s*=\s*([123])\s*$/.exec(source);
      if (!found || stage) throw Error("Keep the single STAGE assignment.");
      stage = Number(found[1]);
    }
    const result = {cell_type: cell.cell_type, metadata: tags.length ? {tags} : {}, source};
    if (cell.attachments) result.attachments = cell.attachments;
    if (cell.cell_type === "code") Object.assign(result, {execution_count: null, outputs: []});
    return result;
  });
  if (!stage) throw Error("No workshop stage marker.");
  const text = JSON.stringify({cells, metadata: {kernelspec: {
    display_name: "Python 3", language: "python", name: "python3"
  }}, nbformat: 4, nbformat_minor: 4}, null, 1) + "\n";
  if (text.length > 300000) throw Error("Notebook exceeds the workshop snapshot limit.");
  return {stage, text};
}
