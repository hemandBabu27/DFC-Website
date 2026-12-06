const OWNER = "hemandBabu27";
const REPO = "DFC-Website";
const BRANCH = "main";
const POSTS_PATH = "blog/posts.json";

function send(res, status, body) {
  res.status(status).setHeader("Content-Type", "application/json; charset=utf-8");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(body));
}
function githubHeaders() {
  const token = process.env.GITHUB_TOKEN;
  if (!token) throw new Error("GITHUB_TOKEN is not configured in Vercel.");
  return { Authorization: `Bearer ${token}`, Accept: "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28" };
}
async function readPosts() {
  const url = `https://api.github.com/repos/${OWNER}/${REPO}/contents/${POSTS_PATH}?ref=${BRANCH}`;
  const r = await fetch(url, { headers: githubHeaders() });
  if (r.status === 404) return { posts: [], sha: null };
  if (!r.ok) throw new Error(`GitHub read failed: ${r.status}`);
  const f = await r.json();
  const decoded = Buffer.from(f.content.replace(/\n/g, ""), "base64").toString("utf8");
  return { posts: JSON.parse(decoded), sha: f.sha };
}
async function writeRepoFile(path, content, message, sha) {
  const url = `https://api.github.com/repos/${OWNER}/${REPO}/contents/${path}`;
  const body = { message, content: Buffer.from(content, "utf8").toString("base64"), branch: BRANCH };
  if (sha) body.sha = sha;
  const r = await fetch(url, { method: "PUT", headers: { ...githubHeaders(), "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!r.ok) throw new Error(`GitHub write failed: ${r.status} ${(await r.text()).slice(0, 400)}`);
  return r.json();
}
function slug(s) {
  return String(s || "media").normalize("NFKD").replace(/[^a-zA-Z0-9.-]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60) || "media";
}
module.exports = async (req, res) => {
  try {
    if (req.method === "GET") {
      const { posts } = await readPosts();
      return send(res, 200, { posts: posts.filter(p => p.status === "published").sort((a,b) => (b.publishedAt || b.updatedAt || "").localeCompare(a.publishedAt || a.updatedAt || "")) });
    }
    if (req.method !== "POST") return send(res, 405, { error: "Method not allowed" });
    const password = process.env.DFC_BLOG_PASSWORD;
    if (!password) return send(res, 503, { error: "Set DFC_BLOG_PASSWORD in Vercel environment variables." });
    if ((req.headers.authorization || "") !== `Bearer ${password}`) return send(res, 401, { error: "Incorrect blog admin password." });
    const payload = typeof req.body === "string" ? JSON.parse(req.body) : (req.body || {});
    if (payload.action === "upload") {
      const media = payload.media || {};
      if (!media.name || !media.base64 || !media.type) return send(res, 400, { error: "Choose a media file first." });
      const allowed = /^(image\/(png|jpeg|jpg|gif|webp)|video\/(mp4|webm)|application\/pdf)$/i;
      if (!allowed.test(media.type)) return send(res, 415, { error: "Supported formats: JPG, PNG, GIF, WebP, MP4, WebM and PDF." });
      const raw = media.base64.replace(/^data:[^,]+,/, "");
      if (raw.length > 5_500_000) return send(res, 413, { error: "File is too large. Please keep each media file under 4 MB." });
      const ext = slug(media.name).split(".").pop();
      const filename = `${Date.now()}-${slug(media.name.replace(/\.[^.]+$/, ""))}.${ext}`;
      const path = `blog/media/${filename}`;
      const url = `https://api.github.com/repos/${OWNER}/${REPO}/contents/${path}`;
      const r = await fetch(url, { method: "PUT", headers: { ...githubHeaders(), "Content-Type": "application/json" }, body: JSON.stringify({ message: `Upload blog media: ${filename}`, content: raw, branch: BRANCH }) });
      if (!r.ok) throw new Error(`Media upload failed: ${r.status} ${(await r.text()).slice(0, 300)}`);
      return send(res, 200, { url: `https://raw.githubusercontent.com/${OWNER}/${REPO}/${BRANCH}/${path}`, name: media.name, type: media.type });
    }
    if (payload.action === "save") {
      const post = payload.post || {};
      if (!post.title || !post.title.trim() || !post.content || !post.content.trim()) return send(res, 400, { error: "A title and post content are required." });
      const { posts, sha } = await readPosts();
      const now = new Date().toISOString();
      const id = post.id || `post-${Date.now()}`;
      const previous = posts.find(p => p.id === id);
      const saved = { id, title: post.title.trim().slice(0, 160), excerpt: String(post.excerpt || "").slice(0, 500), category: String(post.category || "Updates").slice(0, 50), author: String(post.author || "Defence Focus Club").slice(0, 80), cover: String(post.cover || ""), content: String(post.content), status: post.status === "draft" ? "draft" : "published", createdAt: previous?.createdAt || now, updatedAt: now, publishedAt: post.status === "draft" ? (previous?.publishedAt || "") : (previous?.publishedAt || now) };
      const next = previous ? posts.map(p => p.id === id ? saved : p) : [saved, ...posts];
      await writeRepoFile(POSTS_PATH, JSON.stringify(next, null, 2), `${saved.status === "draft" ? "Save draft" : "Publish"}: ${saved.title}`, sha);
      return send(res, 200, { ok: true, post: saved });
    }
    if (payload.action === "delete") {
      const id = String(payload.id || "");
      const { posts, sha } = await readPosts();
      const next = posts.filter(p => p.id !== id);
      if (next.length === posts.length) return send(res, 404, { error: "Post not found." });
      await writeRepoFile(POSTS_PATH, JSON.stringify(next, null, 2), "Delete blog post", sha);
      return send(res, 200, { ok: true });
    }
    return send(res, 400, { error: "Unknown action." });
  } catch (e) {
    return send(res, 500, { error: e.message || "Unexpected server error." });
  }
};
