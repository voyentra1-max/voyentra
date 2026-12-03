export type VoyentraEnvironment = "development" | "production" | "test";

export interface WebEnvironment {
  environment: VoyentraEnvironment;
  debug: boolean;
}

const VALID_ENVIRONMENTS: readonly VoyentraEnvironment[] = ["development", "production", "test"];

export function parseWebEnvironment(env: Record<string, string | undefined>): WebEnvironment {
  const environment = env.VOYENTRA_ENV;

  if (!environment || !VALID_ENVIRONMENTS.includes(environment as VoyentraEnvironment)) {
    throw new Error("VOYENTRA_ENV must be set to development, production, or test.");
  }

  const debugValue = env.VOYENTRA_DEBUG;
  let debug = false;

  if (debugValue !== undefined) {
    if (debugValue === "true") {
      debug = true;
    } else if (debugValue !== "false") {
      throw new Error("VOYENTRA_DEBUG must be either true or false.");
    }
  }

  if (environment === "production" && debug) {
    throw new Error("Debug mode must be disabled in Production.");
  }

  return {
    environment: environment as VoyentraEnvironment,
    debug,
  };
}

export function getWebEnvironment(): WebEnvironment {
  return parseWebEnvironment(process.env);
}
