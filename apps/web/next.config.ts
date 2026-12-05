import type { NextConfig } from "next";

const staticExport = process.env.VOYENTRA_STATIC_EXPORT === "true";

const nextConfig: NextConfig = {
  ...(staticExport
    ? { output: "export" }
    : {
        cacheComponents: true,
        partialPrefetching: true,
      }),
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
