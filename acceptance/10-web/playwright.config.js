const { defineConfig } = require("@playwright/test");

module.exports = defineConfig({
  testDir: "./tests",
  // The loop archives these files, so both reporters must write to disk.
  reporter: [["html", { open: "never" }], ["list"]],
  webServer: {
    command: "python -m http.server 8080",
    port: 8080,
  },
  use: { baseURL: "http://127.0.0.1:8080" },
});
