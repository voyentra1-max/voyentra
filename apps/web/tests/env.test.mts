import assert from "node:assert/strict";
import test from "node:test";

import { parseWebEnvironment } from "../src/lib/server/env.mts";

test("accepts Development environment", () => {
  const result = parseWebEnvironment({
    VOYENTRA_ENV: "development",
  });

  assert.equal(result.environment, "development");
  assert.equal(result.debug, false);
});

test("accepts Production environment with debug disabled", () => {
  const result = parseWebEnvironment({
    VOYENTRA_ENV: "production",
    VOYENTRA_DEBUG: "false",
  });

  assert.equal(result.environment, "production");
  assert.equal(result.debug, false);
});

test("accepts test environment", () => {
  const result = parseWebEnvironment({
    VOYENTRA_ENV: "test",
  });

  assert.equal(result.environment, "test");
});

test("rejects missing environment", () => {
  assert.throws(() => parseWebEnvironment({}), /VOYENTRA_ENV must be set/);
});

test("rejects invalid environment", () => {
  assert.throws(() => parseWebEnvironment({ VOYENTRA_ENV: "staging" }), /VOYENTRA_ENV must be set/);
});

test("rejects invalid debug values", () => {
  assert.throws(
    () =>
      parseWebEnvironment({
        VOYENTRA_ENV: "development",
        VOYENTRA_DEBUG: "yes",
      }),
    /VOYENTRA_DEBUG must be either true or false/,
  );
});

test("rejects debug mode in Production", () => {
  assert.throws(
    () =>
      parseWebEnvironment({
        VOYENTRA_ENV: "production",
        VOYENTRA_DEBUG: "true",
      }),
    /Debug mode must be disabled in Production/,
  );
});
