// Resolve pinned tools outside the managed Codex cache. Never install into a project implicitly.
import {createRequire} from "node:module";
import {homedir} from "node:os";
import {join} from "node:path";
import {pathToFileURL} from "node:url";

const runtime = createRequire(join(homedir(), ".local", "share", "codex-video", "package.json"));
export function dependency(name) {
  let path;
  try {
    path = pathToFileURL(runtime.resolve(name)).href;
  } catch (error) {
    if (error.code !== "MODULE_NOT_FOUND") throw error;
    path = import.meta.resolve(name);
  }
  return import(path);
}
