import path from "node:path";
import type { NextConfig } from "next";

/* The pages read the engine's JSON files from the repository at request time, outside this folder. On a host such as Vercel
 * only traced files are shipped, so the public files the site reads are listed here. Nothing under private/ is listed: it is
 * git-ignored and never deployed. */
const DATA = [
  "../sectors/*/site/chains.json",
  "../sectors/*/site/scores.json",
  "../sectors/*/site/backlog.json",
  "../sectors/*/parts/*.json",
  "../research/discovery/candidates.json",
  "../research/backlog/deep-dives.json",
];

const nextConfig: NextConfig = {
  outputFileTracingRoot: path.join(__dirname, ".."),
  outputFileTracingIncludes: { "/**": DATA },
  turbopack: {
    root: path.join(__dirname, ".."),
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
