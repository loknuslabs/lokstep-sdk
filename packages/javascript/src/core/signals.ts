export interface LinkedSignal {
  signal: AbortSignal;
  /** Stop listening to the source signals. Call it once the request is over. */
  dispose: () => void;
}

/**
 * A signal that aborts when any of the given ones does. Uses `AbortSignal.any` where it exists;
 * some runtimes, such as older React Native engines, don't have it.
 */
export function linkSignals(signals: (AbortSignal | null | undefined)[]): LinkedSignal {
  const sources = signals.filter((signal): signal is AbortSignal => Boolean(signal));
  if (typeof AbortSignal.any === "function") {
    return { signal: AbortSignal.any(sources), dispose: () => undefined };
  }
  const controller = new AbortController();
  const abort = () => controller.abort();
  const dispose = () => sources.forEach((source) => source.removeEventListener("abort", abort));
  if (sources.some((source) => source.aborted)) {
    abort();
  } else {
    sources.forEach((source) => source.addEventListener("abort", abort, { once: true }));
  }
  return { signal: controller.signal, dispose };
}
