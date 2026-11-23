package io.loknuslabs.lokstep.core;

/** Diagnostic logger. Implementations must not print credentials. */
public interface LokSTEPLogger {
  void debug(String message);

  static LokSTEPLogger noop() {
    return message -> {};
  }
}
